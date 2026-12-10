"""Build and validate the Weinberg portrait's claim/event/relationship/source ledgers."""
from __future__ import annotations
import hashlib, json, re
from html import unescape
from pathlib import Path

ROOT = Path(r"workspace")
HTML = ROOT / "book/lives/weinberg.html"
OUT = ROOT / "book/research"
raw = HTML.read_text(encoding="utf-8")
plain = lambda s: re.sub(r"\s+", " ", unescape(re.sub(r"<[^>]+>", " ", s))).strip()
refs = {}
for m in re.finditer(r'<li\s+id="(s-[^"]+)"[^>]*>(.*?)</li>', raw, re.S):
    sid, body = m.groups()
    title = plain(re.search(r"<strong>(.*?)</strong>", body, re.S).group(1)) if re.search(r"<strong>(.*?)</strong>", body, re.S) else sid
    urls = re.findall(r'<a\s+href="(https?://[^"#]+)', body)
    refs[sid] = {"id": sid, "title": title, "urls": urls, "entry_text": plain(body)}
claims = []
for m in re.finditer(r'<p\s+id="(SW\d+)"([^>]*)>(.*?)</p>', raw, re.S):
    cid, attrs, body = m.groups()
    claims.append({"id": cid, "evidence_class": (re.search(r'data-evidence="([^"]+)"', attrs) or [None, "unspecified"])[1], "claim_text": plain(body), "sources": sorted(set(re.findall(r'href="#(s-[^"]+)"', body)))})
