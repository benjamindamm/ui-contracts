#!/usr/bin/env python3
"""Bounded native semantics and adverse-input checks for the passive content batch."""
from lxml import html
from coverage import ROOT,LIB,read,write,sha
FAMILIES=['alert','aspect-ratio','badge','bubble','card','empty','field','item','kbd','label','marker','message','separator','skeleton','spinner','table']
def visible_text(element):
 e=html.fromstring(html.tostring(element))
 for child in e.xpath('.//*[@aria-hidden="true"]|.//script|.//style'):child.getparent().remove(child)
 return ' '.join(e.itertext()).strip()
def check(slug,text):
 tree=html.fromstring(text)
 ids={e.get('id') for e in tree.xpath('//*[@id]')}
 for label in tree.xpath('//label[@for]'):assert label.get('for') in ids and visible_text(label),'orphan/empty label'
 for e in tree.xpath('//*[@aria-describedby or @aria-labelledby]'):
  for attr in ['aria-describedby','aria-labelledby']:
   for target in e.get(attr,'').split():assert target in ids,'unresolved ARIA relation'
 if slug=='aspect-ratio':assert tree.xpath('//img[@alt and string-length(normalize-space(@alt)) > 0]'),'media text alternative'
 if slug=='badge':assert any(visible_text(e) and e.get('aria-hidden')!='true' for e in tree.xpath('//span[@data-slot="badge"]')),'badge visible text'
 if slug in {'card','empty','item'}:assert tree.xpath('//h2|//h3'),'caller supplies real heading'
 if slug=='field':assert tree.xpath('//fieldset/legend') and tree.xpath('//input[@aria-invalid="true"]') and tree.xpath('//*[@role="alert"]'),'native grouping/error example'
 if slug=='kbd':assert tree.xpath('//kbd') and not tree.xpath('//kbd[@role or @tabindex]'),'notation is not shortcut registration'
 if slug=='marker':assert tree.xpath('//*[@data-slot="marker-icon" and @aria-hidden="true"]') and visible_text(tree.xpath('//*[@data-slot="marker-content"]')[0]),'textual marker with decorative icon'
 if slug=='separator':assert tree.xpath('//*[@role="separator" and @aria-orientation="horizontal"]') and not tree.xpath('//*[@role="separator" and @tabindex="0"]'),'nonfocusable separator'
 if slug=='skeleton':assert tree.xpath('//*[@aria-busy="true"]') and any(visible_text(e) for e in tree.xpath('//*[@role="status"]')) and tree.xpath('//*[@data-slot="skeleton" and @aria-hidden="true"]'),'meaningful host loading feedback'
 if slug=='spinner':assert tree.xpath('//*[@role="status" and string-length(normalize-space(@aria-label)) > 0]'),'named loading indicator'
 if slug=='table':assert tree.xpath('//table/caption') and tree.xpath('//thead//th[@scope="col"]') and tree.xpath('//tbody//th[@scope="row"]'),'caption/header relationships'
 return tree
rows=[]
for s in FAMILIES:
 p=LIB/'components'/s/'accessibility.html';text=p.read_text();check(s,text);cases=[{'id':'actual-reference-native-semantics','result':'pass'}]
 if s in {'label','field'}:
  bad=text.replace('for="label-project"','for="missing"').replace('for="field-email"','for="missing"')
 elif s=='aspect-ratio':bad=text.replace('alt="Mountain lake at sunrise"','alt=""')
 elif s=='badge':bad=text.replace('data-slot="badge"','data-slot="badge" aria-hidden="true"')
 elif s=='table':bad=text.replace('scope="col"','scope=""')
 elif s=='skeleton':bad=text.replace('Loading contacts','')
 elif s=='spinner':bad=text.replace('aria-label="Loading contacts"','aria-label=""')
 elif s=='separator':bad=text.replace('role="separator"','role="separator" tabindex="0"')
 elif s=='kbd':bad=text.replace('data-slot="kbd-group"','data-slot="kbd-group" role="button"')
 elif s=='marker':bad=text.replace('aria-hidden="true"','aria-hidden="false"')
 elif s in {'card','empty','item'}:bad=text.replace('<h2>','<div>').replace('</h2>','</div>').replace('<h3>','<div>').replace('</h3>','</div>')
 else:bad=None
 if bad:
  try:check(s,bad)
  except AssertionError:cases.append({'id':'meaningful-negative-semantic-counterexample','result':'pass'})
  else:raise AssertionError('Counterexample accepted: '+s)
 rows.append({'component':s,'htmlSha256':sha(p),'cases':cases})
write(LIB/'validation/contract-cases/content-native-semantics-v1.json',{'result':'PASS','scope':'Concrete native reference compositions and finite semantic counterexamples; no full accessibility certification.','components':rows});print(sum(len(r['cases']) for r in rows),'native semantic cases passed')
