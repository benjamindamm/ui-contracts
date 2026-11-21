#!/usr/bin/env python3
"""Import local native Figma observations into explicitly bounded shadcn drafts.
No runtime API, event, keyboard or ARIA behavior is inferred from a picture.
Existing components are never overwritten.
"""
import hashlib,json,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
LIB=ROOT/'libraries/shadcn'
def read(p):return json.loads(p.read_text())
def put(p,d):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def slug(s):return re.sub('[^a-z0-9]+','-',s.lower()).strip('-')
inv=read(LIB/'figma/source-inventory.json');index=read(LIB/'library.json')
profiles=read(ROOT/'tools/completeness/profiles.json')['profiles']
# Author interpretations of task suitability, explicitly separate from native observations.
purposes={
'accordion':('Expose related sections on demand.','Do not conceal information every reader must compare.','Single versus multiple expansion, trigger-to-panel identity and disabled navigation.'),
'alert':('Present contextual information or a problem inside a page.','Do not assume every visible alert should interrupt assistive technology.','Severity, optional action, live announcement timing and heading relationships.'),
'alert-dialog':('Request an explicit decision before a consequential action.','Avoid routine information in an interrupting confirmation.','Modal lifecycle, destructive default focus, confirmation, cancellation and focus return.'),
'aspect-ratio':('Keep media within a predictable proportional area.','The ratio does not supply a text alternative or image loading policy.','Ratio input, crop versus fit, intrinsic size and child content semantics.'),
'attachment':('Display an attached file and its metadata.','Do not imply upload completion from an attachment tile.','File identity, download/removal actions, progress and failure feedback.'),
'avatar':('Represent a person or entity with an image or fallback.','Do not use an avatar as the sole identity label.','Image/fallback precedence, accessible identity and group overflow.'),
'badge':('Show a short status or category adjacent to content.','Do not encode meaning solely through the color.','Static versus actionable usage and equivalent status text.'),
'breadcrumb':('Show the current location within a navigation hierarchy.','Avoid treating browsing history as a hierarchy.','Destination identity, current item, overflow menu and accessible navigation name.'),
'bubble':('Group conversational content by speaker.','Do not use position or color as the sole speaker indication.','Speaker attribution, timestamps, direction and nested actions.'),
'button-group':('Present related actions as an adjacent group.','Avoid grouping unrelated or indistinguishable actions.','Group labeling, action order, separators and descendant button contracts.'),
'calendar':('Choose or inspect dates in a calendar layout.','A visual date grid does not define locale or availability.','Single/range selection, month navigation, unavailable dates and keyboard grid focus.'),
'card':('Group a related heading, content and optional actions.','Do not create nested ambiguous clickable surfaces.','Heading hierarchy, content slots, optional actions and card navigation behavior.'),
'carousel':('Browse a bounded sequence of content panels.','Avoid hiding mandatory sequential task steps.','Current slide identity, previous/next bounds, rotation policy and announcements.'),
'chart':('Locate chart examples in the source library.','The overview page is not a data or accessible-chart specification.','Data mapping, scales, legends, equivalent table and interactive tooltips.'),
'code-block':('Present formatted source text and optional code actions.','Syntax color alone must not carry the explanation.','Language, copy action, line navigation, wrapping and long-text access.'),
'collapsible':('Reveal a supplementary content region.','Avoid concealing essential task instructions.','Trigger identity, expansion ownership, disabled state and focus when collapsing.'),
'combobox':('Find and choose an item from a filtered choice set.','Do not collapse active option, search text and committed value.','Filtering, active option, commitment, escape restoration and popup focus.'),
'command':('Find and invoke commands in a searchable panel.','Do not equate command invocation with value selection.','Search matching, grouping, disabled items, shortcut conflicts and dismissal.'),
'context-menu':('Offer contextual actions for a specific target.','Provide an accessible route beyond pointer context-click.','Target identity, invocation keys, submenu navigation and focus restoration.'),
'data-table':('Inspect and manipulate structured records.','The overview contains no complete record schema.','Columns, stable row keys, sort/filter/selection contracts and accessible table structure.'),
'date-picker':('Enter or choose a date using a field and calendar.','Do not infer date parsing or locale from an example.','Text parsing, calendar binding, confirmation, invalid dates and popup dismissal.'),
'dialog':('Complete a focused task in a temporary surface.','Avoid nested modals without an explicit focus strategy.','Modal versus nonmodal ownership, close conditions, focus containment and return.'),
'drawer':('Show a temporary surface entering from an edge.','The depicted position does not establish modal semantics.','Drag/close behavior, modal policy, background access and focus return.'),
'dropdown-menu':('Expose a menu of actions from a trigger.','Do not substitute a menu for ordinary form value selection.','Trigger activation, item/check/radio behavior, nested menus and dismissal.'),
'empty':('Explain that a collection or task area has no content.','Distinguish empty, unavailable and failed loading.','Reason text, optional recovery action and updates when content appears.'),
'field':('Arrange a control with its label, explanation and errors.','A visible label alone does not establish a programmatic association.','Control binding, required/invalid states, description/error IDs and grouping.'),
'hover-card':('Preview supplementary information about a linked target.','Essential information needs an available non-hover route.','Pointer/focus triggers, delay, dismissal, persistence and nested links.'),
'input-group':('Combine a text-entry field with related adornments and actions.','Adornments must not become substitute labels.','Primary control identity, action semantics, description association and focus order.'),
'input-otp':('Enter a short one-time code in grouped positions.','Grouping must not obstruct paste or assistive technology.','Code length/alphabet, paste distribution, autofill, validation and deletion focus.'),
'item':('Present a structured item with supporting content and actions.','Avoid ambiguous nested whole-row and secondary actions.','Item key, content slots, main action and secondary focus order.'),
'kbd':('Display a keyboard key or shortcut notation in text.','Notation does not itself register a shortcut.','Platform-specific notation, spoken shortcut meaning and actual binding ownership.'),
'label':('Name a control or related field group.','Do not infer association from visual proximity.','Target identity, required markers and native label or legend selection.'),
'marker':('Identify a point, entity or status with a compact marker.','Do not encode identity solely by marker appearance.','Marker meaning, text equivalent, anchoring and static versus actionable usage.'),
'menubar':('Expose grouped application-style menus.','Ordinary site links do not automatically need menubar behavior.','Roving focus, menu opening, submenu traversal and command invocation.'),
'message':('Present a conversational message with its metadata.','Do not remove speaker identity when visually compacting messages.','Message identity, speaker/time semantics, content updates and nested actions.'),
'message-scroller':('Browse a conversation history in a scrolling region.','New messages must not unexpectedly displace a reader of older content.','Scroll anchoring, unread position, virtualization, update announcements and history loading.'),
'native-select':('Choose a value using the platform native select control.','Source styling does not establish options or value types.','Option keys, placeholder/empty value, disabled options and native event exposure.'),
'navigation-menu':('Navigate among grouped site destinations.','Navigation destinations and application commands need distinct semantics.','Link targets, disclosure focus, active destination and mobile arrangement.'),
'pagination':('Navigate between bounded pages of a collection.','Do not invent total counts when the backend cannot provide them.','Current page, next/previous bounds, destination URLs and page change announcements.'),
'popover':('Present anchored supplementary content or controls.','Do not infer modal focus behavior from placement.','Anchor identity, open ownership, collision placement, outside dismissal and focus return.'),
'progress':('Represent advancement of an ongoing task.','Unknown duration needs a distinct indeterminate state.','Range/unit, accessible name/value, indeterminate status and update cadence.'),
'questionnaire':('Arrange a prompt with response options and navigation.','A design example does not define scoring or required answers.','Question/answer data, selection commitment, progression, error and completion semantics.'),
'radio-group':('Choose one option from a related exclusive set.','Independent yes/no choices require different semantics.','Option value identity, empty selection policy, group label and keyboard navigation.'),
'scroll-area':('Provide a bounded viewport for overflowing content.','Do not conceal essential content behind inaccessible scrolling.','Scroll axis, keyboard reachability, nested scrolling and custom scrollbar semantics.'),
'select':('Choose an option from a custom selection popup.','Active option and committed value remain distinct decisions.','Option keys, typeahead, selection commitment, dismissal and trigger focus.'),
'separator':('Separate related regions or items visually.','Orientation alone does not decide whether separation is meaningful.','Informative versus decorative use, orientation and associated grouping.'),
'sheet':('Expose a task surface at a viewport edge.','Edge position does not establish modality or close behavior.','Side/size, background interaction, close conditions, initial focus and return.'),
'sidebar':('Organize persistent or collapsible side navigation.','Collapsing must not remove access to essential destinations.','Expanded/collapsed ownership, nested menu items, selected destination and small-screen mode.'),
'skeleton':('Reserve layout space while content loads.','Do not imply meaningful content or hide an indefinite failure.','Loading ownership, motion preference, hiding placeholder shapes and loaded-content announcement.'),
'slider':('Adjust a bounded numeric value by dragging or keys.','Provide suitable precision and a usable alternative for exact values.','Range, step, multiple thumbs, value commitment and keyboard increments.'),
'spinner':('Indicate that work is in progress.','Animation does not communicate purpose or completion by itself.','Accessible status text, reduced motion, progress ownership and timeout/failure replacement.'),
'table':('Present data in aligned rows and columns.','Do not use table semantics solely for visual alignment.','Header associations, captions, cell data types and interactive cell descendants.'),
'tabs':('Switch among related content panels within a region.','Do not use tabs to disguise sequential task steps.','Tab-panel keys, initial selection, automatic/manual activation and roving focus.'),
'textarea':('Enter multiline free text.','Do not infer validation limits from sample content.','Value/update event, label, resize/scroll, line breaks and validation feedback.'),
'toast':('Present transient task feedback with optional action.','Critical decisions need persistent and recoverable feedback.','Announcement priority, duration/pause, action focus, stacking and dismissal.'),
'toggle-group':('Switch action modes individually or in a related group.','Pressed state, single selection and multiple selection are separate contracts.','Per-toggle identity, selection mode, group label and keyboard focus.'),
'tooltip':('Explain a target with a short supplementary text.','Do not place required or independently interactive content only in a tooltip.','Focus/hover triggers, accessible description, delay, Escape and persistence.'),
'trace':('Present a sequence of execution or activity steps.','Visual nesting does not define status or chronology.','Step identity, hierarchy, updates, expansion and accessible status equivalents.'),
}
content={'alert','aspect-ratio','avatar','badge','bubble','card','chart','empty','field','item','kbd','label','marker','message','progress','separator','skeleton','spinner','table','code-block','trace'}
existing={'button','checkbox','input','switch'}
for page in inv['pages']:
 if page['kind'] not in ('component','chart') or not page['top']:continue
 key={'contex-menu':'context-menu','input-opt':'input-otp','seperator':'separator','toggle-and-toggle-group':'toggle-group'}.get(page['slug'],page['slug'])
 if page['kind']=='chart':key='chart-'+key
 if key in existing:continue
 folder=LIB/'components'/key
 if (folder/'component.json').exists():continue
 data=read(ROOT/'.runtime/shadcn-inventory/pages'/f"{page['id'].replace(':','-')}.json")
 name=page['name'].strip()
 if page['kind']=='chart':name='Chart '+name
 name={'Contex Menu':'Context Menu','Input OPT':'Input OTP','Seperator':'Separator','Toggle & Toggle Group':'Toggle & Toggle Group'}.get(name,name)
 purpose,avoid,gaps=purposes.get(key,(f"Display {page['name'].strip().lower()} data in a chart.",'Do not rely only on color, geometry or hover for access to the values.','Data schema, units/scales, legends, equivalent data table, text summary and interactive tooltip behavior.'))
 profile='content-display/1' if key in content or key.startswith('chart-') else 'interactive-control/1'
 frames=data['frames']; details=data['details']
 # Deduplicate variant roots; source structures and property definitions remain in observations.
 samples=[]
 for part in page['componentSets']:
  for v in part['variants']:samples.append({'id':v['id'],'name':part['name']+' / '+v['name'],'part':part['id'],'kind':'component-variant'})
 for part in page['components']:samples.append({'id':part['id'],'name':part['name'],'part':part['id'],'kind':'standalone-component'})
 if not samples:
  for frame in frames:
   children=[x for x in frame.get('children',[]) if x['type'] not in ('TEXT',) and x.get('name') not in ('Header','Title','Divider')]
   samples.extend({'id':x['id'],'name':x['name'],'part':frame['id'],'kind':'documented-example'} for x in children)
 if not samples:samples=[{'id':f['id'],'name':f['name'],'part':f['id'],'kind':'documentation-frame'} for f in frames]
 lookup={}
 def walk(n):
  lookup[n['id']]=n
  for c in n.get('children',[]):walk(c)
 for n in frames+details:walk(n)
 # CSS uses explicit native dimensions and presentational values only; no inferred pseudo-state behavior.
 css=['/* Static Figma observations; selectors bind design node IDs, not a runtime API. */']
 for sample in samples:
  n=lookup.get(sample['id']);
  if not n:continue
  props={'box-sizing':'border-box'}
  for attr in ('width','height'):
   if isinstance(n.get(attr),(int,float)):props[attr]=f"{n[attr]}px"
  if n.get('cornerRadius'):props['border-radius']=' '.join(f'{v}px' for v in n['cornerRadius'])
  if 'opacity' in n:props['opacity']=str(n['opacity'])
  layout=n.get('layout',{})
  if layout.get('mode') in ('HORIZONTAL','VERTICAL'):
   props['display']='flex';props['flex-direction']='row' if layout['mode']=='HORIZONTAL' else 'column'
   if 'gap' in layout:props['gap']=f"{layout['gap']}px"
   if layout.get('padding'):props['padding']=' '.join(f'{v}px' for v in layout['padding'])
  fills=n.get('fills',[])
  if fills and fills[0].get('color'):props['background-color']=fills[0]['color']
  css.append(f'/* {sample["name"]} */\n[data-figma-node="{sample["id"]}"] {{\n'+''.join(f'  {p}: {v};\n' for p,v in props.items())+'}')
 if len(css)==1:css.append('[data-figma-page="'+page['id']+'"] { box-sizing: border-box; }')
 folder.mkdir(parents=True)
 (folder/'layout.css').write_text('\n'.join(css)+'\n')
 parts=page['componentSets']+page['components']
 declarations=[]
 seen=set()
 for part in parts or [{'id':f['id'],'name':f['name']} for f in frames]:
  pn=re.sub('[^a-zA-Z0-9]','',part['name']) or 'Content'
  if pn in seen:pn+='Node'+part['id'].replace(':','x')
  seen.add(pn)
  declarations.append({'kind':'class','name':pn,'description':f"Design anatomy candidate from Figma node {part['id']}. No JavaScript class, runtime properties or events are established by this static source.",'cssParts':[{'name':'source-'+part['id'].replace(':','-'),'description':part['name']+'; native design part, not yet a runtime CSS part API.'}]})
 put(folder/'interface.json',{'schemaVersion':'2.1.0','modules':[{'kind':'javascript-module','path':key+'.js','declarations':declarations}]})
 comp={'format':'ui-contract-component-draft','id':'shadcn:'+''.join(s.title() for s in key.split('-')),'version':'0.1.0','status':'draft','domains':{'interface':'interface.json','visual':{'tokens':'../../tokens.json','css':'layout.css'}},'anatomy':{'source-'+part['id'].replace(':','-'):part['name']+' (Figma '+part['id']+')' for part in parts or [{'id':f['id'],'name':f['name']} for f in frames]},'stories':'stories.json','ux':'ux.json'}
 put(folder/'component.json',comp)
 put(folder/'stories.json',{'format':'shadcn-figma-stories/1','scope':'Static native design variants and documented examples; not executable interaction tests.','source':{'path':inv['source'],'sha256':inv['sha256'],'page':page['id']},'stories':[{'id':'figma-'+s['id'].replace(':','-'),'name':s['name'],'kind':s['kind'],'view':{'figmaNode':s['id'],'part':s['part']},'expectation':'Preserve this native static source depiction; event, value and focus contracts remain unresolved.'} for s in samples]})
 put(folder/'ux.json',{'componentId':comp['id'],'purpose':purpose,'avoid':avoid,'classification':'author-interpretation','basis':f"Native source page {page['id']} ({page['name'].strip()}), observed anatomy and examples.",'openDecisions':gaps,'profile':profile,'profileRationale':'Meaningful content or content container; not classified as decorative. Any interactive descendants need separate behavior and accessibility contracts.' if profile=='content-display/1' else 'The family presents controls or navigation; static depictions do not establish an interactive contract.'})
 put(folder/'figma/figma-observations.json',{'format':'shadcn-figma-observations/1','source':inv['source'],'sha256':inv['sha256'],'classification':'observation','reader':'@leogcode/figma-reader 0.4.2','page':page,'frames':frames,'parts':details,'scope':'All reported sets and standalone components on this page. Normalized visual trees are limited to depth 3; native FIG export retains deeper editable trees. Hidden source variants are included in the component inventory.','unestablished':['runtime public API and event payloads','state transitions and commitment/cancellation','native or ARIA semantics, names, keyboard and focus','responsive adaptation and runtime contrast','full token variable-to-DTCG mapping']})
 req={r['id']:{'status':'open','note':gaps if r['domain'] in ('behavior','html','interface','ux') else 'Native observations need an explicit rule mapping.'} for r in profiles[profile]['requirements']}
 req['VIS-002']={'status':'mapped','evidence':[{'sha256':sha(folder/'layout.css'),'selector':{'kind':'lines','value':f"1:{len((folder/'layout.css').read_text().splitlines())}"}}]}
 req['UX-001']={'status':'mapped','evidence':[{'sha256':sha(folder/'ux.json'),'selector':{'kind':'json-pointer','value':'/purpose'}}]}
 put(folder/'validation/completeness.json',{'format':'ui-contracts-completeness/1','componentId':comp['id'],'componentSha256':sha(folder/'component.json'),'profile':profile,'profileSha256':sha(ROOT/'tools/completeness/profiles.json'),'requirements':req})
 rows=['# '+name+' · source-bound Draft','',f"Quelle `{inv['source']}`, SHA-256 `{inv['sha256']}`, Seite `{page['id']}`. [Beobachtungen](figma/figma-observations.json) bewahren native IDs, Varianten, Eigenschaftsdefinitionen und Geometrie.",'','## Aufgabe und Grenze','',purpose+' '+avoid,'','Das ist eine statische Rückführung aus dem lokalen Figma-Export. `interface.json` führt ausschliesslich Design-Anatomiekandidaten; die dortigen Modul-/Klassennamen sind zukünftige Bindungsplätze, keine belegte JavaScript-Implementierung. `layout.css` bindet konkrete native Knotenmasse und Darstellungen über `data-figma-node`. Die globale Tokenbindung ist vorhanden, ihre komponentenspezifische Zuordnung bleibt offen. Keine SCXML- oder HTML/ARIA-Regel wird aus dem Bild erfunden.','',f"Explizites Coverage-Profil: `{profile}`. Alle Komponenten bleiben `draft`. **Offene fachliche Entscheidungen:** {gaps}",'','## Vollständig inventarisierte Teile','', '| Teil | Quellknoten | Varianten |','| --- | --- | --- |']
 for part in parts:rows.append(f"| {part['name']} | `{part['id']}` | {len(part.get('variants',[]))} |")
 if not parts:rows.append('| Dokumentationsbeispiele ohne lokale Masterkomponente | '+', '.join('`'+f['id']+'`' for f in frames)+' | siehe Stories |')
 rows+=['',f"[Stories](stories.json) erfassen {len(samples)} native Varianten/Beispiele. [Aktueller Coverage-Record](validation/completeness.json) hält die offenen Kriterien und gebundene Belege fest.",'','## Editierbarer Ausschnitt und Prüfung','',f"`{key}.fig` und `preview.png` werden mit dem gemeinsamen quellgesteuerten Exporter erstellt. Der Ausschnitt erhält native editierbare Knoten und benötigte Komponenten-/Variablen-/Bildabhängigkeiten. Die PNG ist eine verkleinerte Übersicht der Quelldokumentation. `validation/preview-check.json` bindet Ein- und Ausgaben per Hash und nennt Rückleseprüfungen und Renderinggrenzen. Das ist kein Nachweis identischer Figma-Pixel oder bedienbarer Webkomponenten."]
 (folder/'README.md').write_text('\n'.join(rows)+'\n')
 index['components'][name]='components/'+key+'/component.json'
 print(key,len(samples),profile)
put(LIB/'library.json',index)
