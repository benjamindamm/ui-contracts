import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {execFileSync} from 'node:child_process';
import {fileURLToPath} from 'node:url';
import {AmountMachine} from '../../src/machine.ts';
const xml=readFileSync(new URL('../../public/behavior-d2.scxml',import.meta.url),'utf8');
const make=()=>new AmountMachine(xml);
const send=(m,type,value)=>m.dispatch({type,data:{value}});
test('D01 commits currency only after explicit confirmation, matches event values',()=>{
 const m=make();const q=send(m,'CURRENCY','EUR');assert.equal(q.state,'confirming');assert.equal(q.model.currency,'CHF');assert.equal(q.model.pending,'EUR');assert.equal(q.model.raw,'1250.50');assert.deepEqual(q.emissions,[{type:'confirmationRequested',detail:{amount:'1250.50',from:'CHF',to:'EUR'}}]);
 const v=send(m,'CONFIRM');assert.equal(v.model.currency,'EUR');assert.equal(v.model.raw,'1250.50');assert.deepEqual(v.emissions,[{type:'currencyChanged',detail:{amount:'1250.50',currency:'EUR'}}]);assert.equal(send(m,'SUBMIT').model.result,'1250.50 EUR');
});
test('D02/D03 cancel and Escape retain amount/currency and result',()=>{for(const type of ['CANCEL','ESCAPE']){const m=make();send(m,'CURRENCY','EUR');send(m,'CONFIRM');send(m,'INPUT','49.90');send(m,'CURRENCY','CHF');const v=send(m,type);assert.equal(v.state,'editing');assert.equal(v.model.currency,'EUR');assert.equal(v.model.raw,'49.90');assert.equal(v.model.pending,'');assert.equal(send(m,'SUBMIT').model.result,'49.90 EUR');}});
test('D04 same currency has no confirmation or event',()=>{const m=make();const before=m.snapshot();assert.deepEqual(send(m,'CURRENCY','CHF'),before);});
test('D05 invalid amount blocks currency switch and retains typed value',()=>{for(const raw of ['', 'abc','-12.00','12.345','1e3','1’250.50','1,250.50']){const m=make();send(m,'INPUT',raw);const v=send(m,'CURRENCY','EUR');assert.equal(v.state,'invalid');assert.equal(v.model.currency,'CHF');assert.equal(v.model.pending,'');assert.equal(v.model.raw,raw);assert.ok(v.model.error);assert.equal(v.emissions[0].type,'amountRejected');}});
test('D06 opposite direction; while confirming background events cannot mutate values',()=>{const m=make();send(m,'CURRENCY','EUR');send(m,'CONFIRM');send(m,'INPUT','49.90');let v=send(m,'CURRENCY','CHF');assert.deepEqual(v.emissions[0].detail,{amount:'49.90',from:'EUR',to:'CHF'});const before=m.snapshot();for(const [type,value] of [['INPUT','999'],['CURRENCY','EUR'],['SUBMIT','']])assert.deepEqual(send(m,type,value),before);send(m,'CONFIRM');assert.equal(send(m,'SUBMIT').model.result,'49.90 CHF');});
test('B01-B05 shared grammar and correction remain true for D2',()=>{for(const [raw,expected]of [['1250.50','1250.50'],['49,90','49.90'],['0','0.00'],[' 0.00 ','0.00']]){const m=make();send(m,'INPUT',raw);assert.equal(send(m,'SUBMIT').model.result,`${expected} CHF`);}const m=make();send(m,'SUBMIT');send(m,'INPUT','abc');assert.equal(send(m,'SUBMIT').model.result,'1250.50 CHF');send(m,'INPUT','42.10');const v=send(m,'SUBMIT');assert.equal(v.model.result,'42.10 CHF');assert.equal(v.model.error,'');});
test('D2 contract equals served runtime, original XSD valid',()=>{assert.equal(xml,readFileSync(new URL('./contracts/d2/behavior.scxml',import.meta.url),'utf8'));execFileSync('xmllint',['--noout','--schema',fileURLToPath(new URL('./vendor/scxml/scxml.xsd',import.meta.url)),fileURLToPath(new URL('./contracts/d2/behavior.scxml',import.meta.url))]);});
