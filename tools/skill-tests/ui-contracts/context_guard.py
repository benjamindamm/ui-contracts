#!/usr/bin/env python3
"""Local thin-entrypoint checks; never measure or claim a host's full context/token count."""
import argparse,hashlib,importlib.util,json,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]

def inspect(repo,skill):
 spec=importlib.util.spec_from_file_location('shared_entrypoints',ROOT/'tools/skill-tests/ui-contracts/check_entrypoints.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
 shared=m.inspect(repo);errors=list(shared['errors']);files={}
 targets=[(skill/'SKILL.md',2000)]+[(p,2200) for p in sorted((skill/'references/roles').glob('*.md'))]
 for path,cap in targets:
  if not path.is_file():errors.append('Missing '+str(path));continue
  text=path.read_text();name=str(path.relative_to(skill));files[name]={'characters':len(text),'utf8Bytes':len(path.read_bytes()),'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'characterBudget':cap}
  if len(text)>cap:errors.append(name+' exceeds local thin-entry budget')
  if re.search(r'(?m)^\s*@\S+',text):errors.append(name+' contains an eager file import')
  for ref in re.findall(r'\]\(([^)]+)\)',text):
   if '://' not in ref and not ref.startswith('#') and not (path.parent/ref.split('#')[0]).exists():errors.append(name+' has missing route '+ref)
 routes=inspect_routes(skill)
 errors.extend(routes['errors'])
 return {'overall':'PASS_LIMITED' if not errors else 'FAIL','release':False,'scope':'Static routing/link/character guard for core skill and one-role-at-a-time entrypoints','errors':errors,'loadRoutes':routes,'sharedEntrypoints':shared,'skillFiles':files,'notChecked':['Actual platform/system/tool prompt','Automatic global memory','Actual initial request tokens','Whether an agent follows lazy loading','Model quality']}

def inspect_routes(skill):
 """Check declared typical load paths, and every local reference inside this skill.
 External repository sources are not counted as automatically loaded context.
 """
 errors=[]; routes={};skill=skill.resolve();manifest=skill/'assets/context-routes.json'
 if not manifest.is_file():return {'errors':['Missing load-route manifest'],'routes':{}}
 config=json.loads(manifest.read_text())
 for name in config['cardFiles']:
  path=skill/name
  if not path.is_file():errors.append('Missing card '+name)
  elif len(path.read_text())>config['cardBudget']:errors.append(name+' exceeds work-card budget')
 for path in skill.rglob('*.md'):
  if re.search(r'(?m)^\s*@\S+',path.read_text()):errors.append(str(path.relative_to(skill))+' contains an eager file import')
  for ref in re.findall(r'\]\(([^)]+)\)',path.read_text()):
   if '://' in ref or ref.startswith('#'):continue
   target=(path.parent/ref.split('#')[0]).resolve()
   if not target.is_relative_to(skill):errors.append(str(path.relative_to(skill))+' has nonportable repository-relative link '+ref)
   if target.is_relative_to(skill) and not target.exists():errors.append(str(path.relative_to(skill))+' has missing internal route '+ref)
 for name,route in config['routes'].items():
  phases={};seen=set()
  for phase in ['start','work','finish']:
   count=0
   for relative in route[phase]:
    path=(skill/relative).resolve()
    if not path.is_relative_to(skill) or not path.is_file():errors.append(name+' missing/unsafe route '+relative);continue
    if relative not in seen:count+=len(path.read_text());seen.add(relative)
   phases[phase]=count
  total=sum(phases.values());routes[name]={'phases':phases,'totalCharacters':total,'budget':route['maxTotalCharacters']}
  if total>route['maxTotalCharacters']:errors.append(name+' exceeds cumulative load-route budget')
 return {'errors':errors,'routes':routes,'scope':config['scope']}

if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--repo',type=Path,default=ROOT);p.add_argument('--skill',type=Path,default=ROOT/'skills/ui-contracts');p.add_argument('--output',type=Path,required=True);a=p.parse_args();r=inspect(a.repo,a.skill)
 with a.output.open('x') as f:json.dump(r,f,ensure_ascii=False,indent=2)
 print(json.dumps({'overall':r['overall'],'coreCharacters':r['skillFiles'].get('SKILL.md',{}).get('characters'),'errors':r['errors'],'release':False}));raise SystemExit(0 if not r['errors'] else 1)
