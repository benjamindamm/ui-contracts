/** A normal SSR render must not depend on a leftover import-work directory. */
import test from 'node:test';
import assert from 'node:assert/strict';
import {mkdtemp,mkdir,cp,symlink,readFile,rm,access} from 'node:fs/promises';
import {tmpdir} from 'node:os';
import {join} from 'node:path';
import {fileURLToPath} from 'node:url';
import {execFileSync} from 'node:child_process';
const root=new URL('../../',import.meta.url);
test('final composition SSR bootstraps its own empty runtime directory',async()=>{
 const temp=await mkdtemp(join(tmpdir(),'shadcn-render-bootstrap-'));
 try {
  const tools=join(temp,'tools/shadcn'),lab=join(temp,'apps/shadcn-reference-lab');
  await mkdir(tools,{recursive:true});await mkdir(lab,{recursive:true});
  await cp(new URL('tools/shadcn/render-final-source.mjs',root),join(tools,'render-final-source.mjs'));
  await cp(new URL('apps/shadcn-reference-lab/package.json',root),join(lab,'package.json'));
  await cp(new URL('apps/shadcn-reference-lab/src',root),join(lab,'src'),{recursive:true});
  await symlink(fileURLToPath(new URL('apps/shadcn-reference-lab/node_modules',root)),join(lab,'node_modules'),'dir');
  await assert.rejects(access(join(temp,'.runtime')));
  execFileSync(process.execPath,[join(tools,'render-final-source.mjs')],{cwd:temp,stdio:'pipe'});
  for(const family of ['questionnaire','message-scroller','data-table']){
   const html=await readFile(join(temp,'.runtime/shadcn-inventory',family+'-projection.html'),'utf8');
   assert.ok(html.trim().startsWith('<'),family+' actual SSR output');
  }
 } finally {await rm(temp,{recursive:true,force:true});}
});
