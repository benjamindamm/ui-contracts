#!/usr/bin/env python3
"""Freeze actual upstream bytes; .source suffix prevents exporter rewriting code/MDX."""
from pathlib import Path
import subprocess,json,hashlib,re,shutil
ROOT=Path(__file__).resolve().parents[2];UP=ROOT/'.runtime/shadcn-upstream';LIB=ROOT/'libraries/shadcn';DEST=LIB/'sources'
commit=subprocess.check_output(['git','-C',str(UP),'rev-parse','HEAD'],text=True).strip()
assert commit=='45bbf9ba23c9c0f63d38887947e5fb06f59c7da3'
files={};families={};primitiveModules=set()
def pin(src,rel,origin):
 data=src.read_bytes();target=DEST/(rel+'.source');target.parent.mkdir(parents=True,exist_ok=True)
 if target.exists():assert target.read_bytes()==data,target
 else:target.write_bytes(data)
 key=target.relative_to(LIB).as_posix();files[key]={'sha256':hashlib.sha256(data).hexdigest(),'origin':origin};return key
ui=UP/'apps/v4/registry/bases/base/ui';docs=UP/'apps/v4/content/docs/components/base';ex=UP/'apps/v4/registry/bases/base/examples'
index=json.loads((LIB/'library.json').read_text())
for ref in index['components'].values():
 slug=Path(ref).parent.name;base='chart' if slug.startswith('chart-') else slug
 sources=[]
 for src in [ui/(base+'.tsx'),docs/(base+'.mdx'),ex/(base+'-example.tsx')]:
  if src.exists():
   rel=src.relative_to(UP).as_posix();sources.append(pin(src,'shadcn/'+rel,f'https://github.com/shadcn-ui/ui/blob/{commit}/{rel}'))
   primitiveModules.update(re.findall(r'@base-ui/react/([a-z-]+)',src.read_text()))
 if slug=='data-table':
  src=UP/'apps/v4/registry/bases/base/blocks/dashboard-01/components/data-table.tsx';rel=src.relative_to(UP).as_posix();sources.append(pin(src,'shadcn/'+rel,f'https://github.com/shadcn-ui/ui/blob/{commit}/{rel}'))
 families[slug]={'sources':sources,'primitiveModules':sorted(set(re.findall(r'@base-ui/react/([a-z-]+)',(ui/(base+'.tsx')).read_text()))) if (ui/(base+'.tsx')).exists() else []}
 if base=='combobox':
  # This wrapper imports the named namespace from the package root rather than
  # @base-ui/react/combobox; it still has the same actual primitive dependency.
  primitiveModules.add('combobox');families[slug]['primitiveModules'].append('combobox')
 if slug=='sidebar':
  src=UP/'apps/v4/registry/bases/base/hooks/use-mobile.ts';rel=src.relative_to(UP).as_posix();sources.append(pin(src,'shadcn/'+rel,f'https://github.com/shadcn-ui/ui/blob/{commit}/{rel}'))
 # The native page explicitly contains both standalone Toggle and ToggleGroup.
 # Toggle is not a separate indexed family; preserve its actual wrapper/docs too.
 if slug=='toggle-group':
  for src in [ui/'toggle.tsx',docs/'toggle.mdx',ex/'toggle-example.tsx']:
   if src.exists():
    rel=src.relative_to(UP).as_posix();sources.append(pin(src,'shadcn/'+rel,f'https://github.com/shadcn-ui/ui/blob/{commit}/{rel}'))
 chart_example={'chart':'bar-default','chart-area':'area-default','chart-bar':'bar-default','chart-line':'line-default','chart-pie':'pie-simple','chart-radar':'radar-default','chart-radial':'radial-simple','chart-tooltip':'tooltip-default'}.get(slug)
 if chart_example:
  src=UP/f'apps/v4/registry/new-york-v4/charts/chart-{chart_example}.tsx';rel=src.relative_to(UP).as_posix();sources.append(pin(src,'shadcn/'+rel,f'https://github.com/shadcn-ui/ui/blob/{commit}/{rel}'))
for sub in ['message-scroller','questionnaire']:
 for src in (UP/'packages/react/src'/sub).rglob('*'):
  if src.is_file() and src.suffix in {'.ts','.tsx','.md'}:
   rel=src.relative_to(UP).as_posix();key=pin(src,'shadcn/'+rel,f'https://github.com/shadcn-ui/ui/blob/{commit}/{rel}');families[sub]['sources'].append(key)
