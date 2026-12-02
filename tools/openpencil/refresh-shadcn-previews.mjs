/** Render the actual exported native readback with a local Arabic fallback; never mutates FIG files. */
import assert from 'node:assert/strict';
import {readFile,writeFile,readdir,mkdir} from 'node:fs/promises';
import {createHash} from 'node:crypto';
import {parseFigFile} from './node_modules/@open-pencil/core/dist/index.js';
import {initCanvasKit} from './node_modules/@open-pencil/core/dist/io/formats/raster/headless.js';
import {renderIsolated} from './render-isolated.mjs';
import {loadShadcnRenderFonts} from './shadcn-rendering.mjs';
import {execFileSync} from 'node:child_process';
const root=new URL('../../',import.meta.url);const read=p=>readFile(new URL(p,root));
const hash=b=>createHash('sha256').update(b).digest('hex');
await initCanvasKit();const fontInputs=await loadShadcnRenderFonts();
const selected=process.argv.slice(2);
for(const slug of await readdir(new URL('libraries/shadcn/components/',root))){
 if(selected.length&&!selected.includes(slug))continue;
 const base=`libraries/shadcn/components/${slug}/`;
 const receipt=JSON.parse(await read(base+'validation/preview-check.json'));
 if(receipt.themePairing?.format==='light-dark-pairs/1'){
  const fig=await read(base+slug+'.fig');assert.equal(hash(fig),receipt.outputs[slug+'.fig']);
  const checked=JSON.parse(execFileSync('node',[new URL('tools/openpencil/verify-theme-pairs.mjs',root).pathname,new URL(base+slug+'.fig',root).pathname,new URL(base+'validation/preview-check.json',root).pathname,new URL(base+'stories.json',root).pathname,new URL('libraries/shadcn/tokens.json',root).pathname],{encoding:'utf8'}));assert.equal(checked.overall,'PASS_LIMITED');
  const graph=await parseFigFile(Uint8Array.from(fig).buffer,{populate:'all'}),board=[...graph.getAllNodes()].find(n=>n.name==='Presentation');assert.ok(board);
  const scale=receipt.rasterScale;assert.ok(Number.isFinite(scale)&&scale>0&&scale<=1);
  const png=Buffer.from(await renderIsolated(graph,graph.pageOf(board.id),[board.id],{scale,format:'PNG'}));
  receipt.outputs['preview.png']=hash(png);receipt.previewRevision={method:'Paired native FIG readback after independent parity check',pngSize:[png.readUInt32BE(16),png.readUInt32BE(20)],renderScale:scale,fontInputs};
  await writeFile(new URL(base+'preview.png',root),png);await writeFile(new URL(base+'validation/preview-check.json',root),JSON.stringify(receipt,null,2)+'\n');console.log('paired-readback-preview',slug);continue;
 }
 if(['button','checkbox','input','switch'].includes(slug))continue;
 const fig=await read(base+slug+'.fig');
 const graph=await parseFigFile(Uint8Array.from(fig).buffer,{populate:'all'});
 const nodes=[...graph.getAllNodes()];
 const observations=JSON.parse(await read(base+'figma/figma-observations.json'));
 assert.equal(hash(fig),receipt.outputs[slug+'.fig']);
 const frames=observations.frames.map(frame=>{
  const actual=nodes.find(n=>n.name===frame.name&&n.childIds.length>0&&n.type==='FRAME');assert.ok(actual,slug+' source documentation frame');return {source:frame,node:actual};
 });
 assert.ok(frames.length);
 const pageId=graph.pageOf(frames[0].node.id);const ids=frames.map(f=>f.node.id);
 const scale=Math.min(1,1600/Math.max(...frames.map(f=>f.node.width)),3600/Math.max(...frames.map(f=>f.node.height)));
 const png=Buffer.from(await renderIsolated(graph,pageId,ids,{scale,format:'PNG'}));
 const pngSize=[png.readUInt32BE(16),png.readUInt32BE(20)];assert.ok(pngSize.every(n=>n>0));
 receipt.source.page=observations.page.id;
 receipt.outputs['preview.png']=hash(png);
 receipt.previewRevision={method:'Exported FIG readback with local fonts and Arabic fallback',inputs:{...fontInputs,'tools/openpencil/refresh-shadcn-previews.mjs':hash(await read('tools/openpencil/refresh-shadcn-previews.mjs')),'tools/openpencil/shadcn-rendering.mjs':hash(await read('tools/openpencil/shadcn-rendering.mjs')),'tools/openpencil/render-isolated.mjs':hash(await read('tools/openpencil/render-isolated.mjs'))},sourceFrames:frames.map(({source,node})=>({sourceNode:source.id,readbackNode:node.id,sourceSize:[source.width,source.height],readbackSize:[node.width,node.height],geometryMatch:Math.abs(source.width-node.width)<0.05&&Math.abs(source.height-node.height)<0.05})),pngSize,renderScale:scale,arabicFallback:'Noto Naskh Arabic'};
 receipt.limitations=receipt.limitations.filter(t=>!t.startsWith('Only local Inter'));
 receipt.limitations.push('Local Inter and Geist plus Noto Naskh Arabic fallback are supplied. Other source font families may fall back. Native source and readback dimensions are compared in previewRevision; importer layout changes remain explicit.');
 // Preserve the initial technical receipt locally before replacing this newly generated current render.
 await mkdir(new URL(base+'work/',root),{recursive:true});
 await writeFile(new URL(base+'work/preview-check-before-font-fix.json',root),await read(base+'validation/preview-check.json'),{flag:'wx'}).catch(e=>{if(e.code!=='EEXIST')throw e;});
 await writeFile(new URL(base+'preview.png',root),png);
 await writeFile(new URL(base+'validation/preview-check.json',root),JSON.stringify(receipt,null,2)+'\n');
 console.log('readback-preview',slug,pngSize.join('x'),frames.every(f=>Math.abs(f.source.width-f.node.width)<.05&&Math.abs(f.source.height-f.node.height)<.05)?'source-size':'layout-difference');
}
