/** Extract exact exported wrapper prop types and native slots from pinned TSX. */
import ts from '../../apps/shadcn-react/node_modules/typescript/lib/typescript.js';
import {readFile,writeFile} from 'node:fs/promises';
const root=new URL('../../',import.meta.url);const manifest=JSON.parse(await readFile(new URL('libraries/shadcn/sources/manifest.json',root)));
const api={format:'shadcn-react-api-inventory/1',shadcnCommit:manifest.shadcnCommit,families:{}};
for(const [slug,family] of Object.entries(manifest.families)){
 const path=family.sources.find(p=>p.includes('/ui/')&&p.endsWith('.tsx.source'));
 if(!path){api.families[slug]={kind:'documented-composition',sources:family.sources};continue;}
 const text=await readFile(new URL('libraries/shadcn/'+path,root),'utf8');const source=ts.createSourceFile(path,text,ts.ScriptTarget.Latest,true,ts.ScriptKind.TSX);
 const exports=new Set();for(const st of source.statements){if(ts.isExportDeclaration(st)&&st.exportClause&&ts.isNamedExports(st.exportClause))for(const e of st.exportClause.elements)exports.add((e.propertyName??e.name).text);if(st.modifiers?.some(m=>m.kind===ts.SyntaxKind.ExportKeyword)&&st.name)exports.add(st.name.text);}
 const functions=[];
 for(const st of source.statements){if(!ts.isFunctionDeclaration(st)||!st.name||!exports.has(st.name.text))continue;
  const defaults={};for(const p of st.parameters)if(ts.isObjectBindingPattern(p.name))for(const binding of p.name.elements)if(binding.initializer)defaults[binding.name.getText(source)]=binding.initializer.getText(source);
  const props=st.parameters[0]?.type?.getText(source)??'No props parameter';const location=source.getLineAndCharacterOfPosition(st.getStart(source));
  const slots=[...st.getText(source).matchAll(/data-slot="([^"]+)"/g)].map(m=>m[1]);
  functions.push({name:st.name.text,propsType:props,defaults,slots,sourceLine:location.line+1,sourceEndLine:source.getLineAndCharacterOfPosition(st.end).line+1});
 }
 const aliases=source.statements.filter(st=>ts.isVariableStatement(st)).flatMap(st=>st.declarationList.declarations).filter(d=>ts.isIdentifier(d.name)&&exports.has(d.name.text)).map(d=>({name:d.name.text,expression:d.initializer?.getText(source),sourceLine:source.getLineAndCharacterOfPosition(d.getStart(source)).line+1}));
 const deps=[...text.matchAll(/from "@\/registry\/bases\/base\/ui\/([^"]+)"/g)].map(m=>m[1]);
 const types=source.statements.filter(st=>(ts.isTypeAliasDeclaration(st)||ts.isInterfaceDeclaration(st))&&exports.has(st.name.text)).map(st=>({name:st.name.text,definition:st.getText(source),sourceLine:source.getLineAndCharacterOfPosition(st.getStart(source)).line+1}));
 api.families[slug]={kind:'react-source-wrapper',path,exports:[...exports],functions,aliases,types,composition:[...new Set(deps)],primitiveModules:family.primitiveModules,primitiveDocs:family.primitiveDocs??[]};
}
// The native Toggle/ToggleGroup page is one family, with a second source module.
const togglePath=manifest.families['toggle-group'].sources.find(p=>p.endsWith('/ui/toggle.tsx.source'));
if(togglePath){
 const text=await readFile(new URL('libraries/shadcn/'+togglePath,root),'utf8');
 const source=ts.createSourceFile(togglePath,text,ts.ScriptTarget.Latest,true,ts.ScriptKind.TSX);
 const exported=new Set();for(const st of source.statements)if(ts.isExportDeclaration(st)&&st.exportClause&&ts.isNamedExports(st.exportClause))for(const entry of st.exportClause.elements)exported.add((entry.propertyName??entry.name).text);
 api.families['toggle-group'].supplementaryExports=[...exported];
 api.families['toggle-group'].supplementaryAliases=source.statements.filter(st=>ts.isVariableStatement(st)).flatMap(st=>st.declarationList.declarations).filter(d=>ts.isIdentifier(d.name)&&exported.has(d.name.text)).map(d=>({name:d.name.text,sourcePath:togglePath,expression:d.initializer?.getText(source),sourceLine:source.getLineAndCharacterOfPosition(d.getStart(source)).line+1}));
 api.families['toggle-group'].supplementaryFunctions=source.statements.filter(st=>ts.isFunctionDeclaration(st)&&st.name?.text==='Toggle').map(st=>{
  const defaults={};for(const binding of st.parameters[0].name.elements)if(binding.initializer)defaults[binding.name.getText(source)]=binding.initializer.getText(source);
  return {name:st.name.text,sourcePath:togglePath,propsType:st.parameters[0].type.getText(source),defaults,slots:[...st.getText(source).matchAll(/data-slot="([^"]+)"/g)].map(m=>m[1]),sourceLine:source.getLineAndCharacterOfPosition(st.getStart(source)).line+1,sourceEndLine:source.getLineAndCharacterOfPosition(st.end).line+1};
 });
}
await writeFile(new URL('libraries/shadcn/sources/react-api-inventory.json',root),JSON.stringify(api,null,2)+'\n');console.log(Object.keys(api.families).length,'families');