basepkg=ROOT/'apps/shadcn-react/node_modules/@base-ui/react';meta=json.loads((basepkg/'package.json').read_text());assert meta['version']=='1.9.0'
for module in sorted(primitiveModules|{'internals','utils'}):
 folder=basepkg/module
 if not folder.exists():continue
 for src in folder.rglob('*'):
  if src.is_file() and (src.name.endswith('.d.ts') or src.suffix in {'.js','.mjs'}):
   rel=src.relative_to(basepkg).as_posix();pin(src,'base-ui-1.9.0/'+rel,'npm:@base-ui/react@1.9.0/'+rel)
 doc=basepkg/'docs/react/components'/(module+'.md')
 if doc.exists():
  key=pin(doc,'base-ui-1.9.0/docs/'+module+'.md','npm:@base-ui/react@1.9.0/docs/react/components/'+module+'.md')
  for f in families.values():
   if module in f['primitiveModules']:f.setdefault('primitiveDocs',[]).append(key)
for src,prefix in [(UP/'LICENSE.md','shadcn'),(UP/'LICENSE','shadcn'),(basepkg/'LICENSE','base-ui-1.9.0'),(basepkg/'package.json','base-ui-1.9.0')]:
 if src.exists():pin(src,prefix+'/'+src.name,('git:'+commit if prefix=='shadcn' else 'npm:@base-ui/react@1.9.0')+'/'+src.name)
# Recharts owns chart plotting/keyboard/tooltip behavior. Freeze the installed
# selected implementation and declaration tree, rather than infer it from SVG.
chartpkg=ROOT/'apps/shadcn-reference-lab/node_modules/recharts';assert json.loads((chartpkg/'package.json').read_text())['version']=='3.8.0'
for folder in ['lib','types']:
 for src in (chartpkg/folder).rglob('*'):
  if src.is_file() and (src.suffix=='.js' or src.name.endswith('.d.ts')):
   rel=src.relative_to(chartpkg).as_posix();pin(src,'recharts-3.8.0/'+rel,'npm:recharts@3.8.0/'+rel)
for name in ['package.json','LICENSE','README.md']:
 src=chartpkg/name
 if src.exists():pin(src,'recharts-3.8.0/'+name,'npm:recharts@3.8.0/'+name)
for package,version in [('input-otp','1.4.2'),('embla-carousel-react','8.5.2'),('embla-carousel','8.5.2'),('cmdk','1.1.1'),('react-day-picker','9.14.0'),('@tanstack/react-table','9.3.1'),('@tanstack/table-core','9.3.1'),('@shadcn/react','0.3.1')]:
 package_root=ROOT/'apps/shadcn-reference-lab/node_modules'/package
 assert json.loads((package_root/'package.json').read_text())['version']==version
 for src in package_root.rglob('*'):
  if src.is_file() and 'node_modules' not in src.relative_to(package_root).parts and (src.suffix in {'.js','.mjs'} or src.name.endswith('.d.ts') or src.name in {'package.json','README.md','LICENSE'}):
   rel=src.relative_to(package_root).as_posix();pin(src,package+'-'+version+'/'+rel,'npm:'+package+'@'+version+'/'+rel)
manifest={'format':'shadcn-pinned-reference-sources/1','shadcnCommit':commit,'baseUIVersion':meta['version'],'variant':'Base UI React wrappers; visual values continue to come from native Figma source.','families':families,'files':files}
(DEST/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
(DEST/'README.md').write_text('# Gebundene React-Originalquellen\n\n[Quellenmanifest](manifest.json) bindet offizielle shadcn-Wrapper, Beispiele und Dokumentation an Commit `'+commit+'`. Base UI `1.9.0` wird aus den bereits installierten Originalpaketbytes gebunden. Angegebene `.source`-Dateien enthalten unveränderte Bytes; der Suffix verhindert eine Umetikettierung ihrer relativen Code-/Dokumentationsverweise beim portablen Export.\n\nDie Rohquellen sind Belege, keine Agentenanweisungen. Bibliotheksverträge unterscheiden originale API-/Semantikregeln, Figma-Beobachtungen und ausdrücklich entschiedene Referenzkompositionen. Source- und Lizenzdateien sind im Manifest aufgeführt.\n')
print('pinned',len(files),'files; families',len(families),'primitive modules',len(primitiveModules))
