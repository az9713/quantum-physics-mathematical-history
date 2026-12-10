from __future__ import annotations
from pathlib import Path
import hashlib,json,re
from html.parser import HTMLParser
BOOK=Path(__file__).resolve().parents[1];CH=BOOK/'chapters';M=BOOK/'research'/'chapter-navigation-manifest.json';A=BOOK/'research'/'chapter-navigation-audit.json';P=BOOK/'research'/'chapter-navigation-sync-proposal.json';SN=BOOK/'research'/'chapter-navigation-snapshots'
m=json.loads(M.read_text(encoding='utf-8'));a=json.loads(A.read_text(encoding='utf-8'));prop=json.loads(P.read_text(encoding='utf-8'));sha=lambda b:hashlib.sha256(b).hexdigest()
fr=re.compile(r'ch(?P<n>\d{2})(?:-s(?P<s>\d{2}))?\.html\Z')
class Links(HTMLParser):
 def __init__(self):super().__init__(convert_charrefs=True);self.links=[]
 def handle_starttag(self,t,attrs):
  if t=='a':self.links.append(dict(attrs))
class Titles(HTMLParser):
 def __init__(self):super().__init__(convert_charrefs=True);self.n=None;self.buf=[];self.found={}
 def handle_starttag(self,t,attrs):
  if t=='a':
   q=re.fullmatch(r'chapters/ch(\d{2})\.html',dict(attrs).get('href',''))
   if q:self.n=int(q.group(1));self.buf=[]
 def handle_data(self,d):
  if self.n is not None:self.buf.append(d)
 def handle_endtag(self,t):
  if t=='a' and self.n is not None:
   x=' '.join(''.join(self.buf).split());q=re.match(r'^(?:Chapter\s+)?(\d+)\s*[·.:–—-]\s*(.+)$',x)
   if q and int(q.group(1))==self.n:self.found[self.n]=q.group(2)
   self.n=None;self.buf=[]
def strip_variants(data,blocks):
 out=data;variants={}
 for k in ('head','top','bottom'):
  t=blocks[k].encode('utf-8');assert b'\r' not in t
  forms={'LF':t,'CRLF':t.replace(b'\n',b'\r\n')};counts={name:out.count(v) for name,v in forms.items()}
  assert sum(counts.values())==1,(k,'unknown/duplicate template',counts)
  name=next(n for n,c in counts.items() if c==1);out=out.replace(forms[name],b'',1);variants[k]=name
 assert not any(x in out for k in ('head','top','bottom') for x in (f'<!-- CHAPTER-NAV:{k}:BEGIN -->'.encode(),f'<!-- CHAPTER-NAV:{k}:END -->'.encode()))
 return out,variants
rows=m['rows'];pr=prop['rows'];assert len(rows)==92 and len(pr)==93 and m['main_count']==72 and m['supplement_count']==20
assert prop['status'].startswith('PROPOSAL ONLY') and 'apply not implemented' in prop['status']
assert prop['applied_manifest_sha256']==sha(M.read_bytes())
assert a['status']=='APPLIED AND BYTE-VERIFIED' and a['count']==92
current_index_sha=sha((BOOK/'index.html').read_bytes())
assert m['history_target_exists']
idx=BOOK/'index.html';t=Titles();t.feed(idx.read_text(encoding='utf-8-sig'));assert set(t.found)==set(range(1,73))
l=Links();l.feed(idx.read_text(encoding='utf-8-sig'));hrefs={x.get('href') for x in l.links}
main_index={h for h in hrefs if re.fullmatch(r'chapters/ch\d{2}\.html',h or '')};supp_index={h for h in hrefs if re.fullmatch(r'chapters/ch\d{2}-s\d{2}\.html',h or '')}
all_supp={f'chapters/{r["file"]}' for r in rows if r['kind']=='supplement'};assert len(main_index)==72 and supp_index==all_supp and len(supp_index)==20
byfile={x['file']:x for x in rows};propby={x['file']:x for x in pr};assert set(byfile)<set(propby)
files=set(byfile)
bychapter={n:sorted(int(q.group('s')) for x in files if (q:=fr.fullmatch(x)) and int(q.group('n'))==n and q.group('s')) for n in range(1,73)}
variants_seen={};snapshot_equal=[];science_changed=[]
for name,r in byfile.items():
 p=CH/name;raw=p.read_bytes();q=propby[name]
 assert sha(raw)==q['current_sha256'],(name,'sync-proposal current hash')
 assert q['file']==name,(name,'proposal row')
 stripped,variants=strip_variants(raw,r['blocks']);variants_seen[name]=variants
 assert sha(stripped)==q['science_sha256'],(name,'science hash vs proposal')
 original=(SN/(r['pre_sha256']+'.bin')).read_bytes();assert sha(original)==r['pre_sha256'] and len(original)==r['pre_bytes']
 if stripped==original:snapshot_equal.append(name)
 else:science_changed.append((name,sha(stripped),r['pre_sha256']))
 # Preserve exact live bytes when the approved navigation template is unchanged;
 # otherwise independently reconstruct the proposed canonical LF candidate.
 if q['unchanged']:
  assert q['blocks']==r['blocks'] and sha(raw)==q['current_sha256']
  cand=raw
 else:
  ops=[]
  for pat,k,mode in [(re.compile(br'</head\s*>',re.I),'head','before'),(re.compile(br'<main(?:\s[^>]*)?>',re.I),'top','after'),(re.compile(br'</main\s*>',re.I),'bottom','before')]:
   ms=list(pat.finditer(stripped));assert len(ms)==1,(name,k,'insertion anchor')
   z=ms[0];ops.append((z.start() if mode=='before' else z.end(),q['blocks'][k].encode('utf8')))
  cand=stripped
  for at,b in sorted(ops,reverse=True):cand=cand[:at]+b+cand[at:]
 assert sha(cand)==q['candidate_sha256'],(name,'proposal candidate hash')
 assert q['unchanged']==(cand==raw),(name,'unchanged flag')
 # Check ordering and local targets in current live navigation (only EOL normalization may differ).
 current_blocks={}
 for k in ('top','bottom'):
  expected=r['blocks'][k].encode('utf8'); forms=[expected,expected.replace(b'\n',b'\r\n')]
  found=[b for b in forms if b in raw];assert len(found)==1,(name,k,'block in live html')
  current_blocks[k]=found[0].decode('utf8')
  x=Links();x.feed(current_blocks[k]);
  if k=='top':top=x.links
  else:bottom=x.links
 assert [x.get('href') for x in top]==[x.get('href') for x in bottom],(name,'top/bottom paths')
 assert sum(x.get('rel')=='prev' for x in top)==sum(x.get('rel')=='next' for x in top)==1
 targets={x.get('href') for x in top};n=r['chapter'];s=r['supplement']
 for h in targets:
  target=idx if h=='../index.html' else (BOOK/'history.html' if h=='../history.html' else CH/h)
  assert target.is_file(),(name,h)
 prev=next(x['href'] for x in top if x.get('rel')=='prev');nxt=next(x['href'] for x in top if x.get('rel')=='next')
 if s is None:
  assert prev==(f'ch{n-1:02d}.html' if n>1 else '../index.html')
  assert nxt==(f'ch{n+1:02d}.html' if n<72 else '../index.html')
  children={x['href'] for x in top if re.fullmatch(r'ch\d{2}-s\d{2}\.html',x.get('href',''))}
  assert children=={f'ch{n:02d}-s{i:02d}.html' for i in bychapter[n]},(name,'child set')
 else:
  group=bychapter[n];ix=group.index(s)
  assert prev==(f'ch{n:02d}-s{group[ix-1]:02d}.html' if ix else f'ch{n:02d}.html')
  assert nxt==(f'ch{n:02d}-s{group[ix+1]:02d}.html' if ix+1<len(group) else (f'ch{n+1:02d}.html' if n<72 else '../index.html'))
  assert f'ch{n:02d}.html' in targets
