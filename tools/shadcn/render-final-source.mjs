/** Render the exact normal-entry reference compositions, resolving lab-local dependencies. */
import {readFile,writeFile,mkdir} from 'node:fs/promises';import {createRequire} from 'node:module';import {pathToFileURL,fileURLToPath} from 'node:url';
const root=new URL('../../',import.meta.url),lab=new URL('apps/shadcn-reference-lab/',root),require=createRequire(new URL('package.json',lab)),ts=await import(pathToFileURL(require.resolve('typescript')).href);
const source=await readFile(new URL('src/final-compositions.jsx',lab),'utf8');let output=ts.default.transpileModule(source,{compilerOptions:{jsx:ts.default.JsxEmit.React,module:ts.default.ModuleKind.ESNext,target:ts.default.ScriptTarget.ES2022}}).outputText;
output=output.replace(/from (['"])([^'"]+)\1/g,(_,quote,name)=>'from '+JSON.stringify(name.startsWith('.')?new URL('src/'+name,lab).href:pathToFileURL(require.resolve(name)).href));
await mkdir(new URL('.runtime/shadcn-inventory/',root),{recursive:true});
const compiled=new URL('.runtime/shadcn-inventory/final-reference-ssr.mjs',root);await writeFile(compiled,output);
const {FinalCompositionLab}=await import(compiled.href),{createElement}=await import(pathToFileURL(require.resolve('react')).href),{renderToStaticMarkup}=await import(pathToFileURL(require.resolve('react-dom/server')).href);
for(const family of ['questionnaire','message-scroller','data-table'])await writeFile(new URL('.runtime/shadcn-inventory/'+family+'-projection.html',root),renderToStaticMarkup(createElement(FinalCompositionLab,{family})));
console.log('Rendered3 actual normal-entry SSR compositions');
