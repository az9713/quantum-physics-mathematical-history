"""Read-only book audit; writes only the new report, data and source manifest."""
from pathlib import Path
from collections import Counter
from itertools import product
from urllib.parse import urlsplit,unquote
import hashlib,html,json,re
from bs4 import BeautifulSoup

B=Path(__file__).resolve().parents[1]
inputs={}
def read(rel):
 p=B/rel;raw=p.read_bytes();inputs[rel]=hashlib.sha256(raw).hexdigest()
 return raw.decode('utf-8-sig')
def load(rel):return json.loads(read(rel))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def esc(s):return html.escape(str(s),quote=True)
def norm(s):return re.sub(r'\s+',' ',s).strip()
def href(path,label=None):
 return '<a href="'+esc(path)+'">'+esc(label or path)+'</a>'
def source(rel,loc=''):
 return href(rel)+((' <span class="locator">'+esc(loc)+'</span>') if loc else '')

status=load('production/current-status.json')
manifest=load('production/manifest.json')
reviewed=load('production/reviewed-checkpoints.json')
companions=load('production/reviewed-companions.json')
foundations=load('production/reviewed-foundations.json')
lives=load('production/reviewed-lives.json')
required=load('production/required-proof-followups.json')
obligations=load('research/contribution-obligations.json')
inventory=load('research/contribution-inventory.json')
life_inventory=load('research/life-stories.json')
images=load('research/document-images.json')
references=load('research/primary-publications.json')
navigation=load('research/chapter-navigation-manifest.json')
plan=load('plan/chapters.json')
six=load('reviews/six-chapters-direct-completion-audit.json')
read('spec/book-spec.md');read('spec/verification-protocol.md')
read('BOOK-STATE.yaml')
index=BeautifulSoup(read('index.html'),'html.parser')
index_targets={unquote(urlsplit(a['href']).path) for a in index.select('a[href]')}
history=BeautifulSoup(read('history.html'),'html.parser')
history_targets={unquote(urlsplit(a['href']).path) for a in history.select('a[href]')}
main_index={x['id']:x for x in manifest['chapters']}
checkpoints={x['chapter']:x for x in reviewed['chapters']}
reviewed_ids=set(status['reviewed_main_chapter_ids'])
assert len(reviewed_ids)==reviewed['reviewed_main_chapters']==66
nav_index={x['file']:x for x in navigation['rows']}
doc_cache={}
def doc(rel):
 if rel not in doc_cache:doc_cache[rel]=BeautifulSoup(read(rel),'html.parser')
 return doc_cache[rel]
def digest_binding(rel,record):
 raw=(B/rel).read_bytes();current=sha(B/rel)
 expected=set()
 for k in ('html_sha256','html_sha256_at_integration'):
  if record.get(k):expected.add(record[k].lower())
 bind=record.get('review_version_binding',{})
 expected.update(x.lower() for x in bind.get('review_hash_candidates',[]))
 if bind.get('navigation_stripped_sha256'):expected.add(bind['navigation_stripped_sha256'].lower())
 if current in expected:return 'Exact current bytes match the registered checkpoint'
 nav=nav_index.get(Path(rel).name)
 if nav:
  # Use only the exact recorded owned blocks, allowing their recorded newline variants.
  blocks=list(nav.get('blocks',{}).values())
  for styles in product(('\n','\r\n'),repeat=len(blocks)):
   candidate=raw;valid=True
   for text,eol in zip(blocks,styles):
    block=text.replace('\r\n','\n').replace('\n',eol).encode('utf-8')
    if candidate.count(block)!=1:valid=False;break
    candidate=candidate.replace(block,b'',1)
   if valid and hashlib.sha256(candidate).hexdigest() in expected:
    return 'Science bytes match a registered checkpoint after exact owned-navigation removal'
 return 'Current bytes are not matched by this registered checkpoint; reconcile successor reviews'

main=[]
for n in range(1,73):
 cid=f'C{n:02}';rel=f'chapters/ch{n:02}.html';d=doc(rel);rec=checkpoints.get(cid)
 h=d.find('h1')
 main.append({'id':cid,'path':rel,'title':h.get_text(' ',strip=True) if h else main_index[cid]['title'],
  'sha256':sha(B/rel),'checkpoint':'Bounded chapter review recorded' if cid in reviewed_ids else 'Pending in saved main review cycle',
  'binding':digest_binding(rel,rec) if rec else 'No registered main checkpoint',
  'source_audit':main_index[cid].get('source_audit','No complete source-corpus certification recorded'),
  'presentation':('Current direct desktop/mobile and actual A4 checks passed; full scientific acceptance pending' if n==61 else ('Current reader/print access explicitly refused; static checks only' if n in (43,44,46,55,60) else main_index[cid].get('presentation','Not specified in manifest'))),
  'index_link':rel in index_targets})

review_text={}
for p in sorted((B/'reviews').glob('*.md')):
 rel=p.relative_to(B).as_posix();review_text[rel]=read(rel)
supplements=[]
registered={x['path']:x for x in companions['companions']}
for p in sorted((B/'chapters').glob('ch*-s*.html')):
 if not re.fullmatch(r'ch\d{2}-s\d{2}\.html',p.name):continue
 rel=p.relative_to(B).as_posix();d=doc(rel);h=d.find('h1');rec=registered.get(rel);current=sha(p)
 reports=[r for r,t in review_text.items() if current.lower() in t.lower()]
 supplements.append({'path':rel,'title':h.get_text(' ',strip=True) if h else p.stem,
  'sha256':current,'registered':bool(rec),'binding':digest_binding(rel,rec) if rec else 'Not in reviewed-companions register',
  'index_link':rel in index_targets,'exact_hash_mentions':reports,
  'status':rec.get('status','') if rec else 'Consult exact review reports; absence from register does not mean unwritten'})
bridge_records={x['id']:x for x in foundations['foundations']}
bridges=[]
for p in plan['bridges']:
 rel=p.get('manuscript',f'bridges/{p["id"].lower()}.html');exists=(B/rel).exists();rec=bridge_records.get(p['id'])
 if exists:read(rel)
 bridges.append({'id':p['id'],'title':p['title'],'path':rel if exists else None,
  'file_exists':exists,'registered':bool(rec),'plan_status':p['status'],'proof_scope':p['proof_scope'],
  'used_by':p['used_by'],'binding':digest_binding(rel,rec) if exists and rec else 'No registered standalone bridge checkpoint'})
portraits=[]
for r in lives['portraits']:
 rel=r['path'];read(rel)
 portraits.append({'id':r['id'],'path':rel,'status':r['status'],'sha256':sha(B/rel),
  'binding':digest_binding(rel,r)})

