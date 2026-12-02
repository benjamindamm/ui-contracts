#!/usr/bin/env python3
"""Study-only instrumented text reader. Logs emitted text, not actual model attention."""
import argparse,datetime,hashlib,json
from pathlib import Path
RUN=Path(__file__).resolve().parent
REPO=RUN.parents[3]
SKILL=Path('/Users/kcnpxcp/.codex/skills/ui-contracts')

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('path',type=Path);p.add_argument('--purpose',required=True);p.add_argument('--lines',help='1-based inclusive START:END');a=p.parse_args()
 path=a.path.resolve()
 if not any(path.is_relative_to(root) for root in [REPO,SKILL]):p.error('Read outside declared study roots')
 raw=path.read_bytes();text=raw.decode('utf-8');lines=text.splitlines(keepends=True)
 if a.lines:
  start,end=map(int,a.lines.split(':'))
  if start<1 or end<start:p.error('Invalid line range')
  text=''.join(lines[start-1:end])
 else:start,end=1,len(lines)
 if len(text)>7000:p.error('Selected text exceeds 7000 characters; request narrower line ranges')
 root=SKILL if path.is_relative_to(SKILL) else REPO
 record={'timeUtc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'root':'installed-skill' if root==SKILL else 'repository','path':str(path.relative_to(root)),'lines':[start,min(end,len(lines))],'purpose':a.purpose,'fileSha256':hashlib.sha256(raw).hexdigest(),'contentSha256':hashlib.sha256(text.encode()).hexdigest(),'contentCharacters':len(text)}
 output=json.dumps({'read':record,'content':text},ensure_ascii=False);record['emittedJsonCharacters']=len(output)
 with (RUN/'reads.jsonl').open('a') as log:log.write(json.dumps(record,ensure_ascii=False)+'\n')
 print(output)
if __name__=='__main__':main()
