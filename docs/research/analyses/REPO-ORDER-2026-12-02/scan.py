from pathlib import Path
import subprocess,collections,json,hashlib,re
import argparse
parser=argparse.ArgumentParser(description='Read-only structural inventory; local findings are candidates, not deletion instructions.')
parser.add_argument('--out',type=Path,required=True)
args=parser.parse_args();root=Path.cwd();out=args.out.resolve()
if not out.is_relative_to((root/'.runtime').resolve()):parser.error('Use a new directory under .runtime')
out.mkdir(parents=True,exist_ok=False)
tracked=set(n for n in subprocess.check_output(['git','ls-files','-z'],text=True).split('\0') if n);others=set(n for n in subprocess.check_output(['git','ls-files','--others','--exclude-standard','-z'],text=True).split('\0') if n);names=sorted(tracked|others)
rows=[];groups=collections.defaultdict(list);dirs=collections.defaultdict(lambda:{'files':0,'bytes':0});broken=[];links=[]
for name in names:
 p=root/name
 if not p.is_file() or p.is_symlink():continue
 data=p.read_bytes();sha=hashlib.sha256(data).hexdigest();row={'path':name,'bytes':len(data),'sha256':sha,'tracked':name in tracked};rows.append(row)
 if len(data)>=1024:groups[sha].append(row)
 for depth in (1,2,3):
  parts=name.split('/')
  if len(parts)>depth:
   t=dirs['/'.join(parts[:depth])];t['files']+=1;t['bytes']+=len(data)
 if name.endswith('.md'):
  text=data.decode('utf8',errors='replace')
  for ref in re.findall(r'\]\(([^)\n]+)\)',text)+re.findall(r'(?:href|src)="([^"]+)"',text):
   if '://' in ref or ref.startswith(('#','mailto:','data:')):continue
   target=ref.strip('<>').split('#')[0]
   if not target or any(c in target for c in ['*','`','{']):continue
   dest=(p.parent/target).resolve()
   item={'from':name,'ref':ref,'target':str(dest.relative_to(root)) if dest.is_relative_to(root) else str(dest)}
   links.append(item)
   if not dest.exists():broken.append(item)
dup=[{'sha256':sha,'bytesEach':v[0]['bytes'],'copies':len(v),'redundantBytes':v[0]['bytes']*(len(v)-1),'paths':[r['path'] for r in v]} for sha,v in groups.items() if len(v)>1]
summary={'head':subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip(),'tracked':len(tracked),'untracked':len(others),'existingFiles':len(rows),'fileBytes':sum(r['bytes'] for r in rows),'trackedBytes':sum(r['bytes'] for r in rows if r['tracked']),'markdownLinksChecked':len(links),'missingTargets':len(broken),'directories':dict(sorted(dirs.items())),'largestFiles':sorted(rows,key=lambda r:r['bytes'],reverse=True)[:35],'duplicateGroupsOver1KiB':len(dup),'redundantBytesOver1KiB':sum(g['redundantBytes'] for g in dup)}
for name,data in [('inventory.json',rows),('summary.json',summary),('duplicates.json',sorted(dup,key=lambda g:g['redundantBytes'],reverse=True)),('missing-links.json',broken)]: (out/name).write_text(json.dumps(data,indent=2,ensure_ascii=False)+'\n')
print(json.dumps({k:v for k,v in summary.items() if k not in ['directories','largestFiles']},indent=2))
print('LARGEST DIRECTORIES:',json.dumps(sorted(dirs.items(),key=lambda r:r[1]['bytes'],reverse=True)[:24],indent=2))
print('LARGEST FILES:',json.dumps([{'path':r['path'],'bytes':r['bytes']} for r in summary['largestFiles'][:18]],indent=2))
print('TOP DUPLICATES:',json.dumps(sorted(dup,key=lambda g:g['redundantBytes'],reverse=True)[:8],indent=2))
print('MISSING LINK SAMPLE:',json.dumps(broken[:22],indent=2))
