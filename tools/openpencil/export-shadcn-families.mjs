/** Source-driven native extract exporter. Usage: node ... [slug ...]. Existing output pairs are verified, not overwritten. */
import assert from 'node:assert/strict';
import {readFile,writeFile,readdir} from 'node:fs/promises';
import {createHash} from 'node:crypto';
import {parseFigFile,exportFigFile} from './node_modules/@open-pencil/core/dist/index.js';
import {extractPageContext} from './node_modules/@open-pencil/core/dist/io/subgraph.js';
import {initCanvasKit} from './node_modules/@open-pencil/core/dist/io/formats/raster/headless.js';
import {renderIsolated} from './render-isolated.mjs';
import {loadShadcnRenderFonts} from './shadcn-rendering.mjs';
const hash=b=>createHash('sha256').update(b).digest('hex');
const array=b=>Uint8Array.from(b).buffer;
const root=new URL('../../',import.meta.url);
const read=p=>readFile(new URL(p,root));
const inventory=JSON.parse(await read('libraries/shadcn/figma/source-inventory.json'));
const bytes=await read(inventory.source);assert.equal(hash(bytes),inventory.sha256);
const requested=process.argv.slice(2);
const families=[];
for(const slug of await readdir(new URL('libraries/shadcn/components/',root))){
 if(requested.length&&!requested.includes(slug))continue;
 if(['button','input','checkbox','switch'].includes(slug))continue;
 const base=`libraries/shadcn/components/${slug}/`;
 const observations=JSON.parse(await read(base+'figma/figma-observations.json'));
 const receipt=await read(base+'validation/preview-check.json').then(b=>JSON.parse(b)).catch(()=>null);
 if(receipt){
  assert.equal(hash(await read(base+slug+'.fig')),receipt.outputs[slug+'.fig']);
  assert.equal(hash(await read(base+'preview.png')),receipt.outputs['preview.png']);
  console.log('verified existing',slug);continue;
 }
 families.push({slug,base,observations});
}
if(!families.length)process.exit(0);
console.log('parsing native file');
const source=await parseFigFile(array(bytes),{populate:'all'});
console.log('parsed', [...source.getAllNodes()].length,'nodes');
const bySource=new Map([...source.getAllNodes()].map(n=>[n.source?.id,n]));
const nativeId=id=>(bySource.get(id)||source.getNode(id))?.id;
await initCanvasKit();
const fontInputs=await loadShadcnRenderFonts();
for(const {slug,base,observations} of families){
 const pageId=nativeId(observations.page.id);
 const frameIds=observations.frames.map(n=>nativeId(n.id));
 assert.ok(frameIds.length,slug+' source frames');
 // Include all native component families on the page and dependency variants.
 const graph=extractPageContext(source,pageId,frameIds,{componentSets:true});
 const frame=graph.getNode(frameIds[0]);assert.ok(frame,slug+' source frame');
 const fig=await exportFigFile(graph);
 const readback=await parseFigFile(array(fig),{populate:'all'});
 const all=[...readback.getAllNodes()];
 // IDs may be remapped by exporter: validate native source IDs when present, otherwise name and dimensions.
 const checked=[];
 for(const id of frameIds){
  const original=graph.getNode(id);
  const actual=all.find(n=>n.name===original.name&&Math.abs(n.width-original.width)<0.05&&Math.abs(n.height-original.height)<0.05);
  assert.ok(actual,slug+' readback '+id);
  assert.ok(actual.childIds.length>0,slug+' editable children '+id);
  checked.push({sourceNode:original.source?.id??id,importedNode:id,readbackNode:actual.id,name:actual.name,width:actual.width,height:actual.height,children:actual.childIds.length});
 }
 // Render exported editable readback. Whole documentation overview, bounded pixels.
 const maxWidth=Math.max(...frameIds.map(id=>graph.getNode(id).width));
 const maxHeight=Math.max(...frameIds.map(id=>graph.getNode(id).height));
 const scale=Math.min(1,1600/maxWidth,3600/maxHeight);
 const png=Buffer.from(await renderIsolated(readback,readback.pageOf(checked[0].readbackNode),checked.map(n=>n.readbackNode),{scale,format:'PNG'}));
 assert.equal(png.subarray(0,8).toString('hex'),'89504e470d0a1a0a');
 const pngSize=[png.readUInt32BE(16),png.readUInt32BE(20)];assert.ok(pngSize.every(n=>n>0));
 const specimenPath=await read(base+'figma/source-specimens.json').then(()=>base+'figma/source-specimens.json').catch(()=>base+'stories.json');
 const inputNames=[base+'component.json',base+'figma/figma-observations.json',specimenPath,'tools/openpencil/export-shadcn-families.mjs','tools/openpencil/shadcn-rendering.mjs'];
 const inputs={...fontInputs,...Object.fromEntries(await Promise.all(inputNames.map(async p=>[p,hash(await read(p))])))};
 const receipt={format:'shadcn-native-preview-check/1',source:{path:inventory.source,sha256:inventory.sha256,page:observations.page.id},inputs,outputs:{[slug+'.fig']:hash(fig),'preview.png':hash(png)},checks:{nativeExtract:true,editableReadbackFrames:checked,nodeCount:all.length,sourceFrameIds:observations.frames.map(n=>n.id),importedFrameIds:frameIds,pngSize,renderScale:scale},limitations:['Static native import, not a running UI.','PNG is a scaled documentation overview, not a pixel fidelity comparison.','Source images and variable dependencies are retained where the importer resolves them.','Local Inter, Geist and Arabic fallback are supplied; other source fonts may render with fallback.']};
 for(const [name,b] of [[slug+'.fig',fig],['preview.png',png],['validation/preview-check.json',JSON.stringify(receipt,null,2)+'\n']])await writeFile(new URL(base+name,root),b,{flag:'wx'});
 console.log('exported',slug,fig.length,pngSize.join('x'),all.length);
}
