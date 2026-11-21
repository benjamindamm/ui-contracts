from lxml import html
from coverage import LIB,write,sha
rows=[]
def check(slug,s):
 t=html.fromstring(s);ids={e.get('id'):e for e in t.xpath('//*[@id]')}
 for e in t.xpath('//*[@aria-controls or @aria-describedby or @aria-labelledby]'):
  for attr in ['aria-controls','aria-describedby','aria-labelledby']:
   for target in e.get(attr,'').split():assert target in ids,'resolved real relation'
 grids=t.xpath('//*[@role="grid" and @aria-label="November 2026"]');assert len(grids)==1,'actual named month grid'
 grid=grids[0];assert len(grid.xpath('.//*[@role="gridcell"]'))==35,'all actual rendered dates'
 assert grid.xpath('.//button[@disabled and text()="13"]'),'native disabled unavailable day'
 assert grid.xpath('.//*[@aria-selected="true"]/button[text()="12"]'),'actual selected gridcell relation'
 assert len(grid.xpath('.//button[@tabindex="0"]'))==1,'one source roving tabstop'
 assert grid.xpath('.//button[@aria-label]'),'full native date names'
 if slug=='date-picker':assert t.xpath('//button[@aria-expanded="true" and @aria-haspopup="dialog"]') and t.xpath('//*[@role="dialog" and @aria-labelledby]'),'concrete independent Popover instance'
for slug in ['calendar','date-picker']:
 p=LIB/'components'/slug/'accessibility.html';s=p.read_text();check(slug,s);rows.append({'component':slug,'case':'actual-wrapper-SSR-instance','result':'pass','sha256':sha(p)})
 for name,mutated in [('lost-grid-name',s.replace('aria-label="November 2026"','')),('lost-selected',s.replace('aria-selected="true"','aria-selected="false"'))]:
  try:check(slug,mutated)
  except AssertionError:rows.append({'component':slug,'case':'reject-'+name,'result':'pass'})
  else:raise AssertionError(name)
write(LIB/'validation/contract-cases/dates-semantics-v1.json',{'result':'PASS','scope':'Actual complete November2026 SSR grid and explicit Popover recipe relationships, plus deliberately rejected mutations. Focus adapter client effects separately browser checked.','cases':rows});print(len(rows),'date semantic cases passed')
