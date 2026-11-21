/** Regression for same-ID graphs: a new file must never inherit another file's path. */
import assert from 'node:assert/strict';import {mkdir,writeFile} from 'node:fs/promises';import {createHash} from 'node:crypto';
import {SceneGraph} from './node_modules/@open-pencil/core/dist/index.js';
import {headlessRenderNodes,initCanvasKit} from './node_modules/@open-pencil/core/dist/io/formats/raster/headless.js';
import {renderIsolated} from './render-isolated.mjs';
const ck=await initCanvasKit();
const solid=v=>({type:'SOLID',color:{r:v,g:v,b:v,a:1},opacity:1,visible:true});
function path(points){const bytes=[];for(const [i,[x,y]] of points.entries()){bytes.push(i?2:1);for(const n of [x,y]){const b=new ArrayBuffer(4);new DataView(b).setFloat32(0,n,true);bytes.push(...new Uint8Array(b));}}bytes.push(0);return Uint8Array.from(bytes);}
function graph(points){const g=new SceneGraph(),p=g.getPages()[0];const f=g.createNodeWithId('fixture-frame','FRAME',p.id,{width:100,height:100,fills:[solid(1)]});g.createNodeWithId('fixture-shape','VECTOR',f.id,{width:100,height:100,fills:[solid(0)],fillGeometry:[{windingRule:'NONZERO',commandsBlob:path(points)}]});return {g,p:p.id,f:f.id};}
const a=graph([[10,10],[90,10],[10,90]]),b=graph([[10,10],[90,10],[90,90],[10,90]]);
const cachedA=await headlessRenderNodes(a.g,a.p,[a.f]);const cachedB=await headlessRenderNodes(b.g,b.p,[b.f]);
const cleanB=await renderIsolated(b.g,b.p,[b.f]);await renderIsolated(a.g,a.p,[a.f]);const repeatedB=await renderIsolated(b.g,b.p,[b.f]);
function pixel(bytes,x,y){const image=ck.MakeImageFromEncoded(bytes);try{const p=image.readPixels(x,y,{width:1,height:1,colorType:ck.ColorType.RGBA_8888,alphaType:ck.AlphaType.Unpremul,colorSpace:ck.ColorSpace.SRGB});return Array.from(p);}finally{image.delete();}}
assert.ok(pixel(cachedA,75,75)[0]>250,'triangle does not fill lower-right corner');
assert.ok(pixel(cleanB,75,75)[0]<5,'square fills lower-right corner');
assert.deepEqual(Buffer.from(cleanB),Buffer.from(repeatedB),'rendered graph is independent of preceding same-ID graph');
assert.notDeepEqual(Buffer.from(cachedB),Buffer.from(cleanB),'upstream singleton collision reproduced');
const out=new URL('../../libraries/shadcn/validation/geometry-regression/',import.meta.url);await mkdir(out,{recursive:true});const sha=b=>createHash('sha256').update(b).digest('hex');
const outputs={};for(const [name,bytes] of [['triangle.png',cachedA],['polluted-square.png',cachedB],['isolated-square.png',cleanB]]){await writeFile(new URL(name,out),bytes);outputs[name]=sha(bytes);}
const report={result:'PASS',regression:'OpenPencil 0.16.0 singleton path cache collision across independent graphs with identical node IDs',checks:{triangleLowerRight:pixel(cachedA,75,75),pollutedSquareLowerRight:pixel(cachedB,75,75),isolatedSquareLowerRight:pixel(cleanB,75,75),isolatedOrderIndependence:true},outputs};await writeFile(new URL('result.json',out),JSON.stringify(report,null,2)+'\n');console.log(JSON.stringify(report));
