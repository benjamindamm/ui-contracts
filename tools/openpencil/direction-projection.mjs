// Presentation-only projection. Original contracts and source graphs stay intact.
export const DIRECTION_POLICY='ltr-only/1';
const rtlTag=/(?:^|[,/\s])(?:dir|direction)\s*=\s*rtl\b|\bRTL\b/i;
export const directionLabel=text=>/^(?:LTR|RTL)$/i.test((text??'').trim());
export function withoutDirectionName(name){
 return name.replace(/(?:^|,\s*)(?:Dir|Direction)\s*=\s*LTR\b,?\s*/gi,'').replace(/\bLTR\b/gi,'').replace(/^[,\s/]+|[,\s/]+$/g,'')||'State';
}
export function presentationStoryIds(stories){
 return stories.stories.filter(s=>!/(?:^|[-_/])rtl(?:$|[-_/])/i.test(s.id)&&String(s.inputs?.dir??s.inputs?.direction??s.presentation?.direction??'').toLowerCase()!=='rtl').map(s=>s.id);
}
export function projectLTR(graph,root){
 const removed=new Set(),reasons=[];
 const markFollowingExample=header=>{
  const owner=graph.getNode(header.parentId);
  const siblings=(owner?.childIds??[]).map(id=>graph.getNode(id)).sort((a,b)=>a.y-b.y);
  const start=siblings.findIndex(s=>s.id===header.id);
  const headingBlock=s=>s.childIds.some(id=>{const c=graph.getNode(id);return c.type==='TEXT'&&/heading|title/i.test(c.name);});
  for(let i=start+1;start>=0&&i<siblings.length;i++){
   if(headingBlock(siblings[i]))break;
   removed.add(siblings[i].id);reasons.push({id:siblings[i].id,name:siblings[i].name,reason:'example-following-rtl-heading'});
  }
 };
 const scan=n=>{
  const label=n.type==='TEXT'&&directionLabel(n.text);
  if(!label&&(rtlTag.test(n.name)||rtlTag.test(graph.getNode(n.componentId)?.name??'')||n.type!=='TEXT'&&n.layoutDirection==='RTL')){
   removed.add(n.id);reasons.push({id:n.id,name:n.name,reason:'explicit-rtl-variant-or-section'});
   if(n.id!==root.id&&n.childIds.some(id=>{const c=graph.getNode(id);return c.type==='TEXT'&&c.text?.trim()==='RTL'&&/heading|title/i.test(c.name);})&&n.childIds.every(id=>['TEXT','LINE'].includes(graph.getNode(id).type)))markFollowingExample(n);
   return;
  }
  if(n.type==='TEXT'&&directionLabel(n.text)){
   const parent=graph.getNode(n.parentId),rtl=n.text.trim().toUpperCase()==='RTL';
   const section=rtl&&(/heading|title/i.test(n.name)||(n.fontSize>=16&&n.width>100));
   const id=section&&parent&&parent.id!==root.id?parent.id:parent&&/^labels?$/i.test(parent.name)?parent.id:n.id;
   removed.add(id);reasons.push({id,name:parent?.id===id?parent.name:n.name,reason:section?'dedicated-rtl-example':'direction-column-label'});
   if(section&&parent&&parent.id!==root.id){
    // Figma documentation often stores the section heading/description and its
    // actual example as adjacent sibling frames rather than one section subtree.
    markFollowingExample(parent);
   }
  }
  for(const id of n.childIds)scan(graph.getNode(id));
 };scan(root);
 const build=(n,isRoot=false)=>{
  if(removed.has(n.id))return null;
  const children=n.childIds.map(id=>build(graph.getNode(id))).filter(Boolean);
  if(!isRoot&&n.childIds.length&&!children.length&&['FRAME','GROUP'].includes(n.type)){removed.add(n.id);return null;}
  const overrides={name:withoutDirectionName(n.name)};
  const box=c=>({...c.node,...c.overrides});
  const changed=children.length!==n.childIds.length||children.some(c=>c.layoutChanged);
  const layout=n.layoutMode==='NONE'?(n.source?.fig?.layout?.stackMode??'NONE'):n.layoutMode;
  if(changed&&children.length){
   const flow=children.filter(c=>c.node.layoutPositioning!=='ABSOLUTE');
   if(layout==='VERTICAL'&&flow.length){
    let y=n.paddingTop??0;
    for(const c of [...flow].sort((a,b)=>a.node.y-b.node.y)){c.overrides.y=y;y+=box(c).height+(n.itemSpacing??0);}
    overrides.height=Math.max(1,y-(n.itemSpacing??0)+(n.paddingBottom??0));
    if(n.counterAxisSizing==='HUG')overrides.width=Math.max(1,...children.map(c=>box(c).x+box(c).width))+(n.paddingRight??0);
   }else if(layout==='HORIZONTAL'&&flow.length){
    let x=n.paddingLeft??0;
    for(const c of [...flow].sort((a,b)=>a.node.x-b.node.x)){c.overrides.x=x;x+=box(c).width+(n.itemSpacing??0);}
    overrides.width=Math.max(1,x-(n.itemSpacing??0)+(n.paddingRight??0));
    if(n.counterAxisSizing==='HUG')overrides.height=Math.max(1,...children.map(c=>box(c).y+box(c).height))+(n.paddingBottom??0);
   }else{
    overrides.width=Math.max(1,...children.map(c=>box(c).x+box(c).width))+(n.paddingRight??0);
    overrides.height=Math.max(1,...children.map(c=>box(c).y+box(c).height))+(n.paddingBottom??0);
   }
  }
  return {node:n,children,overrides,layoutChanged:changed};
 };
 const tree=build(root,true);if(!tree)throw Error('Direction projection removed the complete source case');
 return {tree,removed:[...removed],reasons};
}
export function assertNoDirectionSplit(graph,root){
 const walk=n=>{
  if(rtlTag.test(n.name)||/(?:Dir|Direction)\s*=\s*LTR\b/i.test(n.name)||n.type==='TEXT'&&directionLabel(n.text))throw Error('Separate LTR/RTL presentation remains: '+n.name);
  for(const id of n.childIds)walk(graph.getNode(id));
 };walk(root);
}
