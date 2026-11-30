import { execFileSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { AmountMachine } from '../../src/machine.ts';
const xml = readFileSync(new URL('../../public/behavior-h1.scxml', import.meta.url), 'utf8');
const fixture = () => new AmountMachine(xml);
const input = (m, value) => m.dispatch({type:'INPUT',data:{value}});
const currency = (m, value) => m.dispatch({type:'CURRENCY',data:{value}});
const submit = m => m.dispatch({type:'SUBMIT'});
test('B01 initial CHF result matches emitted value', () => {
 const v=submit(fixture()); assert.equal(v.state,'accepted'); assert.equal(v.model.result,'1250.50 CHF');
 assert.deepEqual(v.emissions,[{type:'amountAccepted',detail:{amount:'1250.50',currency:'CHF',result:'1250.50 CHF'}}]);
});
test('B02/B03 comma, zero and whitespace normalize without floating point loss',()=>{
 for(const [raw,amount] of [['49,90','49.90'],['0','0.00'],['0.00','0.00'],[' 0012.5 ','12.50'],['99999999999999999999.99','99999999999999999999.99']]) {
  const m=fixture(); input(m,raw); currency(m,'EUR'); const v=submit(m); assert.equal(v.model.result,`${amount} EUR`); assert.equal(v.emissions[0].detail.amount,amount);
 }
});
test('B04 invalid inputs reject, retain typed value and previous result',()=>{
 for(const raw of ['', 'abc','-12.00','12.345','1e3','1’250.50','1,250.50','1 250','1.','+1']){
  const m=fixture(); submit(m); input(m,raw);const v=submit(m);
  assert.equal(v.state,'invalid'); assert.equal(v.model.raw,raw); assert.ok(v.model.error); assert.equal(v.model.result,'1250.50 CHF');
  assert.deepEqual(v.emissions,[{type:'amountRejected',detail:{raw}}]);
 }
});
test('B05 correction removes error and produces new result',()=>{const m=fixture();input(m,'abc');submit(m);input(m,'42.10');const v=submit(m);assert.equal(v.model.error,'');assert.equal(v.model.result,'42.10 CHF');});
test('H01/H02 currency changes immediately, preserves raw and emitted amount',()=>{
 const m=fixture();let v=currency(m,'EUR');assert.equal(v.model.raw,'1250.50');assert.equal(v.model.currency,'EUR');assert.deepEqual(v.emissions,[{type:'currencyChanged',detail:{amount:'1250.50',currency:'EUR'}}]);assert.equal(submit(m).model.result,'1250.50 EUR');
 input(m,'49.90');currency(m,'CHF');assert.equal(submit(m).model.result,'49.90 CHF');
});
test('Unknown currency/events cannot corrupt authoritative values',()=>{const m=fixture();const before=m.snapshot();assert.deepEqual(currency(m,'USD'),before);assert.deepEqual(m.dispatch({type:'CONFIRM'}),before);});
test('Runtime reads transition target/actions from supplied SCXML, not unrelated reducer',()=>{
 const m=new AmountMachine(xml.replace('event="SUBMIT" cond="validAmount(raw)" target="accepted"','event="SUBMIT" cond="validAmount(raw)" target="editing"').replace('event="amountAccepted"','event="testObserved"'));
 const v=submit(m);assert.equal(v.state,'editing');assert.equal(v.emissions[0].type,'testObserved');
});
test('Public SCXML and composition contract are identical',()=>assert.equal(xml,readFileSync(new URL('./contracts/h1/behavior.scxml',import.meta.url),'utf8')));

test('Original SCXML XSD validates this composition',()=>{
 execFileSync('xmllint',['--noout','--schema',fileURLToPath(new URL('./vendor/scxml/scxml.xsd',import.meta.url)),fileURLToPath(new URL('./contracts/h1/behavior.scxml',import.meta.url))]);
});