# The action register is reconciled explicitly, not generated from a word search.
actions=[]
def action(cid,title,detail,category='Coverage',priority='P1',state='Recorded open',refs=(),close=''):
 actions.append({'id':'W'+str(len(actions)+1).zfill(3),'area':cid,'title':title,'detail':detail,
  'category':category,'priority':priority,'state':state,'sources':list(refs),'completion_test':close})
action('Book-wide','Reconcile the full quantum-relevant publication corpus',
 'For each of the 31 quantum-core scientists, reconcile authoritative collected works, bibliographies, archive catalogues, coauthored papers, versions, corrections and omitted contributions. The contribution inventory is a research seed; it is not a denominator proving completeness.',
 'Sources / corpus','P0','Confirmed pending',['research/corpus-audit.md','research/contribution-inventory.json','spec/book-spec.md'],
 'Every in-scope contribution has an explicit disposition, original source/version, chapter destination, exact result/proof status and current independent review. Brief classical background is not expanded into seven full careers.')
action('Book-wide','Finish the six pending main-chapter reviews',
 'C43, C44, C46, C55, C60 and C61 remain pending in the saved 66/72 bounded review cycle. Recent author additions do not inherit older reviews automatically.',
 'Review','P0','Confirmed pending',['reviews/six-chapters-direct-completion-audit.json','production/current-status.json'],
 'Close each specific mathematical/source issue and bind the required current reviews and allowed reader checks to the final bytes.')
action('Book-wide','Reconcile all chapter and supplement result/dependency ledgers',
 'Map the 72 chapters and their planned section tasks to actual exact statements, complete derivations, assumptions, supporting bridges, original-source passages, figures and fully worked solutions. A drafted page or a bounded chapter review does not certify all contributions of its scientists.',
 'Coverage','P1','Confirmed pending',['plan/chapters.json','spec/verification-protocol.md','production/manifest.json'],
 'Every required result has an explicit current proof/dependency/review disposition, including any narrower modern model replacing an original argument.')
action('Book-wide','Classify and reconcile the original-publication bibliography',
 'The reference index contains '+str(len(references['records']))+' chapter/portrait reference records, not that many unique original papers. '+str(sum(x.get('source_type')=='Source type awaiting editorial classification' for x in references['records']))+' records still use the generic awaiting-classification label. Remove duplicates by work/version without losing collaborators or errata, separate original/translation/archive/secondary sources, and refresh stale source notes.',
 'Sources / corpus','P1','Confirmed pending',['research/primary-publications.json','bibliography.html','research/primary-source-audit.md'],
 'The bibliography is deduplicated by original work and version, accurately typed, reconciled to live source notes, and supports the scientist-by-scientist coverage audit.')
for row in six['chapters']:
 cid=f'C{row["chapter"]:02}'
 for task in row['remaining_boundaries']:
  cat='Reader / integration' if 'reader/print' in task else ('Sources / corpus' if any(w in task.lower() for w in ('original','gell-mann','collation','convention','yukawa')) else 'Mathematics')
  action(cid,task, 'Latest direct audit. Completed additions: '+'; '.join(row['completed_direct_work'])+'.',
   cat,'P0' if cid=='C61' and cat=='Mathematics' else 'P1','Confirmed pending',
   ['reviews/six-chapters-direct-completion-audit.json','production/SIX-CHAPTER-DIRECT-CONTINUATION.md'],
   'Supply the missing proof or source identification within its exact hypotheses; for a recorded scope limit, retain the correct limit and do not invent an impossible stronger result.')
overrides={
 'C45-S01':('Finish the separate CPT strengthening','The finite-dimensional Jordan classification has a bounded review; do not reopen that entire proof as if unwritten. The follow-up register still separates a stronger CPT obligation.'),
 'C47-S01':('Complete the original Wu–Yang source-image collation','The stated monopole-harmonic Hilbert-space/domain proof has a bounded PASS, including the formal-adjoint correction. The original-page gap is separate.'),
 'C54-S01':('Complete the broader original microscopic helium-3 reconstruction','The dirty-superconductor theorem and the selected C54-S02 helium-3 model have bounded reviews; they do not certify the full original microscopic program.'),
 'C57':None,
 'C62-S01':('Resolve original scalar/quartic normalization and wider original scope','The stated coupled one-loop flow and invariant uniqueness are reviewed; the open item is the original normalization/corpus crosswalk, not merely solving the flow equations.'),
 'C63':('Reconstruct the individual historical Landau-gauge graph coefficients','The modern SU(N) determinant theorem and main proof-pointer transfer have bounded reviews. Individual original graph coefficients remain source inputs.'),
 'C66-S01':('Complete the original Leinaas–Myrheim and screened-plasma source program','The stated configuration-space and braid proof is reviewed; the original-publication and plasma-screening analysis is a separate boundary.'),
 'C62-S02':None,
 'B12':('Complete general QAP/gauge and historical-prescription transfer','The stated massive scalar forest induction and typeset companion are reviewed. General quantum-action-principle/gauge claims and full Hepp/Zimmermann original reconstruction remain separate.'),
 'C70':('Complete the remaining original and interacting string-program arguments','Selected no-ghost, lattice and modular companion proofs have later bounded reviews. Reconcile those before assigning new work; complete the residual cocycle/current-algebra/interacting heterotic and original Gotō/source obligations required by the book.')}
for r in required['items']:
 if r['chapter'] in {f'C{x["chapter"]:02}' for x in six['chapters']}:continue
 if r['chapter'] in overrides:
  if overrides[r['chapter']] is None:continue
  title,detail=overrides[r['chapter']]
 else:title,detail=r['required'],r['status']
 action(r['chapter'],title,detail,'Mathematics / sources','P1','Recorded open',
  ['production/required-proof-followups.json'],'Reconcile later bounded results, supply the remaining original-source/technical argument, and record exact current review scope.')
for o in obligations['items']:
 if o.get('current_delivery_reconciliation'):continue
 action(o.get('destination','Contribution corpus'),o['id']+': '+o['task'],
  'Origin: '+o.get('origin','')+'. Saved status: '+o.get('status',''),'Sources / corpus','P1','Recorded open',
  ['research/contribution-obligations.json']+([o['source_ledger']] if o.get('source_ledger') and (B/o['source_ledger']).exists() else []),
  'Complete the remaining result or source crosswalk; preserve already reviewed selected reconstructions and distinguish historical conjectures from theorems.')
for br in bridges:
 if not br['file_exists']:
  action(br['id'],'Reconcile the planned bridge: '+br['title'],
   'No standalone manuscript at the planned/default path and no registered standalone bridge review. Planned proof scope: '+br['proof_scope']+' Used by: '+', '.join(br['used_by'])+'. Relevant proofs may already exist inside chapters; this is not evidence that all this mathematics is absent.',
   'Dependencies','P1','Confirmed documentation gap',['plan/chapters.json','production/reviewed-foundations.json'],
   'Map every used prerequisite to a complete existing proof or declared mathematical baseline; author/review only the genuinely missing bridge material.')
