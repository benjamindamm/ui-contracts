/** Normal, explicit local regression entry point; browser receipts remain separate. */
import {readdir} from 'node:fs/promises';import {execFileSync} from 'node:child_process';
const root=new URL('../../',import.meta.url),python=new URL('tools/validation/.venv/bin/python',root).pathname;
const run=(command,args)=>execFileSync(command,args,{cwd:root,stdio:'inherit'});
run(python,['-m','unittest','tools.libraries.test_semantic_contract']);
run(python,['-m','unittest','discover','-s','tools/completeness','-p','test_*.py']);
for(const name of (await readdir(new URL('./',import.meta.url))).filter(n=>n.startsWith('test-')&&n.endsWith('.mjs')).sort())run(process.execPath,['tools/shadcn/'+name]);
for(const name of (await readdir(new URL('./',import.meta.url))).filter(n=>n.startsWith('test-')&&n.endsWith('.py')).sort())run(python,['tools/shadcn/'+name]);
run('npm',['test','--prefix','apps/shadcn-reference-lab']);