source_limits = {
  "s-nobel-bio":"First-person Nobel autobiography; contemporaneous as a 1979 prize text but short and self-selected.",
  "s-weinberg-lecture":"First-person scientific retrospective; read in full; does not expose private conversations or unpublished drafts.",
  "s-weinberg-1967":"Original APS three-page scan visually inspected through the publisher PDF. No local scan acquired: direct download gave an anti-bot challenge and CERN mirror attempt 401.",
  "s-nobel-award":"Official prize record; award rationale, not complete priority history.",
  "s-aps":"Later APS institutional obituary; retrospective biographical claims attributed as such.",
  "s-aps-pt":"Later colleague memorial; the student anecdote is Raizen's report of his former student's experience.",
  "s-aip-oral":"Finding-aid record only; audio and transcript not accessed.",
  "s-hrc":"Finding aid only; no collection folders or born-digital files consulted.",
  "s-cern-interview":"Retrospective interview in issue PDF; relevant passage read.",
  "s-cern-wz":"Later institutional account of experimental discovery.",
  "s-ut-obit":"Institutional obituary; later source.",
  "s-cup-memoir":"Publisher metadata, chapter descriptions and accessible previews only; complete posthumous book not read.",
  "s-physics-history":"First-person published essay; read in the Academy-hosted PDF.",
  "s-first-three":"Book bibliographic record only; cited for publication/existence, not life-event evidence.",
  "s-public-essay":"First-person published essay; text read; positions attributed to public writing.",
  "s-photo":"Commons file provenance and license inspected; local original JPEG visually inspected; CC BY 4.0, unaltered."
}
sources = [{**v, "access_limit": source_limits.get(k, "See the source entry and cited passage; no broader inference claimed.")} for k,v in refs.items()]
events = [
 {"date":"1933-05-03","event":"Born in New York City to Frederick and Eva Weinberg.","sources":["s-nobel-bio","s-aps"]},
 {"date":"1954","event":"Graduated from Cornell and married Louise Goldwasser.","sources":["s-nobel-bio","s-aps"]},
 {"date":"1955","event":"Graduate year in Copenhagen; began physics research with help from David Frisch and Gunnar Källén.","sources":["s-nobel-bio"]},
 {"date":"1957","event":"Received Princeton PhD under Sam Treiman; began career after appointments at Columbia and Berkeley.","sources":["s-nobel-bio","s-aps"]},
 {"date":"1961–1962","event":"Began active astrophysics interest and wrote on cosmic neutrinos, by his retrospective chronology.","sources":["s-nobel-bio"]},
 {"date":"1967-10-17 / 1967-11-20","event":"“A Model of Leptons” received and published; receipt date and article scope inspected on original scan.","sources":["s-weinberg-1967"]},
 {"date":"1971","event":"Completed Gravitation and Cosmology, according to his Nobel autobiography.","sources":["s-nobel-bio"]},
 {"date":"1977","event":"Published The First Three Minutes.","sources":["s-nobel-bio","s-first-three"]},
 {"date":"1979","event":"Shared Nobel Prize with Abdus Salam and Sheldon Glashow.","sources":["s-nobel-award","s-weinberg-lecture"]},
 {"date":"1982","event":"Moved to University of Texas at Austin.","sources":["s-nobel-bio","s-ut-obit"]},
 {"date":"2021-07-23","event":"Died in Austin, aged 88.","sources":["s-ut-obit","s-aps"]}
]
relationships = [
 {"from":"Steven Weinberg","to":"Frederick Weinberg","kind":"parent-child","direction":"father of Steven","sources":["s-nobel-bio","s-aps"],"basis":"Nobel autobiography and obituary; no private family correspondence used."},
 {"from":"Steven Weinberg","to":"Eva Weinberg","kind":"parent-child","direction":"mother of Steven","sources":["s-nobel-bio","s-aps"],"basis":"Nobel autobiography and obituary."},
 {"from":"Steven Weinberg","to":"Louise Goldwasser Weinberg","kind":"spouses","direction":"married in 1954; both pursued academic careers","sources":["s-nobel-bio","s-aps","s-cern-interview"],"basis":"First-person retrospective and later public accounts."},
 {"from":"Steven Weinberg","to":"Elizabeth Weinberg","kind":"parent-child","direction":"daughter, born in Berkeley in 1963","sources":["s-nobel-bio","s-ut-obit"],"basis":"First-person autobiography and UT obituary."},
 {"from":"Steven Weinberg","to":"Sheldon Glashow","kind":"schoolmates-and-independent-scientific-contributors","direction":"met at Bronx Science; later independent electroweak work","sources":["s-aps","s-weinberg-lecture","s-nobel-award"],"basis":"Sources support school relationship and distinct scientific contributions; no joint authorship claimed."},
 {"from":"Steven Weinberg","to":"Sam Treiman","kind":"doctoral-advisor","direction":"Princeton PhD adviser","sources":["s-nobel-bio","s-aps"],"basis":"Autobiography and obituary."},
 {"from":"Steven Weinberg","to":"David Frisch","kind":"research-mentor/colleague","direction":"helped him begin research in Copenhagen","sources":["s-nobel-bio"],"basis":"Weinberg's retrospective statement."},
 {"from":"Steven Weinberg","to":"Gunnar Källén","kind":"research-mentor/colleague","direction":"helped him begin research in Copenhagen","sources":["s-nobel-bio"],"basis":"Weinberg's retrospective statement."},
 {"from":"Steven Weinberg","to":"Abdus Salam and Sheldon Glashow","kind":"shared-award-and-field-history","direction":"shared 1979 Nobel award for contributions to unified weak/electromagnetic theory","sources":["s-nobel-award","s-weinberg-lecture"],"basis":"Award record and participant lecture; no claim of a single joint project."},
 {"from":"Steven Weinberg","to":"Mark G. Raizen","kind":"colleague/student recollection","direction":"Raizen published a memorial account and relayed a former student's story","sources":["s-aps-pt"],"basis":"Raizen's memorial, not direct testimony from the student or Weinberg."}
]
image = {"id":"s-photo","local_path":"book/research/life-weinberg-portrait.jpg","sha256":"32696d6dfc4d1d7c94bf525e0288c19a2e0b901044aaaddc71467dfc1d1eb9d8","creator":"Larry D. Moore","work":"Steven Weinberg at the Texas Book Festival, 16 October 2010","license":"CC BY 4.0","altered":False,"inspection":"Local image visually inspected; attribution, date, source and license checked on Commons file page."}
for name, obj in [("source-ledger",{"portrait":"Steven Weinberg","sources":sources}), ("claim-ledger",{"portrait":"Steven Weinberg","claims":claims}), ("event-ledger",{"portrait":"Steven Weinberg","events":events}), ("relationship-ledger",{"portrait":"Steven Weinberg","edges":relationships}), ("image-ledger",{"portrait":"Steven Weinberg","images":[image]})]:
    (OUT/f"life-weinberg-{name}.json").write_text(json.dumps(obj,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
source_ids={x["id"] for x in sources}; html_claim_ids={x["id"] for x in claims}; broken=[]; local=[]
anchors=set(re.findall(r'\bid="([^"]+)"',raw)); fragments=set(re.findall(r'href="#([^"]+)"',raw)); broken=sorted(fragments-anchors)
for href in re.findall(r'\b(?:href|src)="([^"]+)"',raw):
    if href.startswith(("https://","http://","#","data:")): continue
    p=(HTML.parent/href.split("#")[0]).resolve(); local.append({"href":href,"exists":p.exists()})
photo=ROOT/image["local_path"]
hash_actual=hashlib.sha256(photo.read_bytes()).hexdigest()
all_claim_sources={s for c in claims for s in c["sources"]}
all_edge_sources={s for e in relationships for s in e["sources"]}
all_event_sources={s for e in events for s in e["sources"]}
result={"html_sha256":hashlib.sha256(HTML.read_bytes()).hexdigest(),"html_claim_count":len(html_claim_ids),"claims":len(claims),"source_count":len(sources),"events":len(events),"relationship_edges":len(relationships),"unknown_citations":sorted((all_claim_sources|all_event_sources|all_edge_sources)-source_ids),"broken_fragments":broken,"local_targets":local,"image_hash_expected":image["sha256"],"image_hash_actual":hash_actual,"pass":len(html_claim_ids)==len(claims) and not broken and not ((all_claim_sources|all_event_sources|all_edge_sources)-source_ids) and all(x["exists"] for x in local) and hash_actual==image["sha256"]}
(OUT/"life-weinberg-static-check.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
print(json.dumps(result,indent=2))