action('Supplements','Finish supplement review and registration reconciliation',
 'There are '+str(len(supplements))+' supplement files, but '+str(len(registered))+' entries in reviewed-companions.json. C70-S02/S03 have separate bounded review records; register their exact accepted scopes rather than calling them unwritten. C01-S01/S02 and C24-S01 require individual current-verdict reconciliation.',
 'Review / integration','P1','Confirmed pending',['production/reviewed-companions.json','production/reviewed-supplements.json','reviews/navigation-sync-luna.md'],
 'Each supplement has current proof/history/source/reader evidence and the appropriate register entry, or an explicit pending disposition.')
action('Navigation','Prepare and review a fresh navigation synchronization',
 'The latest held code review passes under coordinated writer control and ordinary process-exception assumptions; the earlier NOT READY code finding was superseded. Live application is still blocked by stale canonical-set, index, external author-block and proposal bindings. Do not run the stale proposal.',
 'Reader / integration','P1','Confirmed pending',['reviews/navigation-sync-luna.md','research/chapter-navigation-manifest.json','research/chapter-navigation-sync-proposal.json','research/chapter-navigation-external-blocks.json'],
 'Reconcile all 95 chapter/supplement pages, refresh the author-block/index bindings, generate/review a fresh proposal, apply under the stated hold, and verify exact live navigation without bypassing access refusals.')
action('History','Finish source-backed historical integration and archive coverage',
 'All 34 separate portrait files have bounded review entries; seven classical subjects are intentionally brief. This does not certify every underlying letter, diary or archive manuscript. Complete the remaining source collation, accurately distinguish firsthand records from catalogues and retrospective testimony, and integrate the documentary material into the relevant scientific narrative.',
 'History / archives','P1','Confirmed pending',['production/reviewed-lives.json','research/life-stories.json','research/corpus-audit.md','research/relationship-atlas-audit.md'],
 'Every substantive personal/relationship claim has an exact source, locator, date/version and warranted strength; no invented private dialogue, motives, diagnoses or inferred friendship.')
action('Images','Reconcile documentary images, dates and reuse evidence',
 'Expand documentary image coverage where publicly available and reusable. Resolve or explicitly retain source conflicts, including the Planck–Bredig 1933 letter date; do not equate catalogue access with permission to reproduce private images. Verified images and linked-only catalogue records have different evidentiary status.',
 'History / archives','P1','Recorded open',['research/document-images.json','research/archive-gallery-ledger.json','reviews/documentary-images-review.md'],
 'Each reproduced item has item-specific provenance, creator/date/edition, visual inspection, caption/transcription/translation scope and reuse basis. Linked-only items stay clearly identified.')
action('Relationships','Reconcile and maintain the relationship atlas evidence',
 'The atlas is a bounded selection, not a complete social history. Catalogue-named correspondents, publication citations and parallel work are not proof of firsthand letter inspection, friendship or influence. Refresh any replaced source-link checks and reconcile portrait/navigation changes.',
 'History / archives','P2','Recorded open',['research/relationship-atlas-audit.md','scientist-relationships.html'],
 'Every displayed relationship retains its exact type, direction, dates/unknowns and documentary support; source and local links are checked on the current dataset.')
action('Book-wide','Complete final editorial, notation and production review',
 'A final whole-book review is not recorded. Reconcile notation, units, conventions, chronology and dependencies across chapters; verify all equations, figures, calculations and complete solutions at the final frozen versions. Check the index, history hub, bibliography, supplement links, offline behavior and final print outputs.',
 'Final production','P1','Confirmed pending',['spec/verification-protocol.md','BOOK-STATE.yaml','production/current-status.json'],
 'The final frozen book passes its scientific/history/source/figure/code/navigation/accessibility/print checks, with no material open issue hidden by a global verified label. No per-chapter user permission loop is introduced.')
action('Status records','Replace stale book-wide metadata after reconciliation',
 'BOOK-STATE.yaml still contains earlier worker/activity and not-started production language; some author ledgers still say review pending despite later bounded reviews. The reference inventory, review registers and navigation manifests describe different snapshots. This report does not silently rewrite them.',
 'Record reconciliation','P1','Confirmed pending',['BOOK-STATE.yaml','production/current-status.json','production/manifest.json','production/reviewed-checkpoints.json'],
 'Create one consistent final status snapshot with exact current file hashes, explicit scope, superseded findings and current source/review/reader dispositions.')

# Retain ALL dedicated remaining-work ledgers, including conflicting old states.
remaining_files=sorted(p for p in (B/'research').glob('*') if p.is_file() and p.suffix in ('.md','.json') and ('remaining' in p.name or p.name in ('early-obligation-reconciliation.json',)))
remaining=[]
for p in remaining_files:
 rel=p.relative_to(B).as_posix();text=read(rel)
 if p.suffix=='.json':
  try:content=json.loads(text)
  except json.JSONDecodeError:content=text
 else:content=text
 remaining.append({'path':rel,'sha256':sha(p),'content':content,
  'interpretation':'Historical and current ledger evidence. Reconcile against later reviews and the explicit delivery overlays; a pending word is not a new current failure.'})

# Extract every explicit task/limit from those ledgers for a readable register.
# Preserve rather than silently adjudicate ambiguous old author-review states.
delivered={x['id']:x['current_delivery_reconciliation'] for x in obligations['items'] if x.get('current_delivery_reconciliation')}
ledger_tasks=[]
seen_tasks=set()
def ledger_task(path,loc,title,record):
 key=(path,norm(title))
 if key in seen_tasks:return
 seen_tasks.add(key)
 rid=record.get('id','') if isinstance(record,dict) else ''
 overlay=delivered.get(rid)
 text=json.dumps(record,ensure_ascii=False,indent=2) if not isinstance(record,str) else record
 ledger_tasks.append({'source':path,'locator':loc,'id':rid,'title':title,'record':record,
  'state':'Selected result delivered; remaining wider scope must be distinguished' if overlay else 'Recorded task or limit; reconcile later reviews',
  'delivery_overlay':overlay})
def visit_tasks(path,node,loc='$'):
 if isinstance(node,dict):
  fields=[node[k] for k in ('task','item','remaining','required','required_action') if isinstance(node.get(k),str)]
  if not fields and node.get('id') and isinstance(node.get('scope'),str):fields=[node['scope']]
  if fields:ledger_task(path,loc,'; '.join(fields),node)
  for k,v in node.items():
   if isinstance(v,(dict,list)):visit_tasks(path,v,loc+'.'+k)
 elif isinstance(node,list):
  for i,v in enumerate(node):
   if isinstance(v,str) and any(k in loc.lower() for k in ('remaining','open','obligation','not_inspect','limitation')):
    ledger_task(path,loc+'['+str(i)+']',v,v)
   else:visit_tasks(path,v,loc+'['+str(i)+']')
