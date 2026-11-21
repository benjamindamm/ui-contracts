import {readdir} from 'node:fs/promises';import {execFileSync} from 'node:child_process';
const directory=new URL('./',import.meta.url);
for(const name of (await readdir(directory)).filter(n=>n==='ssr.mjs'||n.endsWith('-ssr.mjs')).sort())execFileSync(process.execPath,[new URL(name,directory).pathname],{stdio:'inherit'});
