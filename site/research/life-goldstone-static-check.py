import hashlib,json,re
from pathlib import Path
ROOT=Path(r"workspace")
HTML=ROOT/"book"/"lives"/"goldstone.html"; OUT=ROOT/"book"/"research"; text=HTML.read_text(encoding="utf-8-sig")
from html.parser import HTMLParser
class P(HTMLParser):
 def __init__(self): super().__init__(); self.ids=[]; self.hrefs=[]; self.claims=[]; self.sources=[]; self.claim=None; self.source=None
 def handle_starttag(self,t,attrs):
  a=dict(attrs)
  if a.get("id"): self.ids.append(a["id"])
  if t=="a" and a.get("href"): self.hrefs.append(a["href"])
  if t=="p" and re.fullmatch(r"LG\d+",a.get("id","")): self.claim={"id":a["id"],"source_ids":[]}
  if t=="li" and re.fullmatch(r"s-[a-z0-9-]+",a.get("id","")): self.source={"id":a["id"],"url":None}
  if t=="a" and self.claim is not None and a.get("href","").startswith("#s-"): self.claim["source_ids"].append(a["href"][1:])
  if t=="a" and self.source is not None and a.get("href","").startswith("http") and self.source["url"] is None: self.source["url"]=a["href"]
 def handle_endtag(self,t):
  if t=="p" and self.claim is not None: self.claims.append(self.claim); self.claim=None
  if t=="li" and self.source is not None: self.sources.append(self.source); self.source=None
p=P(); p.feed(text); dup=sorted({i for i in p.ids if p.ids.count(i)>1}); broken=[]
for h in p.hrefs:
 if h.startswith("#"):
  if h[1:] not in p.ids: broken.append(h)
 elif h.startswith(("http:","https:","mailto:")): continue
 else:
  path,_,frag=h.partition("#"); target=(HTML.parent/path).resolve()
  if not target.exists(): broken.append(h)
  elif frag:
   target_text=target.read_text(encoding="utf-8-sig",errors="ignore"); ids=set(re.findall(r'\bid=["\']([^"\']+)',target_text))
   if frag not in ids: broken.append(h)
claims=json.loads((OUT/"life-goldstone-claim-ledger.json").read_text(encoding="utf-8"))["claims"]
sources=json.loads((OUT/"life-goldstone-source-ledger.json").read_text(encoding="utf-8"))["sources"]
events=json.loads((OUT/"life-goldstone-event-ledger.json").read_text(encoding="utf-8"))["events"]
rels=json.loads((OUT/"life-goldstone-relationship-ledger.json").read_text(encoding="utf-8"))["relationships"]
source_ids={x["id"] for x in sources}; claim_ids={x["id"] for x in claims}
res={"html_sha256":hashlib.sha256(HTML.read_bytes()).hexdigest(),"narrative_claims":len(p.claims),"claim_ledger_entries":len(claims),"events":len(events),"relationships":len(rels),"sources":len(sources),"html_ids":len(p.ids),"html_links":len(p.hrefs),"duplicate_ids":dup,"broken_local_links_or_fragments":broken,"narrative_claims_missing_sources":[c["id"] for c in p.claims if not c["source_ids"] or not set(c["source_ids"])<=source_ids],"claims_without_live_source_anchors":[c["id"] for c in p.claims if c["id"] not in {x["id"] for x in claims} or not set(c["source_ids"])<=source_ids],"events_with_missing_refs":[e["id"] for e in events if not set(e["claim_ids"])<=claim_ids or not set(e["source_ids"])<=source_ids],"relationships_with_missing_sources":[r["id"] for r in rels if not set(r["source_ids"])<=source_ids],"sources_without_html_anchor":[s["id"] for s in sources if s["id"] not in p.ids],"embedded_images":len(re.findall(r"<img\b",text,re.I))}
(OUT/"life-goldstone-static-check.json").write_text(json.dumps(res,indent=2)+"\n",encoding="utf-8"); print(json.dumps(res,indent=2))