for r in remaining:
 if not isinstance(r['content'],str):visit_tasks(r['path'],r['content'])
 else:
  for i,line in enumerate(r['content'].splitlines(),1):
   if line.startswith('- '):
    ledger_task(r['path'],'line '+str(i),line[2:].strip(),line[2:].strip())
   elif line.startswith('|') and re.search(r'\b(?:C\d{2}|B\d{2}|BOSE)-[A-Z0-9]',line):
    cells=[c.strip() for c in line.strip('|').split('|')]
    ledger_task(r['path'],'line '+str(i),' — '.join(cells[1:]),{'id':cells[0],'table_columns':cells[1:]})

# Search canonical top-level prose records, not PDFs, browser profiles, freezes,
# old HTML snapshots or downloaded external text. No blocked chapter is rendered.
pattern=re.compile(r'\b(?:pending|unresolved|unfinished|unverified|uninspected|not yet|not inspected|not read|not proved|not established|remain(?:s|ing)? open|access.denied|inaccessible|outside (?:the )?(?:proved|proof|scope)|await(?:ing)?|further work|TODO)\b',re.I)
evidence=[]
for folder in ('research','reviews'):
 for p in sorted((B/folder).glob('*.md')):
  if re.search(r'pre-|before-|snapshot|recovery-',p.name,re.I):continue
  rel=p.relative_to(B).as_posix();text=read(rel)
  blocks=re.split(r'\n\s*\n',text)
  offset=1
  for block in blocks:
   clean=norm(block)
   if pattern.search(clean):
    line=text.find(block)
    lineno=text[:max(0,line)].count('\n')+1
    evidence.append({'source':rel,'line':lineno,'text':clean,
     'area':(re.search(r'(?:ch|C)(\d{2})(?:-s(\d{2}))?',p.name).group(0) if re.search(r'(?:ch|C)(\d{2})(?:-s(\d{2}))?',p.name) else ('Life / history' if p.name.startswith('life-') else 'Book / foundations')),
     'classification':'Evidence to reconcile; may be a superseded finding or a declared theorem limit'})

structured_evidence=[]
open_status=re.compile(r'\b(?:pending|open|unwritten|unverified|uninspected|inaccessible|unavailable|unresolved|awaiting|not yet|not (?:accepted|established|proved|reviewed|drafted|started))\b|not_(?:reviewed|drafted|started)|to_be_',re.I)
status_key=re.compile(r'status|review|accept|access|pending|open|remain|unresolved|verif|complet|closed',re.I)
def inspect_states(path,node,pointer='$'):
 if isinstance(node,dict):
  flagged={k:v for k,v in node.items() if status_key.search(k) and (
   (isinstance(v,str) and open_status.search(v)) or
   (v is False and re.search(r'reviewed|verified|complete|closed',k,re.I)))}
  if flagged:
   fields={k:v for k,v in node.items() if v is None or isinstance(v,(str,int,float,bool))}
   structured_evidence.append({'source':path,'pointer':pointer,'flagged_fields':flagged,
    'scalar_record':fields,'state':'Saved status evidence; reconcile with current deliveries and later bounded reviews'})
  for k,v in node.items():
   if isinstance(v,(dict,list)):inspect_states(path,v,pointer+'.'+k)
 elif isinstance(node,list):
  for i,v in enumerate(node):inspect_states(path,v,pointer+'['+str(i)+']')
already={x['path'] for x in remaining}|{'research/contribution-inventory.json','research/contribution-obligations.json',
 'research/life-stories.json','research/primary-publications.json','research/book-incomplete-work.json','research/book-incomplete-work-inputs.json'}
for p in sorted((B/'research').glob('*.json')):
 rel=p.relative_to(B).as_posix()
 if rel in already or re.search(r'pre-|before-|snapshot|recovery-|freeze',p.name,re.I):continue
 if not re.search(r'ledger|state|plan|obligation|coverage|source-inventory|-(?:sources|results|claims|proofs)\.',p.name,re.I):continue
 try:content=load(rel)
 except (json.JSONDecodeError,UnicodeError):continue
 inspect_states(rel,content)

# Reference caveats are extracted from the live referenced note where possible.
source_gaps=[];reference_deltas=[];broken_refs=[]
source_pattern=re.compile(r'\b(?:uninspected|not (?:fully |visually |independently |newly )?(?:inspected|read|collated|accessed)|unavailable|inaccessible|metadata.only|abstract.only|full.{0,45}(?:pending|unread|uninspected)|await|remain.{0,35}(?:open|uninspected)|not.{0,15}facsimile)\b',re.I)
for r in references['records']:
 ref=r.get('chapter_reference','');u=urlsplit(ref);live=None
 target=B/unquote(u.path)
 if target.exists() and target.suffix=='.html' and u.fragment:
  element=doc(unquote(u.path)).find(id=unquote(u.fragment))
  if element:live=element.get_text(' ',strip=True)
  else:broken_refs.append({'id':r['id'],'reference':ref,'reason':'Target fragment absent'})
 elif not target.exists():broken_refs.append({'id':r['id'],'reference':ref,'reason':'Target file absent'})
 original=r.get('citation_and_source_note','')
 if live is not None and norm(live)!=norm(original):
  reference_deltas.append({'id':r['id'],'reference':ref,'indexed_note':original,'live_note':live})
 text=live if live is not None else original
 if source_pattern.search(text):
  source_gaps.append({'id':r['id'],'chapter':r.get('chapter',''),'reference':ref,
   'source_type':r.get('source_type',''),'note':text,
   'note_origin':'Live reader reference note (static read)' if live is not None else 'Saved reference index note'})

# Live link and owned navigation checks are static only.
nav_findings=[]
for r in main:
 d=doc(r['path'])
 for label,rel_expected in (('prev','../index.html' if r['id']=='C01' else f'ch{int(r["id"][1:])-1:02}.html'),
                            ('next','../index.html' if r['id']=='C72' else f'ch{int(r["id"][1:])+1:02}.html')):
  if not any(a.get('href')==rel_expected for a in d.select('nav a[rel~="'+label+'"]')):
   nav_findings.append({'document':r['path'],'issue':'Expected '+label+' target absent','expected':rel_expected})
 if not r['index_link']:nav_findings.append({'document':r['path'],'issue':'Main chapter absent from index targets'})
for r in supplements:
 if not r['index_link']:nav_findings.append({'document':r['path'],'issue':'Supplement absent from index targets'})
for target in ('archive-gallery.html','historical-narrative.html','history.html'):
 if target not in index_targets:
  nav_findings.append({'document':target,'issue':'No direct main-index link','history_hub_link':target in history_targets})
