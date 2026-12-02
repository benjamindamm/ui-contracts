#!/usr/bin/env python3
"""Static startup-file guard; does not claim any host loaded these files."""
import argparse
import hashlib
import json
import re
from pathlib import Path
from urllib.parse import unquote
from html import unescape

ROOT=Path(__file__).resolve().parents[3]

def anchors(path):
    text=path.read_text()
    result=set()
    used={};fence=None
    for line in text.splitlines():
        marker=re.match(r'^\s*(`{3,}|~{3,})',line)
        if marker:
            current=marker.group(1)[0]
            if fence is None:fence=current
            elif fence==current:fence=None
            continue
        if fence is not None:continue
        result.update(re.findall(r'(?:id|name)=["\']([^"\']+)["\']',line))
        heading=re.match(r'^ {0,3}#{1,6}\s+(.+?)\s*#*$',line)
        if not heading:continue
        label=re.sub(r'\[([^]]+)\]\([^)]+\)',r'\1',heading.group(1))
        label=unescape(re.sub(r'<[^>]+>','',label)).lower()
        slug=re.sub(r'[^\w\- ]','',label).strip().replace(' ','-')
        count=used.get(slug,0);used[slug]=count+1
        result.add(slug if count==0 else slug+'-'+str(count))
    return result


def link_error(root, owner, target):
    if '://' in target or target.startswith('mailto:'):return None
    ref,_,fragment=target.strip('<>').partition('#')
    path=(root/unquote(ref)).resolve() if ref else root/owner
    if not path.is_relative_to(root.resolve()) or not path.exists():return 'missing target: '+target
    if fragment:
        if not path.is_file() or unquote(fragment) not in anchors(path):
            return 'missing anchor: '+target
    return None


def inspect(root):
    limits={'AGENTS.md':1800,'CLAUDE.md':500,'GEMINI.md':500}
    files={};errors=[]
    for name,cap in limits.items():
        path=root/name
        if not path.is_file():errors.append('Missing '+name);continue
        text=path.read_text()
        files[name]={'characters':len(text),'utf8Bytes':path.stat().st_size,'sha256':hashlib.sha256(path.read_bytes()).hexdigest()}
        if len(text)>cap:errors.append(name+' exceeds local startup-file budget')
        if re.search(r'(?m)^\s*@\S+',text):errors.append(name+' contains an eager file import')
        for target in re.findall(r'\]\(([^)]+)\)',text):
            error=link_error(root,name,target)
            if error:errors.append(name+' '+error)
        if name!='AGENTS.md' and '[AGENTS.md](AGENTS.md)' not in text:errors.append(name+' lacks common entry reference')
    return {'scope':'Static repository entrypoint guard; no host startup/runtime test',
            'passed':not errors,'errors':errors,'files':files,'limitsInCharacters':limits,
            'combinedCharacters':sum(f['characters'] for f in files.values()),
            'actualHostRecognitionVerified':False,'globalMemoryInspected':False}

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--repo',type=Path,default=ROOT)
    parser.add_argument('--output',type=Path,required=True);args=parser.parse_args()
    report=inspect(args.repo.resolve());args.output.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report));raise SystemExit(0 if report['passed'] else 1)
