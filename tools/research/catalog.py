#!/usr/bin/env python3
"""Small read-only archive catalogue and historical navigation resolver."""
import argparse
import json
import hashlib
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[2]


def read(repo):
    data=json.loads((repo/'archives/catalog.json').read_text())
    if data.get('format')!='ui-contracts-archive-catalog/1':raise ValueError('Unsupported catalogue')
    ids=[e['id'] for e in data['entries']]
    if len(ids)!=len(set(ids)):raise ValueError('Duplicate catalogue id')
    return data


def inside(repo,path):
    resolved=path.resolve()
    if not resolved.is_relative_to(repo.resolve()):raise ValueError('Path escapes repository')
    return resolved


def retention(repo,data):
    ref=data.get('retentionManifest')
    if not ref:return {'retired':[],'keptSummaries':[]}
    p=inside(repo,repo/ref)
    value=json.loads(p.read_text())
    if value.get('format')!='ui-contracts-retention/1':raise ValueError('Unsupported retention manifest')
    for row in value['retired']:
        inside(repo,repo/row['path'])
        if row.get('replacement'):inside(repo,repo/row['replacement'])
    return value


def verify(repo):
    data=read(repo);errors=[]
    for entry in data['entries']:
        for value in [entry['entry'],*entry['paths']]:
            p=Path(value)
            if p.is_absolute() or '..' in p.parts:errors.append(entry['id']+': invalid path');continue
            matches=list(repo.glob(value))
            if not matches:errors.append(entry['id']+': missing '+value)
            for match in matches:
                inside(repo,match)
                if match.is_symlink():errors.append(entry['id']+': symlink '+value)
    for context in data.get('historicalContexts',[]):
        for key in ['prefix','originalPrefix']:
            p=Path(context[key])
            if p.is_absolute() or '..' in p.parts:errors.append('Invalid context '+key)
    policy=retention(repo,data);cache={}
    for row in [*policy['retired'],*policy.get('keptSummaries',[])]:
        target=row.get('replacement') if 'decision' in row else row['path']
        if not target:continue
        p=inside(repo,repo/target)
        if not p.is_file():errors.append('Missing retained content: '+target);continue
        if target not in cache:cache[target]=hashlib.sha256(p.read_bytes()).hexdigest()
        if cache[target]!=row['sha256']:errors.append('Retained content differs: '+target)
    return {'overall':'FAIL' if errors else 'PASS_LIMITED','entries':len(data['entries']),'retiredRecords':len(policy['retired']),'errors':errors,
            'scope':'Catalogue routing and declared retained-content hashes; no ZIPs opened','release':False}


def resolve(repo,source,link):
    data=read(repo)
    if '://' in link or Path(link.split('#')[0]).is_absolute():raise ValueError('Use a relative repository link')
    source_path=inside(repo,repo/source)
    if not source_path.is_file():raise ValueError('Source document missing')
    relative=unquote(link.split('#')[0]);fragment=link.partition('#')[2]
    candidate=inside(repo,source_path.parent/relative) if relative else source_path
    method='direct'
    if not candidate.exists():
        for context in sorted(data.get('historicalContexts',[]),key=lambda c:len(c['prefix']),reverse=True):
            prefix=repo/context['prefix']
            if source_path.is_relative_to(prefix):
                logical=repo/context['originalPrefix']/source_path.relative_to(prefix)
                candidate=inside(repo,logical.parent/relative);method='historical-context';break
    legacy_allowed=any(source_path.relative_to(repo.resolve()).as_posix().startswith(prefix) for prefix in data.get('legacySourceContexts',[]))
    if not candidate.exists() and legacy_allowed:
        rel=candidate.relative_to(repo.resolve()).as_posix()
        for old,new in data.get('legacySourcePrefixes',{}).items():
            if rel.startswith(old):candidate=inside(repo,repo/new/rel[len(old):]);method='frozen-source-locator';break
    if not candidate.exists():
        key=candidate.relative_to(repo.resolve()).as_posix()
        policy=retention(repo,data)
        row=next((r for r in policy['retired'] if r['path']==key),None)
        if row:
            if not row.get('replacement'):
                summaries=row.get('summary') or ', '.join(r['path'] for r in policy.get('keptSummaries',[]))
                raise ValueError('Retired intermediate payload; summary only: '+summaries)
            target=inside(repo,repo/row['replacement'])
            if not target.is_file() or hashlib.sha256(target.read_bytes()).hexdigest()!=row['sha256']:
                raise ValueError('Retained replacement missing or changed')
            candidate=target;method='retained-identical-copy'
    if not candidate.exists():raise ValueError('Unresolved historical locator; use original checkout/evidence')
    return {'overall':'LOCATED','path':str(candidate.relative_to(repo.resolve())),'fragment':fragment,
            'method':method,'scope':'navigation-only','sourceHashCheckRequired':True,'release':False}


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--repo',type=Path,default=ROOT)
    sub=p.add_subparsers(dest='action',required=True);sub.add_parser('list');sub.add_parser('verify')
    show=sub.add_parser('show');show.add_argument('id')
    locate=sub.add_parser('resolve');locate.add_argument('--source',required=True);locate.add_argument('--link',required=True)
    args=p.parse_args();repo=args.repo.resolve()
    try:
        if args.action=='verify':result=verify(repo)
        elif args.action=='resolve':result=resolve(repo,args.source,args.link)
        else:
            entries=read(repo)['entries']
            if args.action=='show':
                matches=[e for e in entries if e['id']==args.id]
                if not matches:raise ValueError('Unknown catalogue id')
                result=matches[0]
            else:result=[{k:e[k] for k in ['id','kind','entry','storage']} for e in entries]
        print(json.dumps(result,ensure_ascii=False,indent=2));return 1 if isinstance(result,dict) and result.get('overall')=='FAIL' else 0
    except (OSError,ValueError,KeyError) as e:
        print(json.dumps({'overall':'BLOCKED','detail':str(e),'release':False}));return 2


if __name__=='__main__':raise SystemExit(main())
