import hashlib
import json
import re
from pathlib import Path
from html.parser import HTMLParser

ROOT = Path(r"workspace")
HTML_PATH = ROOT / "book" / "lives" / "carl_anderson.html"
RESEARCH = ROOT / "book" / "research"
html = HTML_PATH.read_text(encoding="utf-8-sig")

class LinksAndIds(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.hrefs = [], []
    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if "id" in d: self.ids.append(d["id"])
        if tag == "a" and "href" in d: self.hrefs.append(d["href"])

parser = LinksAndIds()
parser.feed(html)
ids = set(parser.ids)
duplicates = sorted({x for x in parser.ids if parser.ids.count(x) > 1})
claims = json.loads((RESEARCH / "life-anderson-claim-ledger.json").read_text(encoding="utf-8-sig"))
events = json.loads((RESEARCH / "life-anderson-event-ledger.json").read_text(encoding="utf-8-sig"))
relations = json.loads((RESEARCH / "life-anderson-relationship-ledger.json").read_text(encoding="utf-8-sig"))
sources = json.loads((RESEARCH / "life-anderson-source-ledger.json").read_text(encoding="utf-8-sig"))
claim_ids = {c["id"] for c in claims["claims"]}
narrative_ids = {x for x in ids if re.fullmatch(r"LCA\d+", x)}
source_ids = {s["id"] for s in sources["sources"]}
broken, bad_claims, bad_events, bad_relations = [], [], [], []
for href in parser.hrefs:
    if href.startswith(("http://", "https://", "mailto:")): continue
    file_part, _, fragment = href.partition("#")
    target = (HTML_PATH.parent / file_part).resolve() if file_part else HTML_PATH
    if not target.exists():
        broken.append(href)
    elif fragment:
        target_text = target.read_text(encoding="utf-8-sig")
        if not re.search(r'\bid="' + re.escape(fragment) + r'"', target_text):
            broken.append(href)
for c in claims["claims"]:
    if c["id"] not in narrative_ids or any(s not in source_ids for s in c["source_ids"]):
        bad_claims.append(c["id"])
for e in events["events"]:
    if any(c not in claim_ids for c in e["claim_ids"]) or any(s not in source_ids for s in e["source_ids"]):
        bad_events.append(e["id"])
for r in relations["relationships"]:
    if any(s not in source_ids for s in r["source_ids"]):
        bad_relations.append(r["id"])
result = {
    "html_sha256": hashlib.sha256(HTML_PATH.read_bytes()).hexdigest(),
    "words_approx": len(re.findall(r"\b[\w’'-]+\b", re.sub(r"<[^>]+>", " ", html))),
    "narrative_claim_paragraphs": len(narrative_ids),
    "claim_ledger_entries": len(claim_ids),
    "events": len(events["events"]),
    "relationships": len(relations["relationships"]),
    "sources": len(source_ids),
    "html_ids": len(parser.ids),
    "links": len(parser.hrefs),
    "duplicate_ids": duplicates,
    "broken_local_files_or_fragments": broken,
    "claims_with_missing_ids_or_sources": bad_claims,
    "events_with_missing_claims_or_sources": bad_events,
    "relationships_with_missing_sources": bad_relations,
    "no_embedded_images": "<img" not in html.lower(),
}
(RESEARCH / "life-anderson-static-check.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
print(json.dumps(result, indent=2))
