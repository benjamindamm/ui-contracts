#!/usr/bin/env python3
"""Audit exhaustive native-source mapping, preview hashes and source-reference mappings."""
import hashlib,json,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2];LIB=ROOT/'libraries/shadcn'
def read(p):return json.loads(p.read_text())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
inv=read(LIB/'figma/source-inventory.json');index=read(LIB/'library.json');errors=[];rows=[]
assert sha(ROOT/inv['source'])==inv['sha256']
originals={'button','checkbox','input','switch'}
for p in inv['pages']:
 if p['kind'] not in ('component','chart','block','icon') or not p['top']:continue
 s={'contex-menu':'context-menu','input-opt':'input-otp','seperator':'separator','toggle-and-toggle-group':'toggle-group'}.get(p['slug'],p['slug'])
 if p['kind']=='chart':s='chart-'+s
 family=p['kind'] in ('component','chart')
 folder=LIB/('components' if family else 'patterns' if p['kind']=='block' else 'assets/icons')/s
 if not (folder/'README.md').exists():errors.append(f'Missing mapping {p["id"]}')
 sourceIds={v['id'] for part in p['componentSets'] for v in part['variants']}|{part['id'] for part in p['components']}
 if family:
  comp=read(folder/'component.json');assert comp['status'] in {'draft','complete'}
  if 'components/'+s+'/component.json' not in index['components'].values():errors.append('Unindexed '+s)
  if s in originals:
   obs=read(LIB/'figma/existing-family-supplements'/f'{s}.json');mode=comp['status']+' reference + all-parts native supplement'
   represented={v['id'] for part in obs['page']['componentSets'] for v in part['variants']}|{part['id'] for part in obs['page']['components']}
  else:
   obs=read(folder/'figma/figma-observations.json');mode=comp['status']+' source-bound reference + native editable extract'
   specimens=folder/'figma/source-specimens.json'
   represented={st['view']['figmaNode'] for st in read(specimens if specimens.exists() else folder/'stories.json')['stories']}
   if obs['page']['id']!=p['id'] or obs['sha256']!=inv['sha256']:errors.append('Source drift '+s)
  if sourceIds-represented:errors.append(f'Unmapped variants {s}: {sorted(sourceIds-represented)}')
  receipt=read(folder/'validation/preview-check.json')
  for name in (s+'.fig','preview.png'):
   if receipt['outputs'].get(name)!=sha(folder/name):errors.append('Preview drift '+s+'/'+name)
  record=read(folder/'validation/completeness.json')
  if record['componentSha256']!=sha(folder/'component.json'):errors.append('Stale component '+s)
  if record['profileSha256']!=sha(ROOT/'tools/completeness/profiles.json'):errors.append('Stale profile '+s)
  if not originals.__contains__(s) and not receipt.get('previewRevision'):errors.append('Readback preview refresh missing '+s)
 elif p['kind']=='icon':
  obs=read(folder/'source-map.json');represented={x['id'] for x in obs['components']};mode='asset master inventory'
  if sourceIds-represented:errors.append('Icon master gap '+s)
 else:
  obs=read(folder/'figma-observations.json');represented={v['id'] for part in obs['page']['componentSets'] for v in part['variants']}|{part['id'] for part in obs['page']['components']};mode='pattern catalogue with original examples'
  if sourceIds-represented:errors.append('Block part gap '+s)
 rows.append({'sourcePage':p['id'],'sourceName':p['name'],'kind':p['kind'],'target':str(folder.relative_to(LIB)),'mapping':mode,'sets':len(p['componentSets']),'standaloneMasters':len(p['components']),'sourceVariantsAndMasters':len(sourceIds),'missingSourceIds':sorted(sourceIds-represented)})
result={'format':'shadcn-source-coverage-audit/1','overall':'PASS_LIMITED' if not errors else 'FAIL','release':False,'source':{'path':inv['source'],'sha256':inv['sha256']},'inventorySha256':sha(LIB/'figma/source-inventory.json'),'registeredFamilies':len(index['components']),'componentPages':sum(p['kind']=='component' for p in inv['pages']),'chartDetailPages':sum(p['kind']=='chart' and bool(p['top']) for p in inv['pages']),'blockCatalogues':sum(p['kind']=='block' and bool(p['top']) for p in inv['pages']),'iconLibraries':sum(p['kind']=='icon' for p in inv['pages']),'iconMasters':sum(len(p['components']) for p in inv['pages'] if p['kind']=='icon'),'mappings':rows,'errors':errors}
print(json.dumps(result,ensure_ascii=False,indent=2));sys.exit(bool(errors))
