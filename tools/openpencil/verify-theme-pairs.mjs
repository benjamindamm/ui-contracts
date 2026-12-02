// Independent readback: never accept a PASS flag from a builder receipt as proof.
import {readFile} from 'node:fs/promises';
import {parseFigFile} from './node_modules/@open-pencil/core/dist/index.js';
import {pairedCases,inspectPairs} from './theme-pairs.mjs';
import {resolveCaseThemes} from './themes.mjs';
import {STYLE} from './layout.mjs';
import {nativeSourceCases} from './native-pair-source.mjs';
import {shapeIdentity,projectedShape,sameShape} from './theme-pairs.mjs';
import {projectLTR,presentationStoryIds,DIRECTION_POLICY} from './direction-projection.mjs';
import {createHash} from 'node:crypto';
import {execFileSync} from 'node:child_process';
import {resolve,relative} from 'node:path';
try{
 const [fig,receiptPath,storiesPath,tokensPath]=process.argv.slice(2);
 const read=async p=>JSON.parse(await readFile(p,'utf8'));
 const receipt=await read(receiptPath),stories=await read(storiesPath),tokens=await read(tokensPath),mapping={};
 if(receipt.themePairing?.format!=='light-dark-pairs/1'||!Array.isArray(receipt.themePairing.cases))throw Error('Pairing metadata missing');
 if(receipt.themePairing.directionPolicy!==DIRECTION_POLICY)throw Error('LTR-only presentation policy binding missing');
 const rows=receipt.themePairing.cases;let expected=presentationStoryIds(stories),sourceCases=null,sourceGraph=null;
 if(receipt.themePairing.scope==='native-source-matrix'){
  const source=receipt.themePairing.source,root=resolve(new URL('../../',import.meta.url).pathname);
  const expectedPath=process.argv[6]??relative(root,resolve(fig));
  if(!source||! /^[a-f0-9]{40}$/.test(source.commit)||!expectedPath.startsWith('libraries/')||source.path!==expectedPath)throw Error('Invalid native source binding');
  const bytes=execFileSync('git',['show',source.commit+':'+source.path],{cwd:root,maxBuffer:128*1024*1024});
  if(createHash('sha256').update(bytes).digest('hex')!==source.sha256)throw Error('Native baseline hash mismatch');
  const original=await parseFigFile(bytes.buffer.slice(bytes.byteOffset,bytes.byteOffset+bytes.byteLength),{populate:'all'});
  const observationsPath=source.path.slice(0,source.path.lastIndexOf('/'))+'/figma/figma-observations.json';
  const observations=JSON.parse(execFileSync('git',['show',source.commit+':'+observationsPath],{cwd:root,maxBuffer:32*1024*1024}));
  sourceGraph=original;sourceCases=nativeSourceCases(original,observations);expected=sourceCases.map(c=>c.caseId);
 }
 if(JSON.stringify(rows.map(r=>r.caseId))!==JSON.stringify(expected))throw Error('Pair identities/order differ from stories');
 for(const row of rows)for(const mode of ['light','dark']){
  const ref=row[mode];if(!ref||typeof ref.nodeName!=='string'||!ref.nodeName||Object.hasOwn(mapping,ref.nodeName))throw Error('Missing/duplicate native counterpart');
  mapping[ref.nodeName]={caseId:row.caseId,mode,backgroundToken:ref.backgroundToken};
 }
 const pairs=pairedCases(expected,mapping),ids=pairs.flatMap(p=>[p.light.nodeName,p.dark.nodeName]);
 const themes=resolveCaseThemes(ids,mapping,tokens,STYLE),bytes=await readFile(fig);
 const graph=await parseFigFile(bytes.buffer.slice(bytes.byteOffset,bytes.byteOffset+bytes.byteLength),{populate:'all'});
 const result=inspectPairs(graph,pairs,themes);
 if(sourceCases)for(let i=0;i<pairs.length;i++)for(const mode of ['light','dark']){
  const n=[...graph.getAllNodes()].find(n=>n.name===pairs[i][mode].nodeName);
  const expectedShape=projectedShape(projectLTR(sourceGraph,sourceCases[i][mode]).tree);
  if(!sameShape(shapeIdentity(graph,n),expectedShape))throw Error('Native LTR projection contents/geometry changed: '+pairs[i].caseId+' '+mode);
 }
 console.log(JSON.stringify(result));
}catch(error){console.log(JSON.stringify({overall:'FAIL',detail:String(error.message)}));process.exitCode=2;}
