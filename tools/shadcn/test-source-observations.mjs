import test from 'node:test';
import assert from 'node:assert/strict';
import {projectedEqual} from './source_observations.mjs';
test('reader metadata is not a visual difference',()=>assert.equal(projectedEqual({type:'SOLID',color:'#E7000B',opacity:0.1,variable:'destructive-subtle'},{color:'#E7000B',opacity:0.1}),true));
test('wrong color and alpha are still differences',()=>{
 assert.equal(projectedEqual({color:'#64748B',opacity:0.1},{color:'#94A3B8',opacity:0.1}),false);
 assert.equal(projectedEqual({color:'#E7000B',opacity:1},{color:'#E7000B',opacity:0.1}),false);
});
test('missing nested properties and changed dimensions fail',()=>{
 assert.equal(projectedEqual({}, {layout:{gap:8}}),false);
 assert.equal(projectedEqual({width:31}, {width:32}),false);
});
test('ordered arrays, zero, and false keep their meaning',()=>{
 assert.equal(projectedEqual([4,10,4,10],[4,10,4,10]),true);
 assert.equal(projectedEqual([10,4,10,4],[4,10,4,10]),false);
 assert.equal(projectedEqual(undefined,0),false);
 assert.equal(projectedEqual(true,false),false);
});