if reference_deltas:
 action('Bibliography','Refresh indexed notes that differ from live references',
  str(len(reference_deltas))+' saved reference notes differ in normalized text from their live target notes. These are synchronization findings, not automatically scientific errors; the report retains both versions for inspection.',
  'Record reconciliation','P1','Confirmed text differences',['research/primary-publications.json','bibliography.html'],
  'Review each difference, preserve the authoritative source-access scope and regenerate the bibliography/index without overwriting newer source findings.')
if nav_findings:
 action('Navigation','Reconcile live navigation/discoverability findings',
  str(len(nav_findings))+' static navigation/discoverability findings are listed below. A missing direct index link does not mean the artifact is absent or unreviewed.',
  'Reader / integration','P1','Confirmed static findings',['index.html','history.html','research/chapter-navigation-manifest.json'],
  'Link the intended current supplements and historical artifacts, then verify current immediate chapter navigation and index consistency.')

data={'title':'Incomplete work across the entire physics textbook','snapshot_date':'2026-12-10',
 'scope':'All recorded unfinished work found in the current controlling registers, every dedicated remaining-work ledger and canonical top-level research/review prose. It is not a fresh independent verification of every scientific claim.',
 'main_chapters':main,'supplements':supplements,'bridges':bridges,'portraits':portraits,
 'actions':actions,'contribution_obligations':obligations['items'],
 'contribution_inventory':inventory,'life_inventory':life_inventory,'document_images':images,
 'remaining_ledgers':remaining,'remaining_ledger_tasks':ledger_tasks,'evidence_register':evidence,
 'structured_status_evidence':structured_evidence,'source_access_caveats':source_gaps,
 'reference_note_differences':reference_deltas,'broken_reference_targets':broken_refs,
 'navigation_findings':nav_findings,
 'statistics':{'main_drafts':len(main),'bounded_review_checkpoint':len(reviewed_ids),
  'pending_main_cycle':72-len(reviewed_ids),'supplement_files':len(supplements),
  'registered_companions':len(registered),'portrait_checkpoints':len(portraits),
  'planned_bridges':len(bridges),'standalone_registered_bridges':len(bridge_records),
  'scientists':len(inventory['scientists']),
  'quantum_core_scientists':sum(s.get('coverage_role')=='quantum_core' for s in inventory['scientists']),
  'reference_records':len(references['records']),'source_caveat_records':len(source_gaps),
  'reference_note_text_differences':len(reference_deltas),'dedicated_remaining_ledgers':len(remaining),
  'explicit_ledger_task_or_limit_records':len(ledger_tasks),
  'structured_open_status_records':len(structured_evidence),
  'flagged_evidence_passages':len(evidence),'action_register_entries':len(actions)},
 'input_sha256':inputs}

def work_card(a):
 refs=' · '.join(source(x) for x in a['sources'])
 return '<article class="work-item" data-area="'+esc(a['area'])+'" data-category="'+esc(a['category'])+'" data-state="'+esc(a['state'])+'" data-priority="'+a['priority']+'"><div class="eyebrow">'+esc(a['id']+' · '+a['area']+' · '+a['priority'])+'</div><h3>'+esc(a['title'])+'</h3><p class="tags">'+esc(a['category']+' · '+a['state'])+'</p><p>'+esc(a['detail'])+'</p><details><summary>What would close this item?</summary><p>'+esc(a['completion_test'])+'</p></details><p class="sources">'+refs+'</p></article>'
def table(headers,rows):
 return '<div class="table-wrap" tabindex="0" role="region" aria-label="'+esc(headers[0]+' table')+'"><table><thead><tr>'+''.join('<th scope="col">'+esc(h)+'</th>' for h in headers)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+str(c)+'</td>' for c in r)+'</tr>' for r in rows)+'</tbody></table></div>'
parts=[]
stats=data['statistics']
parts.append('<section id="overview"><h2>The actual completion boundary</h2><div class="stats">'+''.join('<div><strong>'+str(v)+'</strong><span>'+esc(label)+'</span></div>' for v,label in [(72,'main drafts exist'),(len(reviewed_ids),'bounded main review checkpoints'),(6,'main reviews still pending'),(len(supplements),'supplement files'),(len(portraits),'portrait checkpoints'),(len(actions),'action register entries')])+'</div><div class="notice"><p><strong>Six pending main reviews are not the entire unfinished book.</strong> The other 66 chapters have bounded reviews; the book-wide original-publication, proof-dependency and final production audits remain open. Neither a file count nor an older PASS certifies an exhaustive scientist corpus.</p><p>This is a documentation snapshot, not another chapter-writing or review run. No subagents were launched and no chapter manuscript, register or navigation was changed by this audit.</p></div><h3>How to read the statuses</h3><ul><li><strong>Confirmed pending:</strong> supported by the latest direct audit or an actual current file/register check.</li><li><strong>Recorded open:</strong> a controlling task register names the work, but its exact closure must be reconciled with later reports.</li><li><strong>Evidence to reconcile:</strong> retained source passages may contain superseded findings or declared scope limits. They are not counted as newly confirmed defects.</li><li><strong>Scope limit:</strong> a finite model, conditional theorem or unresolved problem is not automatically a missing proof. Do not turn the book into a claim to solve the continuum mass gap, every nonperturbative theory or a conjecture that its original author did not prove.</li></ul><p>The user-approved scope is quantum physics from around 1900 onward: 31 core scientists, three relativity-support scientists and seven brief classical-background figures. The 205 candidate topics are seeds to reconcile, not 205 missing chapters or a completeness metric.</p></section>')
parts.append('<section id="actions"><h2>Action register</h2><p>Specific remaining work, preserving completed bounded results. Start with C61’s three analytic interfaces, the five blocked reader gates, then the broader source/dependency and integration work.</p><div class="filters"><label>Search work<input id="work-search" type="search" placeholder="Scientist, chapter, theorem, source…"></label><label>Area<select id="area-filter"><option value="">All areas</option>'+''.join('<option>'+esc(x)+'</option>' for x in sorted({a['area'] for a in actions}))+'</select></label><label>Category<select id="category-filter"><option value="">All categories</option>'+''.join('<option>'+esc(x)+'</option>' for x in sorted({a['category'] for a in actions}))+'</select></label><label>Priority<select id="priority-filter"><option value="">All priorities</option><option>P0</option><option>P1</option><option>P2</option></select></label><button id="reset" type="button">Reset</button></div><p id="work-count" role="status" aria-live="polite">'+str(len(actions))+' items</p><div class="work-grid">'+''.join(work_card(x) for x in actions)+'</div><p id="no-results" hidden>No work items match these filters.</p></section>')
parts.append('<section id="chapters"><h2>All 72 main chapters</h2><p>Every main chapter is listed. A current registered checkpoint is a bounded review, not final original-publication completeness. Hash matching below checks a register binding, not the mathematical correctness of every argument. The six new author versions intentionally retain pending acceptance.</p>'+table(['Chapter','Current reader','Review cycle / version binding','Saved presentation disposition','Source/corpus boundary'],[
 [esc(r['id']),href(r['path'],r['title']),esc(r['checkpoint'])+'<br><span class="muted">'+esc(r['binding'])+'</span>',esc(r['presentation']),esc(r['source_audit'])] for r in main])+'</section>')
