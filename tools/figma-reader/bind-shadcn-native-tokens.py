#!/usr/bin/env python3
"""Bind observed per-node dimensions to DTCG without changing existing token values."""
from pathlib import Path
import json,hashlib,shutil
ROOT=Path(__file__).resolve().parents[2];LIB=ROOT/'libraries/shadcn';p=LIB/'tokens.json';data=json.loads(p.read_text());
if data.get('$extensions',{}).get('org.ui-contracts.convention') == 'semantic-tokens/1':
 raise SystemExit('Native per-node values belong in figma/token-observations.json; semantic leading tokens are protected.')
old={k:v for k,v in data.items() if k!='native'};hist=LIB/'validation/history';hist.mkdir(exist_ok=True)
if not (hist/'tokens-v1.json').exists():shutil.copyfile(p,hist/'tokens-v1.json')
index=json.loads((LIB/'library.json').read_text());native={};bindings={}
for ref in index['components'].values():
 folder=LIB/Path(ref).parent;s=folder.name
 obsfile=folder/'figma/figma-observations.json'
 obs=json.loads(obsfile.read_text())
 # Four original observations use individual schemas; exhaustive supplements are normalized identically.
 if s in {'button','checkbox','input','switch'}:obs=json.loads((LIB/'figma/existing-family-supplements'/(s+'.json')).read_text())
 lookup={}
 def walk(n):
  lookup[n['id']]=n
  for c in n.get('children',[]):walk(c)
 for n in obs.get('frames',[])+obs.get('parts',obs.get('details',[])):walk(n)
 stories=json.loads((folder/'stories.json').read_text())['stories'];ids=[st.get('view',{}).get('figmaNode') for st in stories]
 ids=[n for n in ids if n in lookup]
 if s in {'button','checkbox','input','switch'}:ids=[v['id'] for part in obs['page']['componentSets'] for v in part['variants']]
 groups={}
 for id in dict.fromkeys(ids):
  n=lookup.get(id)
  if not n:continue
  g={}
  for key in ['width','height']:
   if isinstance(n.get(key),(int,float)):g[key]={'$type':'dimension','$value':{'value':n[key],'unit':'px'},'$description':f"Figma {id}: {key} in px; static sample."}
  radius=n.get('cornerRadius')
  if radius is not None:
   vals=radius if isinstance(radius,list) else [radius]*4
   for key,v in zip(['radiusTopLeft','radiusTopRight','radiusBottomRight','radiusBottomLeft'],vals):g[key]={'$type':'dimension','$value':{'value':v,'unit':'px'},'$description':f'Native Figma node {id} corner radius.'}
  if g:groups['n'+id.replace(':','x')]=g
 if not groups:
  # Documentation-only overview has no master; source frame size is explicitly an overview metric.
  n=obs['frames'][0];groups['n'+n['id'].replace(':','x')]={'width':{'$type':'dimension','$value':{'value':n['width'],'unit':'px'},'$description':f"Documentation overview frame {n['id']}; no local component master in this source page."}}
 native[s]=groups;first=next(iter(groups));metric=next(iter(groups[first]));bindings[s]='/native/'+s+'/'+first+'/'+metric
assert old=={k:v for k,v in data.items() if k!='native'}
data['native']={'$description':'Static per-node native Figma measurements bound to the selected source export. Existing semantic tokens remain unchanged.',**native}
p.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
sha=lambda path:hashlib.sha256(path.read_bytes()).hexdigest();mapping={'format':'shadcn-native-token-binding/1','sourceSha256':'ccbe95f20f501389a322d0f6de2c90ca79126a33355f1b31e2b1dcc7c8e2b3d5','tokensSha256':sha(p),'previousTokensSha256':sha(hist/'tokens-v1.json'),'previousTokenGroupsUnchanged':all(data[k]==v for k,v in old.items()),'coveragePointers':bindings}
(LIB/'validation/native-token-bindings.json').write_text(json.dumps(mapping,ensure_ascii=False,indent=2)+'\n')
print('bound',len(bindings),'families',sum(len(g) for g in native.values()),'source nodes')
