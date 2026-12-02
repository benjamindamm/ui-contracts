import test from 'node:test';
import assert from 'node:assert/strict';
import {mkdtemp,writeFile,rm} from 'node:fs/promises';
import {tmpdir} from 'node:os';
import {join} from 'node:path';
import {execFileSync} from 'node:child_process';
import {SceneGraph,exportFigFile,parseFigFile} from './node_modules/@open-pencil/core/dist/index.js';
import {pairedCases,inspectPairs,shapeIdentity,sameShape} from './theme-pairs.mjs';
import {nativeSourceCases} from './native-pair-source.mjs';
import {resolveCaseThemes} from './themes.mjs';
import {STYLE,plan,apply,caseBounds} from './layout.mjs';
const tokens={bg:{light:{$type:'color',$value:'#FFFFFF'},dark:{$type:'color',$value:'#101827'}}};
function fixture(){
 const graph=new SceneGraph(),page=graph.getPages()[0],mapping={},ids=['open','disabled'];
 for(const id of ids)for(const mode of ['light','dark']){
  const name=id+'/'+mode;mapping[name]={caseId:id,mode,backgroundToken:'bg.'+mode};
  const n=graph.createNode('FRAME',page.id,{name,width:200,height:40,fills:[]});
  graph.createNode('RECTANGLE',n.id,{name:'control',x:4,y:4,width:192,height:32});
 }
 const pairs=pairedCases(ids,mapping),names=pairs.flatMap(p=>[p.light.nodeName,p.dark.nodeName]);
 const themes=resolveCaseThemes(names,mapping,tokens,STYLE),cases=names.map(name=>[...graph.getAllNodes()].find(n=>n.name===name));
 const layout=plan(cases.map(n=>caseBounds(graph,n)),2);
 apply(graph,cases,names,layout,{title:'Pairing test',subtitle:'two states',fontFamily:'Inter',pairs,caseThemes:themes});
 return {graph,pairs,themes,cases,ids};
}
test('equal counts with different identities fail',()=>assert.throws(()=>pairedCases(['open','disabled'],{a:{caseId:'open',mode:'light'},b:{caseId:'disabled',mode:'light'},c:{caseId:'open',mode:'dark'},d:{caseId:'loading',mode:'dark'}}),/identity/));
test('missing and duplicate counterparts fail',()=>{
 assert.throws(()=>pairedCases(['open'],{a:{caseId:'open',mode:'light'}}),/Missing/);
 assert.throws(()=>pairedCases(['open'],{a:{caseId:'open',mode:'light'},b:{caseId:'open',mode:'light'}}),/Duplicate/);
});
test('definition order overrides mapping insertion order',()=>{
 const f=fixture();assert.deepEqual(f.pairs.map(p=>p.caseId),['open','disabled']);
 assert.equal(inspectPairs(f.graph,f.pairs,f.themes).pairs,2);
});
test('actual native FIG roundtrip has matching labelled pairs',async()=>{
 const f=fixture(),bytes=await exportFigFile(f.graph),g=await parseFigFile(bytes.buffer.slice(bytes.byteOffset,bytes.byteOffset+bytes.byteLength),{populate:'all'});
 assert.equal(inspectPairs(g,f.pairs,f.themes).pairs,2);
});
test('wrong caption, hidden counterpart, wrong background and swapped position fail',()=>{
 for(const kind of ['caption','hidden','background','position']){
  const f=fixture(),n=f.cases[1],card=f.graph.getNode(n.parentId);
  if(kind==='caption'){const cap=card.childIds.map(id=>f.graph.getNode(id)).find(n=>n.name==='presentation/caption');f.graph.updateNode(cap.id,{text:'wrong state'});}
  if(kind==='hidden')f.graph.updateNode(n.id,{visible:false});
  if(kind==='background')f.graph.updateNode(card.id,{fills:[]});
  if(kind==='position')f.graph.updateNode(card.id,{x:-1});
  assert.throws(()=>inspectPairs(f.graph,f.pairs,f.themes),kind);
 }
});
test('extra native case cards cannot hide behind receipt counts',()=>{
 const f=fixture(),board=f.graph.getNode(f.graph.getNode(f.cases[0].parentId).parentId);
 f.graph.createNode('FRAME',board.id,{name:'Case / undeclared'});assert.throws(()=>inspectPairs(f.graph,f.pairs,f.themes),/Unaccounted/);
});
test('native state identity detects content changes but ignores meaningless non-text font defaults',()=>{
 const f=fixture(),a=f.cases[0],b=f.cases[1];assert.deepEqual(shapeIdentity(f.graph,a),shapeIdentity(f.graph,b));
 f.graph.updateNode(b.id,{fontSize:99});assert.deepEqual(shapeIdentity(f.graph,a),shapeIdentity(f.graph,b));
 f.graph.updateNode(b.childIds[0],{width:100});assert.notDeepEqual(shapeIdentity(f.graph,a),shapeIdentity(f.graph,b));
});
test('subpixel codec noise is tolerated, real geometry and text changes are not',()=>{
 assert.equal(sameShape({x:76.322},{x:76.323}),true);
 assert.equal(sameShape({x:76.322},{x:76.332}),false);
 assert.equal(sameShape({text:'Open'},{text:'Closed'}),false);
 assert.equal(sameShape({children:[1,2]},{children:[2,1]}),false);
});
test('a dependency page preceding the real page cannot select the wrong overview',()=>{
 const g=new SceneGraph(),page=g.getPages()[0];g.createNode('FRAME',page.id,{name:'Dependency',width:500,height:500});
 const p=g.createNode('CANVAS',g.rootId,{name:'Actual'}),n=g.createNode('FRAME',p.id,{name:'Real component',width:200,height:100});g.createNode('RECTANGLE',n.id,{});
 g.variableCollections.set('theme',{id:'theme',modes:[{modeId:'l',name:'light mode'},{modeId:'d',name:'dark mode'}]});
 assert.equal(nativeSourceCases(g,{frames:[{name:'Real component',width:200,height:100}]})[0].light.id,n.id);
 assert.throws(()=>nativeSourceCases(g,{frames:[{name:'Missing',width:200,height:100}]}),/documentation frame/);
});
test('independent CLI rejects tampered native content despite a PASS receipt',async()=>{
 const f=fixture(),dir=await mkdtemp(join(tmpdir(),'theme-pairs-'));
 try{
  const receipt={themePairing:{format:'light-dark-pairs/1',directionPolicy:'ltr-only/1',cases:f.pairs,check:{overall:'PASS_LIMITED'}}};
  for(const [name,value] of [['receipt.json',receipt],['stories.json',{stories:f.ids.map(id=>({id}))}],['tokens.json',tokens]])await writeFile(join(dir,name),JSON.stringify(value));
  const run=()=>execFileSync('node',[new URL('./verify-theme-pairs.mjs',import.meta.url).pathname,join(dir,'case.fig'),join(dir,'receipt.json'),join(dir,'stories.json'),join(dir,'tokens.json')],{encoding:'utf8',stdio:'pipe'});
  await writeFile(join(dir,'case.fig'),await exportFigFile(f.graph));assert.equal(JSON.parse(run()).pairs,2);
  f.graph.updateNode(f.cases[1].id,{visible:false});await writeFile(join(dir,'case.fig'),await exportFigFile(f.graph));assert.throws(run);
 }finally{await rm(dir,{recursive:true,force:true});}
});