parts.append('<section id="supplements"><h2>Supplements and mathematical bridges</h2><p>There are '+str(len(supplements))+' supplement manuscripts and '+str(len(registered))+' registered companion checkpoints. Separate report mentions are provided for unregistered successors; a hash appearing in a report is not, by itself, a PASS.</p>'+table(['Supplement','Registration / binding','Index','Exact current hash mentioned in reports'],[
 [href(r['path'],r['title']),esc(r['status'])+'<br><span class="muted">'+esc(r['binding'])+'</span>','Linked' if r['index_link'] else '<strong>Direct index link absent</strong>','<br>'.join(href(x) for x in r['exact_hash_mentions']) or 'No exact raw-hash mention found in top-level Markdown reviews; inspect scope/science-hash records'] for r in supplements])+
 '<h3>The twelve planned bridges</h3><p>A missing standalone bridge is a dependency-reconciliation obligation. It does not mean equivalent proofs are absent from the chapters. B01 also explicitly declares the advanced classical/mathematical baseline.</p>'+
 table(['Bridge','Current file / registered review','Planned or bounded scope','Used by'],[[esc(r['id']+' · '+r['title']),href(r['path']) if r['path'] else 'No standalone file at the planned/default path',esc(r['plan_status'])+'<br><span class="muted">'+esc(r['proof_scope'])+'</span>',esc(', '.join(r['used_by']))] for r in bridges])+'</section>')
parts.append('<section id="scientists"><h2>Every scientist’s contribution coverage</h2><p>The controlling inventory has '+str(len(inventory['scientists']))+' people and '+str(sum(len(s['topics']) for s in inventory['scientists']))+' candidate topics. Its seed statuses have not been fully reconciled with the authored book. The table preserves those statuses without relabeling already written material as missing.</p>')
for s in inventory['scientists']:
 role=s.get('coverage_role','Unspecified');scope_note='Full quantum-relevant reconciliation required.' if role=='quantum_core' else ('Support the declared relativity contributions; do not imply a full-career textbook.' if role=='relativity_support' else 'Brief historical background only; full classical oeuvre is outside the user’s focus.')
 parts.append('<details class="scientist"><summary>'+esc(s['name'])+' <span class="muted">· '+esc(role.replace('_',' '))+' · '+str(len(s['topics']))+' topic seeds</span></summary><p>'+esc(scope_note)+' Saved corpus status: '+esc(s.get('corpus_status','unspecified'))+'.</p>'+table(['Candidate contribution','Scope disposition','Saved proof / review state'],[[esc(t.get('candidate_title','')),esc(t.get('scope_disposition','')),esc(t.get('proof_status','')+' / '+t.get('review_status',''))] for t in s['topics']])+'</details>')
parts.append('<p class="sources">'+source('research/contribution-inventory.json')+' · '+source('research/corpus-audit.md')+'</p></section>')
parts.append('<section id="history"><h2>Life stories, relationships and documentary images</h2><p>The '+str(len(portraits))+' separate portrait checkpoints cover the core and supporting subjects; the seven classical portraits remain brief prologue material. Current portrait checks below reconcile the registry bytes only. Archive research, letter collation and full scholarly-biography reading remain source-specific obligations.</p>'+
 table(['Portrait','Registered bounded status','Version binding'],[[href(r['path'],r['id'].replace('_',' ')),esc(r['status']),esc(r['binding'])] for r in portraits])+
 '<h3>Documentary source limits</h3><p>Inspect the life-specific remaining ledgers in the full ledger register below. A legacy note saying “independent review pending” may be superseded by the current portrait register, while its uninspected letter/archive limitations can remain true. Public display, archival catalogue access and permission to reproduce an image are separate questions.</p>'+
 table(['Document','Recorded unresolved/provenance fields'],[[esc(x.get('document',x.get('id',''))),esc('; '.join(k+': '+str(v) for k,v in x.items() if any(w in k for w in ('discrep','limit','reuse','review','archive_record'))))] for x in images.get('images',[])])+
 '<p class="sources">'+source('research/life-stories.json')+' · '+source('production/reviewed-lives.json')+' · '+source('research/document-images.json')+' · '+source('research/relationship-atlas-audit.md')+'</p></section>')
parts.append('<section id="sources"><h2>Original-source inspection caveats</h2><p>'+str(len(source_gaps))+' reference records contain explicit inspection/access qualifications under the audit’s stated phrase rules. These are records, not unique works. Live source-note text is used where the target exists; saved index text is labeled otherwise. This is a source-collation backlog, not a declaration that every qualified source invalidates its chapter.</p><label class="wide-search">Search source caveats<input type="search" data-filter="#source-records .source-record" placeholder="Planck, Goldstone, original pages, abstract…"></label><div id="source-records">'+''.join('<details class="source-record"><summary>'+esc(x['chapter']+' · '+x['id'])+'</summary><p>'+esc(x['note'])+'</p><p class="sources">'+href(x['reference'],'Reader reference')+' · '+esc(x['source_type'])+' · '+esc(x['note_origin'])+'</p></details>' for x in source_gaps)+'</div></section>')
parts.append('<section id="integration"><h2>Navigation, bibliography and record reconciliation</h2><p>The latest navigation code review supersedes the earlier NOT READY verdict for the held successor; live synchronization still needs fresh inputs. This audit makes no navigation changes.</p>'+
 table(['Live static finding','Artifact','Additional context'],[[esc(x['issue']),href(x['document']),esc(str(x.get('expected',x.get('history_hub_link',''))))] for x in nav_findings])+
 '<h3>Saved bibliography notes versus live notes</h3><p>'+str(len(reference_deltas))+' notes differ after whitespace normalization. These may be newer source-reading updates or formatting/text changes; they require reconciliation, not automatic rollback. '+str(len(broken_refs))+' reference targets were absent under this check.</p>'+
 ''.join('<details><summary>'+esc(x['id'])+'</summary><h4>Indexed note</h4><p>'+esc(x['indexed_note'])+'</p><h4>Live note</h4><p>'+esc(x['live_note'])+'</p><p>'+href(x['reference'],'Current reference')+'</p></details>' for x in reference_deltas)+
 (table(['Record','Target','Finding'],[[esc(x['id']),esc(x['reference']),esc(x['reason'])] for x in broken_refs]) if broken_refs else '')+'</section>')
