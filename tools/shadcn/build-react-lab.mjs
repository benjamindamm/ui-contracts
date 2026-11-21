/** Compile frozen wrappers for the executable reference lab; no source API rewriting. */
import ts from '../../apps/shadcn-reference-lab/node_modules/typescript/lib/typescript.js';
import {readFile,writeFile,mkdir,readdir} from 'node:fs/promises';import {createHash} from 'node:crypto';
const root=new URL('../../',import.meta.url),read=p=>readFile(new URL(p,root),'utf8');
const manifest=JSON.parse(await read('libraries/shadcn/sources/manifest.json'));
const inputs={},outputs={};
for(const [path,f] of Object.entries(manifest.files))if(path.includes('/registry/bases/base/ui/')&&path.endsWith('.tsx.source')){
 const text=await read('libraries/shadcn/'+path);const sha=createHash('sha256').update(text).digest('hex');if(sha!==f.sha256)throw new Error('Source drift '+path);inputs[path]=sha;
 let code=ts.transpileModule(text,{compilerOptions:{target:ts.ScriptTarget.ES2022,module:ts.ModuleKind.ESNext,jsx:ts.JsxEmit.ReactJSX}}).outputText;
 code=code.replaceAll(/"@\/registry\/bases\/base\/ui\/([^\"]+)"/g,'"./$1.mjs"').replaceAll('"@/app/(create)/components/icon-placeholder"','"../icon-placeholder.mjs"').replaceAll('"@/registry/bases/base/hooks/use-mobile"','"../hooks/use-mobile.mjs"');
 const name=path.split('/').at(-1).replace('.tsx.source','.mjs'),output='src/ui/'+name;await writeFile(new URL('apps/shadcn-reference-lab/'+output,root),code);outputs[output]=createHash('sha256').update(code).digest('hex');
}
const hookPath=manifest.families.sidebar.sources.find(p=>p.endsWith('/hooks/use-mobile.ts.source'));const hook=await read('libraries/shadcn/'+hookPath);const hookSha=createHash('sha256').update(hook).digest('hex');if(hookSha!==manifest.files[hookPath].sha256)throw new Error('Mobile hook source drift');inputs[hookPath]=hookSha;const hookCode=ts.transpileModule(hook,{compilerOptions:{target:ts.ScriptTarget.ES2022,module:ts.ModuleKind.ESNext}}).outputText;await writeFile(new URL('apps/shadcn-reference-lab/src/hooks/use-mobile.mjs',root),hookCode);outputs['src/hooks/use-mobile.mjs']=createHash('sha256').update(hookCode).digest('hex');
await writeFile(new URL('apps/shadcn-reference-lab/source-bindings.json',root),JSON.stringify({shadcnCommit:manifest.shadcnCommit,inputs,outputs,transformations:['TypeScript/JSX compilation only.','Registry absolute imports changed to local compiled wrappers.','IconPlaceholder is resolved directly to the requested Lucide icon; the source registry website icon-family chooser is outside this lab.']},null,2)+'\n');
console.log(Object.keys(inputs).length-1,'wrapper modules and one mobile hook compiled');
