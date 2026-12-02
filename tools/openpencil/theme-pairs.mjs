// Presentation identities are explicit; never derive a state from colors or counts.
import {assertNoDirectionSplit} from './direction-projection.mjs';
export function pairedCases(storyIds,mapping){
 if(!Object.values(mapping).some(v=>v?.caseId!==undefined))return null;
 if(!storyIds.length||new Set(storyIds).size!==storyIds.length)throw Error('Pairing requires unique story ids');
 const pairs=new Map(storyIds.map(id=>[id,{}]));
 for(const [nodeName,entry] of Object.entries(mapping)){
  if(!pairs.has(entry?.caseId)||!['light','dark'].includes(entry.mode))throw Error('Unknown pairing identity or mode: '+nodeName);
  const pair=pairs.get(entry.caseId);if(pair[entry.mode])throw Error('Duplicate '+entry.mode+' counterpart: '+entry.caseId);
  pair[entry.mode]={nodeName,backgroundToken:entry.backgroundToken};
 }
 return [...pairs].map(([caseId,pair])=>{
  if(!pair.light||!pair.dark)throw Error('Missing Light/Dark counterpart: '+caseId);
  return {caseId,...pair};
 });
}
export const pairCaption=(caseId,mode,index)=>`${String(index+1).padStart(2,'0')}  ${caseId} · ${mode==='light'?'Light':'Dark'}`;
export function shapeIdentity(graph,node,root=true){
 const keys=['type','width','height','cornerRadius','opacity','visible','clipsContent','rotation'];
 // Native LINE records serialize their straight geometry through extent/rotation;
 // VECTOR paths, including curves, retain and compare the full network.
 if(node.type==='VECTOR')keys.push('vectorNetwork');
 if(node.type==='TEXT')keys.push('text','fontFamily','fontSize','fontWeight','lineHeight');
 if(!root)keys.push('name','x','y');
 const round=v=>typeof v==='number'?Math.round(v*1000)/1000:Array.isArray(v)?v.map(round):v&&typeof v==='object'?Object.fromEntries(Object.entries(v).map(([k,x])=>[k,round(x)])):v;
 const props=Object.fromEntries(keys.filter(k=>node[k]!==undefined).map(k=>[k,round(node[k])]));
 if(['INSTANCE','COMPONENT','COMPONENT_SET'].includes(props.type))props.type='FRAME';
 return {properties:props,children:node.childIds.map(id=>shapeIdentity(graph,graph.getNode(id),false))};
}
export function sameShape(a,b){
 if(typeof a==='number'&&typeof b==='number')return Math.abs(a-b)<=0.005;
 if(a===b)return true;
 if(!a||!b||typeof a!=='object'||typeof b!=='object'||Array.isArray(a)!==Array.isArray(b))return false;
 const keys=Object.keys(a);return keys.length===Object.keys(b).length&&keys.every(k=>Object.hasOwn(b,k)&&sameShape(a[k],b[k]));
}
export function projectedShape(tree,root=true){
 const single=shapeIdentity(null,{...tree.node,...tree.overrides,childIds:[]},root);
 single.children=tree.children.map(c=>projectedShape(c,false));return single;
}
export function inspectPairs(graph,pairs,themes){
 const all=[...graph.getAllNodes()],used=new Set();let previousY=-Infinity;
 const boards=all.filter(n=>n.name==='Presentation');if(boards.length!==1)throw Error('Expected one Presentation board');
 const board=boards[0];
 if(board.visible===false||board.opacity===0)throw Error('Hidden Presentation board');
 const cards=board.childIds.map(id=>graph.getNode(id)).filter(n=>n.name.startsWith('Case / '));
 if(cards.length!==pairs.length*2)throw Error('Unaccounted or missing presentation cards');
 const matches=(p,hex)=>p?.type==='SOLID'&&p.visible!==false&&(p.opacity??1)===1&&(p.color?.a??1)===1&&['r','g','b'].every((k,j)=>Math.abs(p.color[k]-parseInt(hex.slice(1+j*2,3+j*2),16)/255)<1e-5);
 const rows=pairs.map((pair,index)=>{
  const nodes={};
  for(const [offset,mode] of ['light','dark'].entries()){
   const ref=pair[mode],found=all.filter(n=>(n.name===ref.nodeName||n.name.endsWith(' / '+ref.nodeName))&&graph.getNode(n.parentId)?.name==='Case / '+ref.nodeName);
   if(found.length!==1)throw Error('Missing or ambiguous native case: '+ref.nodeName);
   const n=found[0],card=graph.getNode(n.parentId),theme=themes[index*2+offset];
   assertNoDirectionSplit(graph,n);
   if(used.has(n.id))throw Error('Same native node reused across counterparts');used.add(n.id);
   if(!['FRAME','GROUP','COMPONENT','INSTANCE'].includes(n.type)||n.visible===false||n.opacity===0||card?.parentId!==board.id||card.name!=='Case / '+ref.nodeName||card.visible===false||card.opacity===0||card.clipsContent)throw Error('Invalid/hidden native counterpart: '+ref.nodeName);
   const captions=card.childIds.map(id=>graph.getNode(id)).filter(n=>n.name==='presentation/caption');
   if(captions.length!==1||captions[0].text!==pairCaption(pair.caseId,mode,index)||captions[0].visible===false)throw Error('Counterpart caption mismatch');
   if(card.fills.length!==1||!matches(card.fills[0],theme.background))throw Error('Counterpart background mismatch');
   nodes[mode]={n,card,theme};
  }
  const a=nodes.light,b=nodes.dark;
  if(a.card.y!==b.card.y||a.card.x>=b.card.x||a.card.width!==b.card.width||a.card.height!==b.card.height||a.n.x!==b.n.x||a.n.y!==b.n.y||a.card.y<=previousY)throw Error('Light/Dark order or layout mismatch');
  if(!sameShape(shapeIdentity(graph,a.n),shapeIdentity(graph,b.n)))throw Error('Light/Dark content, state geometry or label mismatch');
  previousY=a.card.y;
  const brightness=hex=>[1,3,5].reduce((sum,i)=>sum+parseInt(hex.slice(i,i+2),16),0);
  if(brightness(b.theme.background)>=brightness(a.theme.background))throw Error('Dark background must be darker than its Light counterpart');
  return {caseId:pair.caseId,lightNode:a.n.id,darkNode:b.n.id};
 });
 return {format:'light-dark-pairs/1',overall:'PASS_LIMITED',pairs:rows.length,rows,notChecked:['Semantic correctness of the component colors and internal state','Pixel or accessibility equivalence']};
}