parts.append('<section id="ledgers"><h2>Every dedicated remaining-work ledger</h2><p>All '+str(len(remaining))+' current top-level files explicitly named as remaining-work ledgers are included in full. The readable register below extracts '+str(len(ledger_tasks))+' explicit task or limit records, including early and middle chapters. These are not all independently confirmed open tasks: some older review states are superseded, and some entries deliberately limit the proved model. The reconciled action register and current delivery overlays take precedence over an isolated old line.</p><label class="wide-search">Search remaining-ledger tasks<input type="search" data-filter="#ledger-task-records .ledger-task" placeholder="C17, Born, Kondo, original pages…"></label><div id="ledger-task-records">'+''.join('<details class="ledger-task"><summary>'+esc((x['id']+' · ' if x['id'] else '')+x['title'])+'</summary><p class="tags">'+esc(x['state'])+'</p><pre>'+esc(json.dumps(x['record'],ensure_ascii=False,indent=2) if not isinstance(x['record'],str) else x['record'])+'</pre>'+('<p><strong>Later delivery overlay:</strong> '+esc(x['delivery_overlay'].get('resolution','Selected delivery recorded'))+'</p>' if x['delivery_overlay'] else '')+'<p class="sources">'+source(x['source'],x['locator'])+'</p></details>' for x in ledger_tasks)+'</div><h3>Full source ledgers</h3>')
for r in remaining:
 text=json.dumps(r['content'],ensure_ascii=False,indent=2) if not isinstance(r['content'],str) else r['content']
 parts.append('<details class="ledger"><summary>'+esc(r['path'])+'</summary><p class="sources">'+source(r['path'])+'</p><pre>'+esc(text)+'</pre></details>')
parts.append('<h3>Explicit contribution-obligation register</h3><p>Delivered items remain visible here so older remaining ledgers can be interpreted correctly. “Whole original corpus closed: false” does not reopen a successfully reviewed selected proof.</p>'+
 ''.join('<details><summary>'+esc(x['id']+' · '+x.get('origin',''))+'</summary><pre>'+esc(json.dumps(x,ensure_ascii=False,indent=2))+'</pre></details>' for x in obligations['items'])+'</section>')
parts.append('<section id="evidence"><h2>Research and review evidence register</h2><p>'+str(len(evidence))+' passages in canonical top-level Markdown research/review files explicitly flag a pending item, access limitation, unproved extension or later reconciliation. They are retained to avoid silently losing work hidden outside the main task registers. <strong>This is not a count of open defects.</strong> Later paragraphs may supersede earlier findings, and a declared limit is not automatically a task to prove a stronger theorem.</p><label class="wide-search">Search all evidence passages<input type="search" data-filter="#evidence-records .evidence-record" placeholder="Any chapter, scientist, theorem or source…"></label><div id="evidence-records">'+''.join('<details class="evidence-record"><summary>'+esc(x['source'])+' · line '+str(x['line'])+'</summary><p>'+esc(x['text'])+'</p><p class="sources">'+source(x['source'],'line '+str(x['line']))+'</p></details>' for x in evidence)+'</div></section>')
parts.append('<section id="structured"><h2>Structured open-state evidence</h2><p>'+str(len(structured_evidence))+' records in other canonical source, claim, proof, equation, figure, plan or current-state JSON ledgers retain an explicit open/pending/uninspected/unverified state. These include older author checkpoints and biographical ledgers. They are preserved for completeness, <strong>not treated as independently confirmed current failures</strong>; later chapter or portrait reviews may supersede their review flags without closing their source-access limitations.</p><label class="wide-search">Search structured status records<input type="search" data-filter="#structured-records .structured-record" placeholder="Any chapter, record ID, source or review state…"></label><div id="structured-records">'+''.join('<details class="structured-record"><summary>'+esc(x['source']+' · '+x['pointer'])+'</summary><p class="tags">'+esc(x['state'])+'</p><pre>'+esc(json.dumps(x['scalar_record'],ensure_ascii=False,indent=2))+'</pre><p class="sources">'+source(x['source'],x['pointer'])+'</p></details>' for x in structured_evidence)+'</div></section>')
parts.append('<section id="provenance"><h2>Snapshot provenance and acceptance boundary</h2><p>Snapshot date: 10 December 2026. '+str(len(inputs))+' local inputs were read and hashed. Sources include every main/supplement reader as static text, current review registers, dedicated remaining ledgers, original-reference notes and canonical research/review prose. Download the complete structured audit: '+href('research/book-incomplete-work.json','Audit data')+'; exact input hashes: '+href('research/book-incomplete-work-inputs.json','Source manifest')+'.</p><p>This report does not replace independent scientific review, guarantee no undiscovered defect exists, or certify exhaustive original-paper coverage. It records the unfinished work found across the entire saved book, distinguishes current work from stale records, and preserves the source trail needed to close each item.</p><p class="sources">'+source('spec/book-spec.md')+' · '+source('spec/verification-protocol.md')+' · '+source('production/current-status.json')+'</p></section>')

