import hashlib, json, re
from html.parser import HTMLParser
from pathlib import Path

ROOT=Path(r"workspace")
HTML=ROOT/"book"/"lives"/"mills.html"
OUT=ROOT/"book"/"research"
text=HTML.read_text(encoding="utf-8-sig")

class P(HTMLParser):
    def __init__(self):
        super().__init__(); self.ids=[]; self.hrefs=[]; self.claims=[]; self.sources=[]
        self.claim=None; self.source=None
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if a.get("id"): self.ids.append(a["id"])
        if tag=="a" and a.get("href"): self.hrefs.append(a["href"])
        if tag=="p" and re.fullmatch(r"LM\d+",a.get("id","")):
            self.claim={"id":a["id"],"source_ids":[]}
        if tag=="li" and re.fullmatch(r"s-[a-z0-9-]+",a.get("id","")):
            self.source={"id":a["id"],"url":None}
        if tag=="a" and self.claim is not None and a.get("href","").startswith("#s-"):
            self.claim["source_ids"].append(a["href"][1:])
        if tag=="a" and self.source is not None and a.get("href","").startswith("http") and self.source["url"] is None:
            self.source["url"]=a["href"]
    def handle_endtag(self,tag):
        if tag=="p" and self.claim is not None: self.claims.append(self.claim); self.claim=None
        if tag=="li" and self.source is not None: self.sources.append(self.source); self.source=None
p=P(); p.feed(text)
dups=sorted({x for x in p.ids if p.ids.count(x)>1})
broken=[]
for h in p.hrefs:
    if h.startswith("#"):
        if h[1:] not in p.ids: broken.append(h)
    elif h.startswith("http:") or h.startswith("https:") or h.startswith("mailto:"):
        continue
    else:
        path,_,frag=h.partition("#")
        target=(HTML.parent/path).resolve()
        if not target.exists(): broken.append(h)
        elif frag and frag not in target.read_text(encoding="utf-8-sig",errors="ignore"):
            broken.append(h+" (fragment string absent; check in browser)")
claims=json.loads((OUT/"life-mills-claim-ledger.json").read_text(encoding="utf-8"))["claims"]
sources=json.loads((OUT/"life-mills-source-ledger.json").read_text(encoding="utf-8"))["sources"]
events=json.loads((OUT/"life-mills-event-ledger.json").read_text(encoding="utf-8"))["events"]
rels=json.loads((OUT/"life-mills-relationship-ledger.json").read_text(encoding="utf-8"))["relationships"]
source_ids={x["id"] for x in sources}; claim_ids={x["id"] for x in claims}
missing_claim_sources=[x["id"] for x in claims if not x["source_ids"] or not set(x["source_ids"])<=source_ids]
missing_event_refs=[x["id"] for x in events if not set(x["claim_ids"])<=claim_ids or not set(x["source_ids"])<=source_ids]
missing_relationship_sources=[x["id"] for x in rels if not set(x["source_ids"])<=source_ids]
result={"html_sha256":hashlib.sha256(HTML.read_bytes()).hexdigest(),"narrative_claims":len(p.claims),"claim_ledger_entries":len(claims),"events":len(events),"relationships":len(rels),"sources":len(sources),"html_ids":len(p.ids),"html_links":len(p.hrefs),"duplicate_ids":dups,"broken_local_links_or_fragments":broken,"claims_with_missing_source_ids":missing_claim_sources,"events_with_missing_claims_or_sources":missing_event_refs,"relationships_with_missing_sources":missing_relationship_sources,"embedded_images":len(re.findall(r"<img\b",text,re.I))}
(OUT/"life-mills-static-check.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
print(json.dumps(result,indent=2))
