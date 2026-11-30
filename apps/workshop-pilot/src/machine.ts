import { XMLParser, XMLValidator } from 'fast-xml-parser';

export interface Model { raw: string; currency: string; error: string; result: string; pending?: string }
export interface MachineEvent { type: string; data?: { value: string } }
export interface Emission { type: string; detail: Record<string, string> }
export interface Snapshot { state: string; model: Model; emissions: Emission[] }
const many = <T>(value: T | T[] | undefined): T[] => value === undefined ? [] : Array.isArray(value) ? value : [value];
export const validAmount = (raw: string): boolean => /^\d+(?:[.,]\d{1,2})?$/.test(raw.trim());
export function normalized(raw: string): string {
  const [whole, decimal = ''] = raw.trim().replace(',', '.').split('.');
  return `${whole.replace(/^0+(?=\d)/, '')}.${decimal.padEnd(2, '0')}`;
}
/** Bounded SCXML interpreter: flat states, state-local transitions, ordered assign then send.
 * Expressions are an explicit allowlist; unsupported expressions fail closed, never eval.
 * No parallel/history/delays/invocations. This is a local pilot adapter, not a general SCXML engine.
 */
export class AmountMachine {
  private readonly chart: any;
  private current: string;
  private model: Model;
  constructor(xml: string) {
    if (XMLValidator.validate(xml) !== true) throw new Error('Invalid SCXML');
    this.chart = new XMLParser({ ignoreAttributes: false, attributeNamePrefix: '', attributesGroupName: 'attrs' }).parse(xml).scxml;
    this.current = this.chart.attrs.initial;
    this.model = Object.fromEntries(many<any>(this.chart.datamodel.data).map(d => [d.attrs.id, JSON.parse(d.attrs.expr)])) as unknown as Model;
    if (!many<any>(this.chart.state).some(s => s.attrs.id === this.current)) throw new Error('Missing initial state');
  }
  snapshot(emissions: Emission[] = []): Snapshot { return { state: this.current, model: { ...this.model }, emissions }; }
  private expression(expr: string, event: MachineEvent): string | boolean {
    if (expr === '_event.data.value') return event.data?.value ?? '';
    if (expr === 'validAmount(raw)') return validAmount(this.model.raw);
    if (expr === 'allowedCurrency(_event.data.value)') return ['CHF', 'EUR'].includes(event.data?.value ?? '');
    if (expr === 'differentValidCurrency(_event.data.value)') return ['CHF','EUR'].includes(event.data?.value ?? '') && event.data?.value !== this.model.currency && validAmount(this.model.raw);
    if (expr === 'differentInvalidCurrency(_event.data.value)') return ['CHF','EUR'].includes(event.data?.value ?? '') && event.data?.value !== this.model.currency && !validAmount(this.model.raw);
    if (expr === 'normalized(raw)') return normalized(this.model.raw);
    if (expr === 'format(raw,currency)') return `${normalized(this.model.raw)} ${this.model.currency}`;
    if (Object.hasOwn(this.model, expr)) return this.model[expr as keyof Model] ?? '';
    if (expr.startsWith('"')) return JSON.parse(expr);
    throw new Error(`Unsupported SCXML expression: ${expr}`);
  }
  dispatch(event: MachineEvent): Snapshot {
    const state = many<any>(this.chart.state).find(s => s.attrs.id === this.current);
    const transition = many<any>(state?.transition).find(t =>
      t.attrs.event.split(' ').includes(event.type) && (!t.attrs.cond || this.expression(t.attrs.cond, event) === true));
    if (!transition) return this.snapshot();
    for (const assign of many<any>(transition.assign)) {
      if (!Object.hasOwn(this.model, assign.attrs.location)) throw new Error('Unknown model location');
      this.model[assign.attrs.location as keyof Model] = String(this.expression(assign.attrs.expr, event));
    }
    const emissions = many<any>(transition.send).map(send => ({ type: send.attrs.event, detail: Object.fromEntries(
      many<any>(send.param).map(param => [param.attrs.name, String(this.expression(param.attrs.expr, event))])) }));
    if (transition.attrs.target) {
      if (!many<any>(this.chart.state).some(s => s.attrs.id === transition.attrs.target)) throw new Error('Unknown target');
      this.current = transition.attrs.target;
    }
    return this.snapshot(emissions);
  }
}
