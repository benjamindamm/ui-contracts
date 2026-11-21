"""Fresh evidence bindings after reviewed source changes; history is never overwritten."""
from pathlib import Path
import json,hashlib,shutil,sys
ROOT=Path(__file__).resolve().parents[2];LIB=ROOT/'libraries/shadcn'
def read(p):return json.loads(p.read_text())
def write(p,data):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def authoring_allowed(slug):
 """Completed reviews require an explicit new draft revision before reauthoring."""
 if read(LIB/'components'/slug/'component.json').get('convention') == 'semantic-component/1':
  print('preserved semantic migration; use semantic author',slug);return False
 if read(LIB/'components'/slug/'component.json')['status']=='complete' and '--revise' not in sys.argv:
  print('preserved complete',slug);return False
 return True
def archive_record(folder):
 p=folder/'validation/completeness.json';h=p.parent/'history';h.mkdir(exist_ok=True);n=1
 while (h/f'completeness-v{n}.json').exists():n+=1
 shutil.copyfile(p,h/f'completeness-v{n}.json')
def evidence(folder,file,kind,value):return {'status':'mapped','evidence':[{'sha256':sha(folder/file),'selector':{'kind':kind,'value':value}}]}
def refresh_tokens():
 bindings=read(LIB/'validation/native-token-bindings.json')
 assert sha(LIB/'tokens.json')==bindings['tokensSha256']
 for ref in read(LIB/'library.json')['components'].values():
  folder=LIB/Path(ref).parent;r=read(folder/'validation/completeness.json');archive_record(folder)
  r['requirements']['VIS-001']={'status':'mapped','evidence':[{'sha256':sha(LIB/'tokens.json'),'selector':{'kind':'json-pointer','value':bindings['coveragePointers'][folder.name]}}]}
  write(folder/'validation/completeness.json',r)
if __name__=='__main__':refresh_tokens()
