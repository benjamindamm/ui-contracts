/** New candidates only: materialize every displayed native source case in both modes. */
import {readFile,writeFile,mkdir,stat} from 'node:fs/promises';
import {resolve,join,relative} from 'node:path';
import {createHash} from 'node:crypto';
import {execFileSync} from 'node:child_process';
import {SceneGraph,parseFigFile,exportFigFile} from './node_modules/@open-pencil/core/dist/index.js';
import {resolvedPaintBindings} from './node_modules/@open-pencil/scene-graph/dist/chunks/index.js';
import {nativeSourceCases} from './native-pair-source.mjs';
import {projectLTR,DIRECTION_POLICY} from './direction-projection.mjs';
import {apply,plan,caseBounds,STYLE} from './layout.mjs';
import {resolveCaseThemes} from './themes.mjs';
import {inspectPairs} from './theme-pairs.mjs';
import {renderIsolated} from './render-isolated.mjs';
import {loadShadcnRenderFonts} from './shadcn-rendering.mjs';
const root=resolve(new URL('../../',import.meta.url).pathname),args=process.argv.slice(2),out=resolve(args.shift()??'');
if(!out.startsWith(root+'/.runtime/'))throw Error('Use a new .runtime candidate directory; never overwrite a released design');
const commit=execFileSync('git',['rev-parse','v0.1.0^{commit}'],{cwd:root,encoding:'utf8'}).trim();
const index=JSON.parse(await readFile(join(root,'libraries/shadcn/library.json'),'utf8'));
const tokens=JSON.parse(await readFile(join(root,'libraries/shadcn/tokens.json'),'utf8'));
const sha=b=>createHash('sha256').update(b).digest('hex');
const readSource=path=>execFileSync('git',['show',commit+':'+path],{cwd:root,maxBuffer:128*1024*1024});
const fontInputs=await loadShadcnRenderFonts();
const skip=new Set(['id','type','parentId','childIds','source','componentId','derivedLayout','textPicture','derivedTextGlyphs','textPathData','textPathBox']);
for(const ref of Object.values(index.components)){
 const slug=ref.split('/')[1];if(args.length&&!args.includes(slug))continue;
 const target=join(out,slug);try{await stat(target);throw Error('Candidate already exists: '+target);}catch(e){if(e.code!=='ENOENT')throw e;}
 const sourcePath=`libraries/shadcn/components/${slug}/${slug}.fig`,bytes=readSource(sourcePath);
 const source=await parseFigFile(bytes.buffer.slice(bytes.byteOffset,bytes.byteOffset+bytes.byteLength),{populate:'all'});
 const observations=JSON.parse(readSource(`libraries/shadcn/components/${slug}/figma/figma-observations.json`));
 const original=nativeSourceCases(source,observations),graph=new SceneGraph(),page=graph.getPages()[0],cases=[],pairs=[],mapping={};
 for(const [key,val] of source.images)graph.images.set(key,val);
 let changedPaintNodes=0;const directionProjection=[];
 for(const [i,row] of original.entries()){
  const pair={caseId:row.caseId};
  for(const mode of ['light','dark']){
   const projected=projectLTR(source,row[mode]);directionProjection.push({caseId:row.caseId,mode,removedRoots:projected.removed.length,reasons:projected.reasons});
   const modes={};if(row.nativeModes)for(const col of source.variableCollections.values()){
    const selected=col.modes.find(m=>m.name.toLowerCase().startsWith(mode));if(selected)modes[col.id]=selected.modeId;
   }
   const copy=(tree,parent,isRoot=false)=>{
    const n=tree.node;
    if(row.nativeModes){source.updateNode(n.id,{variableModes:{...n.variableModes,...modes}});const paints=resolvedPaintBindings(source,n);
     if(Object.keys(paints).some(k=>JSON.stringify(paints[k])!==JSON.stringify(n[k])))changedPaintNodes++;
     if(Object.keys(paints).length)source.updateNode(n.id,paints);
    }
    const props=structuredClone(Object.fromEntries(Object.entries(n).filter(([k])=>!skip.has(k))));
    Object.assign(props,tree.overrides);
    // Imported instance source addresses cannot safely be duplicated by the 0.16 exporter.
    // Materialized descendants stay native/editable; source identity remains in the receipt.
    props.layoutMode='NONE';props.variableModes={};props.boundVariables={};props.isStateGroup=false;
    if(props.styleRuns)props.styleRuns=props.styleRuns.map(run=>{const style={...run.style};if(row.nativeModes&&style.boundVariables){const paints=resolvedPaintBindings(source,{...n,...style,id:n.id,fills:style.fills??n.fills,strokes:style.strokes??n.strokes});Object.assign(style,paints);}style.boundVariables={};return {...run,style};});
    if(isRoot){props.name=`pair-${i}/${mode}`;props.x=0;props.y=0;}
    const node=graph.createNode(['INSTANCE','COMPONENT','COMPONENT_SET'].includes(n.type)?'FRAME':n.type,parent,props);
    for(const child of tree.children)copy(child,node.id);return node;
   };
   const node=copy(projected.tree,page.id,true);cases.push(node);pair[mode]={nodeName:node.name,backgroundToken:`theme.${mode}.background`};mapping[node.name]={mode,caseId:row.caseId,backgroundToken:pair[mode].backgroundToken};
  }
  pairs.push(pair);
 }
 const ids=cases.map(n=>n.name),themes=resolveCaseThemes(ids,mapping,tokens,STYLE),layout=plan(cases.map(n=>caseBounds(graph,n)),2);
 apply(graph,cases,ids,layout,{title:slug,subtitle:`${pairs.length} dargestellte Quellenfälle · jeweils Light / Dark`,fontFamily:'Inter',pairs,caseThemes:themes});
 const fig=await exportFigFile(graph),parsed=await parseFigFile(fig.buffer.slice(fig.byteOffset,fig.byteOffset+fig.byteLength),{populate:'all'});
 const pairing=inspectPairs(parsed,pairs,themes);
 const scale=Math.min(1,2000/layout.width,6000/layout.height,Math.sqrt(12000000/(layout.width*layout.height)));
 const p=parsed.getPages()[0],png=await renderIsolated(parsed,p.id,p.childIds,{scale,format:'PNG'});
 const receipt={overall:'PASS_LIMITED',release:false,scope:'native-source-matrix-light-dark-parity',style:STYLE.version,
  themePairing:{format:'light-dark-pairs/1',directionPolicy:DIRECTION_POLICY,scope:'native-source-matrix',source:{commit,path:sourcePath,sha256:sha(bytes)},cases:pairs,check:pairing},
  directionProjection,
  changedPaintNodes,nativeModeResolution:original.some(r=>r.nativeModes),materializedInstances:true,
  layout,rasterScale:scale,fontInputs,
  previewRevision:{method:'New native materialized Light/Dark readback; original editable source bound by Git commit and SHA-256',pngSize:[Buffer.from(png).readUInt32BE(16),Buffer.from(png).readUInt32BE(20)],renderScale:scale},
  outputs:{[slug+'.fig']:sha(fig),'preview.png':sha(png)},
  notChecked:['Every semantic/runtime story: this matrix covers all cases displayed in the bound native baseline','Pixel identity with browser or Figma','Interactivity, accessibility or contrast certification','Reusable imported instance linkage: descendants are materialized to avoid ambiguous source addresses']};
 await mkdir(target,{recursive:true});await writeFile(join(target,slug+'.fig'),fig,{flag:'wx'});await writeFile(join(target,'preview.png'),png,{flag:'wx'});await writeFile(join(target,'preview-check.json'),JSON.stringify(receipt,null,2)+'\n',{flag:'wx'});
 console.log(JSON.stringify({slug,pairs:pairs.length,changedPaintNodes,figBytes:fig.length,pngBytes:png.length}));
}
