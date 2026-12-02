import test from 'node:test';
import assert from 'node:assert/strict';
import {SceneGraph} from './node_modules/@open-pencil/core/dist/index.js';
import {projectLTR,presentationStoryIds,assertNoDirectionSplit} from './direction-projection.mjs';
const fixture=()=>{const graph=new SceneGraph(),page=graph.getPages()[0],root=graph.createNode('FRAME',page.id,{name:'Source',width:900,height:500,layoutMode:'VERTICAL',itemSpacing:8});return {graph,root};};
test('explicit RTL counterpart is removed and the LTR variant name is simplified',()=>{
 const {graph,root}=fixture();graph.createNode('COMPONENT',root.id,{name:'State=Default, Dir=LTR',width:200,height:40});graph.createNode('COMPONENT',root.id,{name:'State=Default, Dir=RTL',width:200,height:40,y:48});
 const p=projectLTR(graph,root);assert.equal(p.tree.children.length,1);assert.equal(p.tree.children[0].overrides.name,'State=Default');assert.equal(graph.getNode(root.id).childIds.length,2);
});
test('both direction column labels disappear without removing ordinary content',()=>{
 const {graph,root}=fixture();for(const dir of ['LTR','RTL']){const label=graph.createNode('FRAME',root.id,{name:'Label',width:100,height:20});graph.createNode('TEXT',label.id,{name:dir,text:dir});graph.createNode('LINE',label.id,{name:'Column divider',width:100,height:0});}
 graph.createNode('TEXT',root.id,{name:'Content',text:'ordinary content',height:20});const p=projectLTR(graph,root);assert.equal(p.tree.children.length,1);assert.equal(p.tree.children[0].node.text,'ordinary content');
});
test('RTL heading and adjacent example disappear up to the next section',()=>{
 const {graph,root}=fixture();const header=graph.createNode('FRAME',root.id,{name:'Frame 12',y:0,height:40});graph.createNode('TEXT',header.id,{name:'Heading',text:'RTL',fontSize:20,width:800});
 const rtlBody=graph.createNode('FRAME',root.id,{name:'Component preview',y:48,height:100});graph.createNode('TEXT',rtlBody.id,{text:'RTL-only example'});
 const next=graph.createNode('FRAME',root.id,{name:'Following header',y:156,height:40});graph.createNode('TEXT',next.id,{name:'Heading',text:'Normal section'});
 const body=graph.createNode('FRAME',root.id,{name:'Normal example',y:204,height:40});const p=projectLTR(graph,root);assert.deepEqual(p.tree.children.map(c=>c.node.id),[next.id,body.id]);assert.equal(p.tree.children[0].overrides.y,0);assert.ok(p.tree.overrides.height<root.height);
});
test('ordinary Arabic data is preserved when it is not a separate direction example',()=>{
 const {graph,root}=fixture();const n=graph.createNode('TEXT',root.id,{name:'Customer name',text:'مرحبا',textDirection:'RTL'});const p=projectLTR(graph,root);assert.equal(p.tree.children[0].node.id,n.id);
});
test('right-to-left functional stories remain in the source but leave the presentation list',()=>{
 const stories={stories:[{id:'default'},{id:'rtl'},{id:'focus',inputs:{dir:'rtl'}},{id:'disabled'}]};assert.deepEqual(presentationStoryIds(stories),['default','disabled']);assert.equal(stories.stories.length,4);
});
test('saved graph validation rejects direction labels and RTL variants',()=>{
 const {graph,root}=fixture();graph.createNode('TEXT',root.id,{name:'Caption',text:'LTR'});assert.throws(()=>assertNoDirectionSplit(graph,root),/LTR\/RTL/);
});
