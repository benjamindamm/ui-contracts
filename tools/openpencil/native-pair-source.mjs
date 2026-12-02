// Derive the entire displayed source matrix, never a hand-picked subset of pairs.
export function nativeSourceCases(graph,observations=null){
 const all=[...graph.getAllNodes()],modes={light:new Map(),dark:new Map()};
 for(const n of all){const m=/^(light|dark) \/ (.+)$/i.exec(n.name);if(m&&['FRAME','GROUP','COMPONENT','INSTANCE'].includes(n.type)){
  const rows=modes[m[1].toLowerCase()];if(rows.has(m[2]))throw Error('Ambiguous native source state: '+m[2]);rows.set(m[2],n);
 }}
 if(modes.light.size||modes.dark.size){
  const keys=[...new Set([...modes.light.keys(),...modes.dark.keys()])];
  if(keys.some(k=>!modes.light.has(k)||!modes.dark.has(k)))throw Error('Existing native source has unmatched theme states');
  return keys.map(caseId=>({caseId,light:modes.light.get(caseId),dark:modes.dark.get(caseId),nativeModes:false}));
 }
 // Dependency pages can precede the actual documentation page. Match the bound
 // original source frames, never page order or a guessed component name.
 if(!observations?.frames?.length)throw Error('Bound native source-frame observations required');
 const frames=observations.frames.map(frame=>{
  const found=all.filter(n=>n.name===frame.name&&n.childIds.length&&Math.abs(n.width-frame.width)<0.1&&Math.abs(n.height-frame.height)<0.1);
  if(found.length!==1)throw Error('Missing/ambiguous native documentation frame: '+frame.name);
  return found[0];
 });
 if(!frames.length||new Set(frames.map(n=>n.name)).size!==frames.length)throw Error('Missing/ambiguous source overview');
 for(const mode of ['light','dark'])if(![...graph.variableCollections.values()].some(c=>c.modes.some(m=>m.name.toLowerCase().startsWith(mode))))throw Error('No real native '+mode+' source mode');
 return frames.map(n=>({caseId:n.name,light:n,dark:n,nativeModes:true}));
}
