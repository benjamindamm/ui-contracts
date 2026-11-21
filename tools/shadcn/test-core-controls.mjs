import assert from 'node:assert/strict';import {readFile,writeFile,mkdir} from 'node:fs/promises';import {createHash} from 'node:crypto';import {ReferenceMachine} from './scxml-reference.mjs';
const root=new URL('../../',import.meta.url),results=[];const read=p=>readFile(new URL(p,root),'utf8');
const source=JSON.parse(await read('libraries/shadcn/validation/core-controls-browser-v1.json'));assert.equal(source.allPassed,true);
for(const slug of ['button','checkbox','switch','input']){
 const path=`libraries/shadcn/components/${slug}/behavior.scxml`,xml=await read(path),cases=[];
 const test=(id,fn)=>{fn();cases.push({id,result:'pass'});};const machine=()=>new ReferenceMachine(xml);
 if(slug==='button'){
  test('normal pointer/keyboard click reports exactly one native handler',()=>{const m=machine();m.event('NATIVE_CLICK');assert.deepEqual(m.snapshot().trace,[{event:'onClick',data:{}}]);});
  test('disabled blocks click and reenable restores it',()=>{const m=machine();m.event('DISABLE');m.event('NATIVE_CLICK');assert.equal(m.snapshot().trace.length,0);m.event('ENABLE');m.event('NATIVE_CLICK');assert.equal(m.snapshot().trace.length,1);});
 }else if(slug==='input'){
  test('uncontrolled string edit updates and reports candidate',()=>{const m=machine();m.event('NATIVE_INPUT',{value:'Project'});assert.equal(m.snapshot().data.value,'Project');assert.equal(m.snapshot().trace[0].data.value,'Project');});
  test('controlled edit reports but props own committed value',()=>{const m=machine();m.event('SET_CONTROLLED',{controlled:true});m.event('NATIVE_INPUT',{value:'Requested'});assert.equal(m.snapshot().data.value,'');m.event('SET_VALUE',{value:'Accepted'});assert.equal(m.snapshot().data.value,'Accepted');});
  test('disabled and readonly cannot change value',()=>{for(const event of ['DISABLE','SET_READONLY']){const m=machine();m.event(event,{readOnly:true});m.event('NATIVE_INPUT',{value:'Blocked'});assert.equal(m.snapshot().data.value,'');assert.equal(m.snapshot().trace.length,0);}});
  test('wrong payload rejected rather than coerced as user input',()=>{const m=machine();m.event('NATIVE_INPUT',{value:{invalid:true}});assert.equal(m.snapshot().trace.length,0);});
 }else{
  test('accepted uncontrolled change is boolean and reports callback',()=>{const m=machine();m.event('CHECKED_CHANGE',{checked:true});assert.equal(m.snapshot().data.checked,true);assert.deepEqual(m.snapshot().trace,[{event:'onCheckedChange',data:{checked:true}}]);});
  test('callback cancellation preserves prior value while callback was observed',()=>{const m=machine();m.event('CHECKED_CHANGE',{checked:true,isCanceled:true});assert.equal(m.snapshot().data.checked,false);assert.equal(m.snapshot().trace[0].data.checked,true);});
  test('controlled callback does not overwrite prop-authoritative value',()=>{const m=machine();m.event('SET_CONTROLLED',{controlled:true});m.event('CHECKED_CHANGE',{checked:true});assert.equal(m.snapshot().data.checked,false);m.event('SET_CHECKED',{checked:true});assert.equal(m.snapshot().data.checked,true);});
  test('readonly and disabled guard both updates and callback',()=>{for(const event of ['DISABLE','SET_READONLY']){const m=machine();m.event(event,{readOnly:true});m.event('CHECKED_CHANGE',{checked:true});assert.equal(m.snapshot().data.checked,false);assert.equal(m.snapshot().trace.length,0);}});
  test('string mixed is not a boolean checked payload',()=>{const m=machine();m.event('CHECKED_CHANGE',{checked:'mixed'});assert.equal(m.snapshot().data.checked,false);assert.equal(m.snapshot().trace.length,0);});
 }
 test('Escape/focus do not fabricate value changes or action callbacks',()=>{const m=machine(),before=m.snapshot().data;m.event('FOCUS_IN');m.event('ESCAPE');m.event('FOCUS_OUT');assert.deepEqual(m.snapshot().data,before);assert.equal(m.snapshot().trace.length,0);});
 results.push({component:slug,behaviorSha256:createHash('sha256').update(xml).digest('hex'),cases});
}
const out=new URL('libraries/shadcn/validation/contract-cases/core-controls-v1.json',root);await mkdir(new URL('.',out),{recursive:true});const report={format:'shadcn-contract-cases/1',result:'PASS',scope:'Bounded SCXML transition/data/callback consistency cases cross-referenced to real browser cases; no complete SCXML conformance claim.',browserEvidence:'../core-controls-browser-v1.json',components:results};await writeFile(out,JSON.stringify(report,null,2)+'\n');console.log(results.map(r=>`${r.component}: ${r.cases.length} passed`).join('\n'));