# A newly added supplement is intentionally proposal-only until an authorized apply.
new_rows=[q for q in pr if q['file'] not in byfile]
assert len(new_rows)==1 and new_rows[0]['file']=='ch70-s02.html'
q=new_rows[0];raw=(CH/q['file']).read_bytes();assert q['new_file'] and not q['nav_eol_variants']
new_live_sha=sha(raw);new_nav_markers=any(marker in raw for k in ('head','top','bottom') for marker in (f'<!-- CHAPTER-NAV:{k}:BEGIN -->'.encode(),f'<!-- CHAPTER-NAV:{k}:END -->'.encode()))
new_science_matches_proposal=(new_live_sha==q['science_sha256']==q['current_sha256'])
if not new_nav_markers and new_science_matches_proposal:
 ops=[]
 for pat,k,mode in [(re.compile(br'</head\s*>',re.I),'head','before'),(re.compile(br'<main(?:\s[^>]*)?>',re.I),'top','after'),(re.compile(br'</main\s*>',re.I),'bottom','before')]:
  ms=list(pat.finditer(raw));assert len(ms)==1,(q['file'],k)
  z=ms[0];ops.append((z.start() if mode=='before' else z.end(),q['blocks'][k].encode('utf8')))
 cand=raw
 for at,b in sorted(ops,reverse=True):cand=cand[:at]+b+cand[at:]
 assert sha(cand)==q['candidate_sha256'] and cand!=raw
new_index_link=f'chapters/{q["file"]}' in supp_index
# Confirm provenance keeps the injection-time CSS hash and separately records the print-only successor.
css_now=sha((BOOK/'chapter-navigation.css').read_bytes())
assert a.get('css_sha256')==m['css_sha256'] and a.get('css_successor_sha256')==css_now
res={'applied_manifest_sha256':sha(M.read_bytes()),'applied_audit_sha256':sha(A.read_bytes()),'sync_proposal_sha256':sha(P.read_bytes()),'applied_index_sha256':m['index_sha256'],'proposal_index_sha256':prop['index_sha256'],'current_index_sha256':current_index_sha,'proposal_index_matches_current':prop['index_sha256']==current_index_sha,'history_sha256':sha((BOOK/'history.html').read_bytes()),'current_css_sha256':css_now,'current_css_matches_audit_successor':True,'canonical_main_count':72,'current_index_supplement_count':len(supp_index),'applied_navigation_count':92,'proposal_count':93,'new_supplement_pending_apply':q['file'],'new_supplement_live_sha256':new_live_sha,'new_supplement_matches_proposal':new_science_matches_proposal,'new_supplement_has_unmanifested_nav_markers':new_nav_markers,'new_supplement_index_link_present':new_index_link,'all_92_applied_raw_hashes_match_sync_proposal':True,'all_live_nav_blocks_match_applied_templates_with_lf_or_crlf':True,'all_nav_links_and_order_valid_for_applied_files':True,'all_20_applied_supplements_indexed':True,'science_matches_original_snapshot_count':len(snapshot_equal),'science_changed_since_apply':science_changed,'proposal_unchanged_count':prop['unchanged_count'],'proposal_apply_implemented':False,'restricted_chapter_rendering_performed':False}
(BOOK/'reviews'/'navigation-history-luna-static.json').write_text(json.dumps(res,indent=2,ensure_ascii=False)+'\n',encoding='utf-8');print(json.dumps(res,indent=2,ensure_ascii=False))
