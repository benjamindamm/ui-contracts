/** Read the original local Figma source; write only an explicitly chosen new receipt. */
import {readFile,writeFile,mkdir,access} from 'node:fs/promises';
import {resolve,dirname} from 'node:path';
import {createHash} from 'node:crypto';
import {FigDocument} from '../figma-reader/node_modules/@leogcode/figma-reader/dist/fig-file.js';
import {Normalizer,displayType} from '../figma-reader/node_modules/@leogcode/figma-reader/dist/normalize.js';
import {projectedEqual} from './source_observations.mjs';
const outputArg=process.argv.indexOf('--output');
if(outputArg<0||!process.argv[outputArg+1])throw Error('--output NEW_RECEIPT required');
const root=resolve(new URL('../../',import.meta.url).pathname),out=resolve(process.argv[outputArg+1]);
if(out.startsWith(root+'/libraries/'))throw Error('Original library receipts must not be overwritten');
try{await access(out);throw Error('Receipt already exists')}catch(e){if(e.code!=='ENOENT')throw e}
const read=async p=>JSON.parse(await readFile(p,'utf8'));
const library=resolve(root,'libraries/shadcn'),source=resolve(root,'.figma-pool/shadcn.fig');
const sha256=createHash('sha256').update(await readFile(source)).digest('hex');
const doc=FigDocument.fromFile('source-audit',source,new Date()),normalizer=new Normalizer(doc);
const index=await read(library+'/library.json'),records=[];
const inventory=await read(library+'/figma/source-inventory.json');
const lookup=(obj,path)=>path.split('.').reduce((v,k)=>v?.[k],obj);
for(const relative of Object.values(index.components)){
 const folder=resolve(library,dirname(relative)),component=await read(folder+'/component.json');
 const trace=await read(folder+'/figma/traceability.json'),specimens=await read(folder+'/figma/source-specimens.json');
 const observations=await read(folder+'/figma/figma-observations.json');
 const pageId=typeof observations.page==='object'?observations.page.id:observations.pageId??observations.page;
 const page=doc.get(pageId),issues=[];
 if(!page)issues.push({kind:'missing-page',pageId});
 if((trace.sourceSha256??observations.sha256)!==sha256)issues.push({kind:'source-hash-mismatch'});
 const ids=new Set();
 for(const m of trace.specimenMappings??[])if(m.sourceNodeId)ids.add(m.sourceNodeId);
 for(const s of specimens.stories??[])if(s.view?.figmaNode)ids.add(s.view.figmaNode);
 const specimensChecked=[...ids].map(id=>{const n=doc.get(id);let owner=n;while(owner&&owner.type!=='CANVAS')owner=doc.get(owner.parentId);const valid=!!n&&owner?.id===pageId;if(!valid)issues.push({kind:'specimen-reference',id,exists:!!n,actualPage:owner?.id});return {id,exists:!!n,name:n?.name,type:n?displayType(n):null,onExpectedPage:owner?.id===pageId};});
 const inventoryPage=inventory.pages.find(p=>p.id===pageId);
 const recordedMasterIds=new Set([...(inventoryPage?.componentSets??[]).flatMap(s=>(s.variants??[]).map(v=>v.id)),...(inventoryPage?.components??[]).map(c=>c.id)]);
 const actualMasters=page?[...doc.walk(page)].filter(n=>displayType(n)==='COMPONENT'):[];
 const unrecordedMasters=actualMasters.filter(n=>!recordedMasterIds.has(n.id));
 const missingRecordedMasters=[...recordedMasterIds].filter(id=>!actualMasters.some(n=>n.id===id));
 if(unrecordedMasters.length||missingRecordedMasters.length)issues.push({kind:'inventory-master-difference',unrecorded:unrecordedMasters.map(n=>n.id),missing:missingRecordedMasters});
 const mastersWithoutSpecimen=actualMasters.filter(n=>!ids.has(n.id)).map(n=>({id:n.id,name:n.name}));
 const visualFields=['name','type','width','height','cornerRadius','opacity','fills','strokes','strokeWeight','effects','layout','text','characters','visible','constraints','component'];
 const checkedFields=new Set(),observationDifferences=[];
 const inspectObservations=obj=>{
  if(!obj||typeof obj!=='object')return;
  if(obj.id&&obj.type){
   const n=doc.get(obj.id);
   if(!n){issues.push({kind:'observation-node-missing',id:obj.id});return;}
   const actual=normalizer.node(n,0,doc.get(n.parentId));
   for(const key of visualFields)if(key in obj){
    const binding=obj.id+':'+key;if(checkedFields.has(binding))continue;checkedFields.add(binding);
    if(!projectedEqual(actual[key],obj[key]))observationDifferences.push({nodeId:obj.id,property:key,expected:obj[key],actual:actual[key]});
   }
  }
  for(const value of Object.values(obj))if(value&&typeof value==='object')inspectObservations(value);
 };
 inspectObservations(observations);
 if(['button','checkbox','switch','input'].includes(folder.split('/').at(-1)))inspectObservations(await read(library+'/figma/existing-family-supplements/'+folder.split('/').at(-1)+'.json'));
 const measurements=[];
 for(const m of trace.measurements??[]){
  const id=m.nodeId??m.sourceNodeId,n=doc.get(id),property=m.property??m.observationPath;
  const actual=n?normalizer.node(n,0):null;
  const expected=m.observed??m.value;
  let measured=property?lookup(actual,property):actual;
  if(property==='width,height,cornerRadius,fills')measured={width:actual?.width,height:actual?.height,radius:actual?.cornerRadius?.[0],surface:actual?.fills?.[0]?.color};
  const comparable=!!property&&expected!==undefined;
  const equal=comparable?projectedEqual(measured,expected):null;
  if(!n)issues.push({kind:'measurement-node-missing',id});
  measurements.push({nodeId:id,property,token:m.token??m.semanticToken,expected,actual:measured,comparable,equal,decision:m.decision});
 }
 records.push({componentId:component.id,slug:folder.split('/').at(-1),pageId,pageName:page?.name,sourceHashMatches:(trace.sourceSha256??observations.sha256)===sha256,actualMasterCount:actualMasters.length,recordedMasterCount:recordedMasterIds.size,mastersWithoutSpecimen,observationFieldsCompared:checkedFields.size,observationDifferences,specimensChecked,measurements,issues});
}
await mkdir(dirname(out),{recursive:true});
await writeFile(out,JSON.stringify({format:'shadcn-original-figma-audit/1',checkedAt:new Date().toISOString(),source:'.figma-pool/shadcn.fig',sha256,scope:'Original node existence/page ownership and redecoded trace measurement values; no visual pixel or interaction proof',records},null,2)+'\n',{flag:'wx'});
console.log(JSON.stringify({families:records.length,issues:records.reduce((n,r)=>n+r.issues.length,0),comparableMeasurements:records.flatMap(r=>r.measurements).filter(m=>m.comparable).length,unequalMeasurements:records.flatMap(r=>r.measurements).filter(m=>m.comparable&&!m.equal).length}));
