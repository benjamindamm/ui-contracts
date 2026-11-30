import {spawn} from 'node:child_process';
import {fileURLToPath} from 'node:url';
const [document_id,page_id,id]=process.argv.slice(2);
if(!document_id || !page_id || !id) {
 console.error('Usage: node pilot/developer/read-selected.mjs <document-id> <page-id> <frame-id>');
 process.exit(2);
}
const root=fileURLToPath(new URL('../../',import.meta.url));
const entry=fileURLToPath(import.meta.resolve('@open-pencil/mcp/stdio'));
const child=spawn(process.execPath,[entry],{cwd:root,env:{...process.env,OPENPENCIL_MCP_ROOT:root},stdio:['pipe','pipe','pipe']});
let buf='',seq=0;const pending=new Map(),log=[];
child.stderr.on('data',b=>log.push({stderr:b.toString()}));
child.stdout.on('data',b=>{buf+=b;let i;while((i=buf.indexOf('\n'))>=0){const line=buf.slice(0,i);buf=buf.slice(i+1);if(!line)continue;try{const m=JSON.parse(line);log.push({received:m});pending.get(m.id)?.resolve(m);pending.delete(m.id);}catch(error){log.push({parseError:String(error)});}}});
child.on('error',error=>{for(const p of pending.values())p.reject(error);pending.clear();});
child.on('exit',code=>{for(const p of pending.values())p.reject(Error(`MCP exited${code}`));pending.clear();});
async function rpc(method,params){const n=++seq;const m={jsonrpc:'2.0',id:n,method,params};log.push({sent:m});const result=new Promise((resolve,reject)=>{pending.set(n,{resolve,reject});setTimeout(()=>{if(pending.delete(n))reject(Error(`Timeout ${method}`));},20000).unref();});child.stdin.write(JSON.stringify(m)+'\n');return result;}
async function call(name,args={}){const response=await rpc('tools/call',{name,arguments:args});if(response.error||response.result?.isError)throw Error(JSON.stringify(response));return response;}
try{
 await rpc('initialize',{protocolVersion:'2025-11-25',capabilities:{},clientInfo:{name:'workshop-pilot-local-reader',version:'1'}});
 child.stdin.write(JSON.stringify({jsonrpc:'2.0',method:'notifications/initialized'})+'\n');
 const documents=await call('list_documents');
 const result=await call('get_node',{document_id,page_id,id,depth:10});
 console.log(JSON.stringify({format:'workshop-pilot-local-independent-mcp-read/1',target:{document_id,page_id,id},package:'@open-pencil/mcp@0.16.0',readOnly:true,documents,result,log},null,2));
}finally{child.kill();}
