import { Component, ElementRef, ViewChild, signal } from '@angular/core';
import { bootstrapApplication } from '@angular/platform-browser';
import { BrnButton } from '@spartan-ng/brain/button';
import { BrnInput } from '@spartan-ng/brain/input';
import { AmountMachine, normalized, type Snapshot, type MachineEvent } from './machine';

@Component({
 selector: 'app-root', standalone: true, imports: [BrnButton, BrnInput],
 template: `
 <main>
  <p class="eyebrow">Workshop / Betrag und Währung</p>
  <h1>Auslage erfassen</h1>
  <p class="scenario">Nora Beispiel · Workshopmaterial W-017</p>
  @if (view(); as v) {
   <section class="form-card" aria-labelledby="form-title">
    <h2 id="form-title">Betrag und Währung</h2>
    <form novalidate (submit)="submit($event)">
     <div class="form-fields">
      <div class="field" data-part="input-field">
       <label for="amount" data-part="input-label">Betrag</label>
       <input brnInput id="amount" name="amount" data-slot="input" type="text" inputmode="decimal" autocomplete="off"
        [value]="v.model.raw" [disabled]="v.state === 'confirming'" [forceInvalid]="!!v.model.error" [attr.aria-invalid]="v.model.error ? 'true' : null"
        [attr.aria-describedby]="v.model.error ? 'amount-help amount-error' : 'amount-help'" (input)="input($event)">
      </div>
      <div class="field">
       <label for="currency">Währung</label>
       <div data-slot="native-select-wrapper">
        <select id="currency" name="currency" data-slot="native-select" data-size="sm" aria-describedby="currency-help" [value]="v.model.currency" (change)="currency($event)">
         <option data-slot="native-select-option" value="CHF">CHF</option><option data-slot="native-select-option" value="EUR">EUR</option>
        </select>
        <svg data-slot="native-select-icon" aria-hidden="true" viewBox="0 0 24 24"><path d="m6 9 6 6 6-6" fill="none" stroke="currentColor"/></svg>
       </div>
      </div>
     </div>
     <p id="amount-help" class="help">Punkt oder Komma · höchstens zwei Nachkommastellen</p>
     @if(v.model.error) { <p id="amount-error" class="error" role="alert">{{v.model.error}}</p> }
     <p id="currency-help" class="explanation">Währungswechsel wird vorab bestätigt;<br>der Betrag wird nicht umgerechnet.</p>
     <button brnButton type="submit" class="cn-button cn-button-variant-default">Betrag übernehmen</button>
     <p class="help local-note">Nur lokale Übernahme · keine Zahlung und kein Versand</p>
    </form>
   </section>
   <section class="result" aria-labelledby="result-title"><h2 id="result-title">Übernommener Betrag</h2><output aria-live="polite">{{ v.model.result || 'Noch kein Betrag übernommen.' }}</output></section>
  } @else { <p role="status">Vorschau wird vorbereitet…</p> }
  <p class="help phase">D2 · Währungswechsel erst nach Bestätigung · Pilotentscheid</p>
 </main>
 <dialog #dialog role="alertdialog" aria-labelledby="dialog-title" aria-describedby="dialog-description dialog-help" (cancel)="escape($event)" (keydown)="trap($event)">
  <h2 id="dialog-title">Währung von {{view()?.model?.currency}} zu {{view()?.model?.pending}} ändern?</h2>
  <p id="dialog-description">Der Betrag {{displayAmount()}} bleibt gleich.<br>Es erfolgt keine Umrechnung.</p>
  <p id="dialog-help" class="help">Bis zur Bestätigung bleibt {{view()?.model?.currency}} ausgewählt.</p>
  <div class="dialog-actions">
   <button #cancelButton brnButton type="button" class="cn-button cn-button-variant-outline" (click)="decide('CANCEL')">Abbrechen</button>
   <button brnButton type="button" class="cn-button cn-button-variant-default" (click)="decide('CONFIRM')">Währung ändern</button>
  </div>
 </dialog>`
})
export class App {
 readonly view = signal<Snapshot | null>(null);
 @ViewChild('dialog', { static: true }) dialog!: ElementRef<HTMLDialogElement>;
 @ViewChild('cancelButton', { static: true }) cancelButton!: ElementRef<HTMLButtonElement>;
 private machine?: AmountMachine;
 constructor() {
  fetch('/behavior-d2.scxml').then(r => { if (!r.ok) throw new Error('Contract unavailable'); return r.text(); }).then(xml => {
   this.machine = new AmountMachine(xml); this.view.set(this.machine.snapshot());
  }).catch(error => console.error(error));
 }
 displayAmount() { const raw=this.view()?.model.raw; return raw ? normalized(raw) : ''; }
 private send(event: MachineEvent) { if(this.machine) this.view.set(this.machine.dispatch(event)); }
 input(event: Event) { this.send({ type: 'INPUT', data: { value: (event.target as HTMLInputElement).value } }); }
 currency(event: Event) {
  const select=event.target as HTMLSelectElement;
  this.send({ type: 'CURRENCY', data: { value: select.value } });
  // The native change transaction proposes a value; committed value remains machine-owned.
  select.value=this.view()?.model.currency ?? 'CHF';
  if(this.view()?.state === 'confirming') { this.dialog.nativeElement.showModal(); this.cancelButton.nativeElement.focus(); }
 }
 submit(event: Event) { event.preventDefault(); this.send({ type: 'SUBMIT' }); }
 decide(type: 'CANCEL' | 'CONFIRM' | 'ESCAPE') {
  this.send({type}); this.dialog.nativeElement.close(); document.getElementById('currency')?.focus();
 }
 trap(event: KeyboardEvent) {
  if(event.key !== 'Tab') return;
  const buttons = this.dialog.nativeElement.querySelectorAll<HTMLButtonElement>('button');
  const first=buttons[0], last=buttons[buttons.length-1];
  if(event.shiftKey && document.activeElement === first) { event.preventDefault(); last.focus(); }
  else if(!event.shiftKey && document.activeElement === last) { event.preventDefault(); first.focus(); }
 }
 escape(event: Event) { event.preventDefault(); this.decide('ESCAPE'); }
}
bootstrapApplication(App).catch(error => console.error(error));
