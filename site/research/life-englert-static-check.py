import hashlib, json, re
from pathlib import Path

ROOT = Path(r"workspace")
HTML = ROOT / "book" / "lives" / "englert.html"
RESEARCH = ROOT / "book" / "research"
text = HTML.read_text(encoding="utf-8")
sources = json.loads((RESEARCH/"life-englert-source-ledger.json").read_text(encoding="utf-8"))
claims = json.loads((RESEARCH/"life-englert-claim-ledger.json").read_text(encoding="utf-8"))
events = json.loads((RESEARCH/"life-englert-event-ledger.json").read_text(encoding="utf-8"))
relationships = json.loads((RESEARCH/"life-englert-relationship-ledger.json").read_text(encoding="utf-8"))
images = json.loads((RESEARCH/"life-englert-image-ledger.json").read_text(encoding="utf-8"))
source_ids = {s["id"] for s in sources["sources"]}
claim_ids = {c["id"] for c in claims["claims"]}
paragraph_ids = set(re.findall(r'<p\s+id="(LE\d+)"', text))
source_anchors = set(re.findall(r'<li\s+id="(s-[^"]+)"', text))
citations = set(re.findall(r'href="#(s-[^"]+)"', text))
broken_citations = sorted(citations-source_anchors)
unledgered_claims = sorted(paragraph_ids-claim_ids)
missing_claim_paragraphs = sorted(claim_ids-paragraph_ids)
unknown_sources = sorted({sid for c in claims["claims"] for sid in c["sources"]}-source_ids)
unknown_event_sources = sorted({sid for e in events["events"] for sid in e["sources"]}-source_ids)
unknown_relationship_sources = sorted({sid for e in relationships["edges"] for sid in e["source_ids"]}-source_ids)
local_targets=[]
for attr, href in re.findall(r'\b(href|src)="([^"]+)"',text):
    if href.startswith(("http:","https:","mailto:","#","data:")):
        continue
    target=(HTML.parent/href.split("#",1)[0]).resolve()
    local_targets.append({attr:href,"exists":target.exists()})
local_source_files=[]
for source in sources["sources"]:
    if source.get("local_file"):
        path=ROOT/source["local_file"]
        local_source_files.append({"source_id":source["id"],"path":source["local_file"],"exists":path.exists()})
image=images["images"][0]
image_path=ROOT/image["local_path"]
image_hash=hashlib.sha256(image_path.read_bytes()).hexdigest()
result={
  "html_sha256":hashlib.sha256(HTML.read_bytes()).hexdigest(),
  "html_claim_paragraphs":len(paragraph_ids),"ledger_claims":len(claim_ids),
  "claim_coverage":{"unledgered_html_claims":unledgered_claims,"missing_claim_paragraphs":missing_claim_paragraphs},
  "broken_source_citations":broken_citations,
  "unknown_source_ids":{"claims":unknown_sources,"events":unknown_event_sources,"relationships":unknown_relationship_sources},
  "events":len(events["events"]),"relationship_edges":len(relationships["edges"]),
  "local_targets":local_targets,
  "local_source_files":local_source_files,
  "photo":{"expected_sha256":image["sha256"],"actual_sha256":image_hash,"hash_matches":image_hash.lower()==image["sha256"].lower(),"exists":image_path.exists()},
  "pass":not (broken_citations or unledgered_claims or missing_claim_paragraphs or unknown_sources or unknown_event_sources or unknown_relationship_sources or not all(x["exists"] for x in local_targets) or not all(x["exists"] for x in local_source_files) or image_hash.lower()!=image["sha256"].lower())
}
(RESEARCH/"life-englert-static-check.json").write_text(json.dumps(result,indent=2),encoding="utf-8")
print(json.dumps(result,indent=2))

