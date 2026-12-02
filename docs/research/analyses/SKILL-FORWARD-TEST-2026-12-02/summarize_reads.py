#!/usr/bin/env python3
"""Summarize emitted file text; does not observe uninstrumented OS accesses or tokens."""
import collections,hashlib,json
from pathlib import Path
RUN=Path(__file__).resolve().parent
REPO=RUN.parents[3]
SKILL=Path('/Users/kcnpxcp/.codex/skills/ui-contracts')
def summarize():
 rows=[json.loads(line) for line in (RUN/'reads.jsonl').read_text().splitlines()]
 grouped=collections.defaultdict(list)
 for row in rows:grouped[(row['root'],row['path'])].append(row)
 files=[];errors=[]
 for (root,name),events in grouped.items():
  p=(SKILL if root=='installed-skill' else REPO)/name
  raw=p.read_bytes();text=raw.decode('utf-8');lines=text.splitlines(keepends=True);sha=hashlib.sha256(raw).hexdigest();selected=set()
  for e in events:
   start,end=e['lines'];chunk=''.join(lines[start-1:end])
   if sha!=e['fileSha256'] or hashlib.sha256(chunk.encode()).hexdigest()!=e['contentSha256']:errors.append(name+': current file differs from logged revision')
   selected.update(range(start,end+1))
  unique=sum(len(lines[i-1]) for i in selected if i<=len(lines));total=sum(e['contentCharacters'] for e in events)
  files.append({'root':root,'path':name,'readCalls':len(events),'lineRanges':[e['lines'] for e in events],'purpose':[e['purpose'] for e in events],'fileCharacters':len(text),'emittedContentCharacters':total,'uniqueLineContentCharacters':unique,'overlappingContentCharacters':total-unique,'wholeFileRead':len(selected)>=len(lines)})
 report={'scope':'Emitted file contents via instrumented reader, not full model context, attention, provider tokens or all OS reads','readCalls':len(rows),'uniqueFiles':len(files),'emittedContentCharacters':sum(e['contentCharacters'] for e in rows),'emittedJsonCharacters':sum(e['emittedJsonCharacters'] for e in rows),'uniqueLineContentCharacters':sum(e['uniqueLineContentCharacters'] for e in files),'overlappingContentCharacters':sum(e['overlappingContentCharacters'] for e in files),'files':files,'contentVerificationErrors':errors,'externalToolOutputNotCounted':True}
 (RUN/'read-summary.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n');return report
if __name__=='__main__':
 r=summarize();print(json.dumps({k:v for k,v in r.items() if k!='files'},ensure_ascii=False))
