import hashlib,json,re
from pathlib import Path
from html.parser import HTMLParser
R=Path(r"workspace"); H=R/"book/lives/nambu.html"; O=R/"book/research"; txt=H.read_text(encoding="utf-8-sig")
class P(HTMLParser):
 def __init__(self):super().__init__();self.ids=[];self.href=[];self.c=[];self.s=[];self.cur=None;self.src=None
 def handle_starttag(self,t,aa):
  a=dict(aa)
  if a.get('id'):self.ids.append(a['id'])
  if t=='a' and a.get('href'):self.href.append(a['href'])
  if t=='p' and re.fullmatch(r'LN\d+',a.get('id','')):self.cur={'id':a['id'],'source_ids':[]}
  if t=='li' and re.fullmatch(r's-[a-z0-9-]+',a.get('id','')):self.src={'id':a['id']}
  if t=='a' and self.cur is not None and a.get('href','').startswith('#s-'):self.cur['source_ids'].append(a['href'][1:])
 def handle_endtag(self,t):
  if t=='p' and self.cur is not None:self.c.append(self.cur);self.cur=None
  if t=='li' and self.src is not None:self.s.append(self.src);self.src=None
p=P();p.feed(txt);dups=sorted({x for x in p.ids if p.ids.count(x)>1});broken=[]
for h in p.href:
 if h.startswith('#'):
  if h[1:] not in p.ids:broken.append(h)
  continue
 elif h.startswith(('http:','https:','mailto:','data:')):continue
 else:
  path,_,frag=h.partition('#');target=(H.parent/path).resolve()
  if not target.exists():broken.append(h)
  elif frag and (not target.is_file() or frag not in set(re.findall(r'\bid=["\']([^"\']+)',target.read_text(encoding='utf-8-sig',errors='ignore')))):broken.append(h)
claims=json.loads((O/'life-nambu-claim-ledger.json').read_text(encoding='utf-8'))['claims']; sources=json.loads((O/'life-nambu-source-ledger.json').read_text(encoding='utf-8'))['sources']; events=json.loads((O/'life-nambu-event-ledger.json').read_text(encoding='utf-8'))['events']; rels=json.loads((O/'life-nambu-relationship-ledger.json').read_text(encoding='utf-8'))['relationships']; sids={x['id'] for x in sources}; cids={x['id'] for x in claims}
res={'html_sha256':hashlib.sha256(H.read_bytes()).hexdigest(),'narrative_claims':len(p.c),'claim_entries':len(claims),'sources':len(sources),'events':len(events),'relationships':len(rels),'ids':len(p.ids),'links':len(p.href),'duplicate_ids':dups,'broken_local_links_or_fragments':broken,'claims_without_live_source_anchors':[c['id'] for c in p.c if not c['source_ids'] or not set(c['source_ids'])<=sids],'claim_ledger_missing_claims':[c['id'] for c in p.c if c['id'] not in cids],'events_with_missing_refs':[e['id'] for e in events if not set(e['claim_ids'])<=cids or not set(e['source_ids'])<=sids],'relationships_with_missing_sources':[r['id'] for r in rels if not set(r['source_ids'])<=sids],'sources_without_html_anchor':[s['id'] for s in sources if s['id'] not in p.ids],'embedded_images':len(re.findall(r'<img\b',txt,re.I))}
(O/'life-nambu-static-check.json').write_text(json.dumps(res,indent=2)+'\n',encoding='utf-8');print(json.dumps(res,indent=2))
