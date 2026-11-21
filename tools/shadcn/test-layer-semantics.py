from lxml import html
from coverage import LIB,write,sha
rows=[]
def check(slug,text):
 t=html.fromstring(text);ids={e.get('id'):e for e in t.xpath('//*[@id]')}
 for e in t.xpath('//*[@aria-controls or @aria-labelledby or @aria-describedby]'):
  for attr in ['aria-controls','aria-labelledby','aria-describedby']:
   for target in e.get(attr,'').split():assert target in ids,'resolved actual instance relation'
 if slug=='navigation-menu':
  assert t.xpath('//nav[@aria-label]') and t.xpath('//nav/ul/li/button[@aria-expanded="true"]'),'named native site navigation/disclosure'
  assert len(t.xpath('//a[@href]'))==3 and t.xpath('//a[@aria-current="page"]'),'actual destinations and separate current page'
  assert not t.xpath('//*[@role="menu" or @role="menubar" or @role="menuitem"]'),'site navigation not command menu'
 elif slug=='sidebar':
  assert len(t.xpath('//main'))==1 and t.xpath('//nav[@aria-label]//ul/li/a[@href]'),'one main and actual navigation links'
  assert t.xpath('//button[@aria-expanded and @aria-controls]') and t.xpath('//a[@aria-current="page"]'),'caller state and current-page relation'
 else:
  assert t.xpath('//*[@role="region" and @aria-label="Notifications" and @aria-live="polite"]'),'actual low priority viewport live region'
  assert t.xpath('//*[@role="dialog" and @aria-modal="false" and @tabindex="0"]'),'actual nonmodal actionable toast'
  assert t.xpath('//button[@aria-label="Close toast"]') and len(t.xpath('//button'))==2,'meaningful Action/Close'
  assert not t.xpath('//*[@role="status" or @role="alertdialog"]'),'no invented generic status or urgency'
 return t
for slug in ['navigation-menu','sidebar','toast']:
 p=LIB/'components'/slug/'accessibility.html';s=p.read_text();check(slug,s);rows.append({'component':slug,'case':'actual-source-native-semantics','result':'pass','sha256':sha(p)})
 mutations=[s.replace('aria-controls="','aria-controls="missing-'),s.replace('aria-label="Report sections"','').replace('aria-label="Notifications"','')]
 for i,mutated in enumerate(mutations):
  if mutated==s:continue
  try:check(slug,mutated)
  except AssertionError:rows.append({'component':slug,'case':'reject-broken-relation-or-name-'+str(i),'result':'pass'})
  else:raise AssertionError('Mutation must fail '+slug)
write(LIB/'validation/contract-cases/layers-semantics-v1.json',{'result':'PASS','scope':'Concrete HTML projection relations/names and deliberately rejected mutations; actual mobile/high-priority branches separately described and source tested.','cases':rows});print(len(rows),'layer semantics cases passed')