CSS=r'''
:root{color-scheme:dark;--bg:#10151d;--panel:#192230;--line:#34465b;--text:#e8edf4;--muted:#aebed0;--accent:#a9d6f1;--gold:#e9c37f}*{box-sizing:border-box}html{scroll-behavior:smooth;scroll-padding-top:20px}body{margin:0;background:var(--bg);color:var(--text);font:17px/1.7 system-ui,-apple-system,"Segoe UI",sans-serif}main{max-width:1240px;margin:0 auto;padding:48px 28px 90px}h1{font-size:clamp(2rem,4.4vw,3.7rem);line-height:1.14;letter-spacing:-.035em;max-width:950px}h2{font-size:1.65rem;line-height:1.3;margin-top:60px;border-top:1px solid var(--line);padding-top:28px}h3{font-size:1.1rem;line-height:1.45}h4{font-size:.96rem}a{color:var(--accent);text-underline-offset:3px}p,li,td,th,summary{overflow-wrap:anywhere}.muted,.sources,.locator{color:var(--muted)}.sources{font-size:.82rem}.eyebrow{text-transform:uppercase;letter-spacing:.09em;font-size:.73rem;color:var(--gold)}.intro{max-width:950px;font-size:1.1rem}.notice{background:#242d37;border-left:4px solid var(--gold);padding:12px 22px;margin:26px 0}.stats{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}.stats div{background:var(--panel);border:1px solid var(--line);padding:18px}.stats strong{display:block;font-size:2rem;color:var(--gold)}.stats span{font-size:.87rem;color:var(--muted)}nav{display:flex;flex-wrap:wrap;gap:8px 20px;padding:18px 0;border-block:1px solid var(--line);font-size:.9rem}label{display:block;font-size:.82rem;color:var(--muted)}input,select,button{font:inherit;color:var(--text);background:#101923;border:1px solid #657b93;padding:10px 12px;border-radius:4px;max-width:100%}input,select{display:block;width:100%;margin-top:5px}button{cursor:pointer;align-self:end}button:hover{border-color:var(--gold)}:focus-visible{outline:3px solid var(--gold);outline-offset:3px}.filters{display:grid;grid-template-columns:2fr 1.2fr 1.4fr .8fr auto;gap:12px;align-items:end}.wide-search{max-width:750px;margin:22px 0}.work-grid{display:grid;grid-template-columns:1fr 1fr;gap:16px}.work-item{background:var(--panel);border:1px solid var(--line);border-radius:6px;padding:22px;min-width:0}.work-item h3{margin:8px 0 12px}.tags{font-size:.77rem;color:var(--gold)}details{border:1px solid var(--line);border-radius:4px;margin:12px 0;padding:13px 17px;min-width:0}summary{cursor:pointer;line-height:1.5;font-size:.94rem}details p{font-size:.92rem}details[open]>summary{margin-bottom:16px}.work-item details{background:#121c29}.table-wrap{overflow-x:auto;margin:20px 0;border:1px solid var(--line)}table{border-collapse:collapse;width:100%;font-size:.85rem;min-width:760px}th,td{text-align:left;vertical-align:top;border-bottom:1px solid var(--line);padding:13px 14px}th{background:var(--panel);color:var(--gold)}td:first-child{min-width:90px}pre{white-space:pre-wrap;overflow-wrap:anywhere;background:#111a26;padding:18px;font:13px/1.65 Consolas,monospace}footer{border-top:1px solid var(--line);margin-top:50px;color:var(--muted);font-size:.85rem}[hidden]{display:none!important}.print-controls{margin:18px 0;display:flex;gap:14px;flex-wrap:wrap}.print-controls p{margin:0;font-size:.8rem;color:var(--muted)}@media(max-width:800px){main{padding:30px 18px 65px}.filters{grid-template-columns:1fr 1fr}.filters label:first-child{grid-column:1/-1}.work-grid{grid-template-columns:1fr}.stats{grid-template-columns:repeat(2,1fr)}.work-item{padding:18px}h2{font-size:1.4rem}.table-wrap{max-width:100%}}
@media print{@page{size:A4;margin:14mm}html{scroll-behavior:auto}body{background:white;color:#111;font-size:10pt}main{padding:0;max-width:none}h1{font-size:25pt}h2{font-size:17pt;break-before:page;border-color:#aaa}h3,summary{break-after:avoid}a{color:#111}.filters,.wide-search,nav,.print-controls,#no-results{display:none}.work-grid{display:block}.work-item{background:white;border-color:#aaa;margin:14pt 0;break-inside:auto}.stats{grid-template-columns:repeat(3,1fr)}.stats div,.notice,th{background:white;border-color:#aaa}.stats strong,.stats span,.muted,.sources,.locator,.eyebrow,.tags,th{color:#222}details{border-color:#bbb}pre{background:white;font-size:8pt}.table-wrap{overflow:visible;border-color:#bbb}table{min-width:0;table-layout:fixed;font-size:8pt}th,td{padding:6pt;overflow-wrap:anywhere}.work-item details{background:white}footer{color:#333}}
'''
JS=r'''
const allWork=Array.from(document.querySelectorAll(".work-item"));
const ids=["work-search","area-filter","category-filter","priority-filter"];
function filterWork(){
 const q=document.getElementById(ids[0]).value.trim().toLowerCase();
 const area=document.getElementById(ids[1]).value;
 const cat=document.getElementById(ids[2]).value;
 const pri=document.getElementById(ids[3]).value;
 let n=0;
 allWork.forEach(function(el){const show=(!q||el.textContent.toLowerCase().includes(q))&&(!area||el.dataset.area===area)&&(!cat||el.dataset.category===cat)&&(!pri||el.dataset.priority===pri);el.hidden=!show;if(show)n++;});
 document.getElementById("work-count").textContent=n+" of "+allWork.length+" work items";
 document.getElementById("no-results").hidden=n!==0;
}
ids.forEach(function(id){document.getElementById(id).addEventListener("input",filterWork);});
document.getElementById("reset").addEventListener("click",function(){ids.forEach(function(id){document.getElementById(id).value="";});filterWork();});
document.querySelectorAll("input[data-filter]").forEach(function(input){input.addEventListener("input",function(){const q=input.value.trim().toLowerCase();document.querySelectorAll(input.dataset.filter).forEach(function(el){el.hidden=q&&!el.textContent.toLowerCase().includes(q);});});});
let printState=null;
window.addEventListener("beforeprint",function(){
 if(printState)return;
 printState={details:Array.from(document.querySelectorAll("details")).map(function(e){return[e,e.open];}),hidden:Array.from(document.querySelectorAll("[hidden],#no-results")).map(function(e){return[e,e.hidden];})};
 printState.details.forEach(function(pair){pair[0].open=true;});
 printState.hidden.forEach(function(p){p[0].hidden=false;});
 document.getElementById("no-results").hidden=true;
});
window.addEventListener("afterprint",function(){if(!printState)return;printState.details.forEach(function(p){p[0].open=p[1];});printState.hidden.forEach(function(p){p[0].hidden=p[1];});printState=null;});
document.getElementById("print-report").addEventListener("click",function(){window.print();});
'''
page='<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Unfinished work · Quantum Physics textbook</title><style>'+CSS+'</style></head><body><main><header><p class="eyebrow">Whole-book completion audit · 10 December 2026</p><h1>What remains unfinished</h1><p class="intro">A source-linked record of the scientific, historical, documentary, review and production work still required across the entire quantum-physics textbook.</p><nav aria-label="Report sections">'+''.join(href('#'+a,b) for a,b in [('overview','Overview'),('actions','Action register'),('chapters','72 chapters'),('supplements','Supplements & bridges'),('scientists','All scientists'),('history','History & archives'),('sources','Source caveats'),('integration','Integration'),('ledgers','Remaining ledgers'),('evidence','Evidence'),('provenance','Provenance')])+'</nav><div class="print-controls"><button id="print-report" type="button">Print complete report</button>'+href('research/book-incomplete-work.json','Download audit data')+' · '+href('index.html','Book index')+'<p>Printing expands all evidence and restores your disclosure states afterward. The complete evidence appendix is intentionally long.</p></div></header>'+''.join(parts)+'<footer>Recorded evidence, not a claim that the book is complete. Existing chapter-specific reader restrictions remain in force.</footer></main><script>'+JS+'</script></body></html>'
page=page.replace('<a href="#provenance">','<a href="#structured">Status ledgers</a><a href="#provenance">',1)
page=page.replace('</style>','@media print{#work-count{display:none}}</style>',1)
(B/'incomplete-work.html').write_text(page,encoding='utf-8')
(B/'research/book-incomplete-work.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
(B/'research/book-incomplete-work-inputs.json').write_text(json.dumps({'date':'2026-12-10','inputs':inputs},indent=2)+'\n',encoding='utf-8')
print(json.dumps(stats,indent=2))
print('Wrote book/incomplete-work.html; input files were not modified.')
