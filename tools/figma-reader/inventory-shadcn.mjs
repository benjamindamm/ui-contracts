import { readFile, writeFile, mkdir } from 'node:fs/promises';
import { createHash } from 'node:crypto';
import { execFileSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { FigDocument } from './node_modules/@leogcode/figma-reader/dist/fig-file.js';
import { Normalizer, displayType } from './node_modules/@leogcode/figma-reader/dist/normalize.js';
const source='.figma-pool/shadcn.fig';
const sha256=createHash('sha256').update(await readFile(source)).digest('hex');
const doc=FigDocument.fromFile('shadcn',source,new Date('2026-11-12T09:48:25.567Z'));
const norm=new Normalizer(doc);
const components=JSON.parse(execFileSync(process.execPath,[fileURLToPath(new URL('./node_modules/@leogcode/figma-reader/dist/cli.js',import.meta.url)),'get-components',source],{encoding:'utf8',maxBuffer:128*1024*1024}));
const slug=s=>s.trim().toLowerCase().replace(/&/g,'and').replace(/[^a-z0-9]+/g,'-').replace(/-$/,'');
let section='metadata';
const pages=doc.pages().map(p=>{
 if(p.id==='72:2591')section='component';
 if(p.id==='1088:8215')section='block';
 if(p.id==='201:18')section='chart';
 if(p.id==='135:2')section='icon';
 const kind=/^-+$/.test(p.name)?'separator':section;
 const sets=components.componentSets.filter(s=>s.page===p.name);
 const singles=components.components.filter(s=>s.page===p.name);
 const top=doc.children(p).map(n=>({id:n.id,name:n.name,type:displayType(n)}));
 return {id:p.id,name:p.name,kind,slug:slug(p.name),top,componentSets:sets,components:singles};
});
await mkdir('libraries/shadcn/figma',{recursive:true});
await writeFile('libraries/shadcn/figma/source-inventory.json',JSON.stringify({format:'shadcn-figma-inventory/1',source,sha256,reader:'@leogcode/figma-reader 0.4.2',scope:'Every visible page, every reported component set and standalone component; hidden variants retained by get-components.',pages},null,2)+'\n');
await mkdir('.runtime/shadcn-inventory/pages',{recursive:true});
for(const p of pages.filter(p=>['component','chart','block'].includes(p.kind))){
 const nodes=[...doc.walk(doc.require(p.id))];
 const details=nodes.filter(n=>['COMPONENT','COMPONENT_SET'].includes(displayType(n))).map(n=>norm.node(n,3));
 const frames=doc.children(doc.require(p.id)).filter(n=>n.type==='FRAME');
 const data={page:p,frames:frames.map(n=>norm.node(n,3)),details};
 await writeFile(`.runtime/shadcn-inventory/pages/${p.id.replace(':','-')}.json`,JSON.stringify(data,null,2)+'\n');
 if(p.kind==='component'&&['button','checkbox','input','switch'].includes(p.slug)){
  await mkdir('libraries/shadcn/figma/existing-family-supplements',{recursive:true});
  await writeFile(`libraries/shadcn/figma/existing-family-supplements/${p.slug}.json`,JSON.stringify({...data,source,sha256,classification:'observation',scope:'Supplement covering all native parts and variants of the pre-existing family; previous draft contracts and exports are preserved. Runtime contract coverage is not inferred.'},null,2)+'\n');
 }
}
console.log(JSON.stringify(pages.map(p=>({id:p.id,name:p.name,kind:p.kind,sets:p.componentSets.length,singles:p.components.length})),null,2));
