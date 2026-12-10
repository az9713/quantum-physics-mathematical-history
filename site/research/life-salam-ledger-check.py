"""Build and validate Abdus Salam portrait ledgers from its cited HTML claims."""
from __future__ import annotations
import hashlib, json, re
from html import unescape
from pathlib import Path

ROOT = Path(r"workspace")
HTML = ROOT / "book/lives/salam.html"
OUT = ROOT / "book/research"
raw = HTML.read_text(encoding="utf-8")
plain = lambda s: re.sub(r"\s+", " ", unescape(re.sub(r"<[^>]+>", " ", s))).strip()
refs = {}
for m in re.finditer(r'<li\s+id="(s-[^"]+)"[^>]*>(.*?)</li>', raw, re.S):
    sid, body = m.groups()
    strong = re.search(r"<strong>(.*?)</strong>", body, re.S)
    title = plain(strong.group(1)) if strong else sid
    refs[sid] = {"id":sid,"title":title,"urls":re.findall(r'<a\s+href="(https?://[^"#]+)',body),"entry_text":plain(body)}
claims=[]
for m in re.finditer(r'<p\s+id="(LS\d+)"([^>]*)>(.*?)</p>',raw,re.S):
    cid,attrs,body=m.groups()
    ev=re.search(r'data-evidence="([^"]+)"',attrs)
    claims.append({"id":cid,"evidence_class":ev.group(1) if ev else "unspecified","claim_text":plain(body),"sources":sorted(set(re.findall(r'href="#(s-[^"]+)"',body)))})
limits={
 "s-kibble":"Full scholarly memoir text read; visually inspected local page images including printed pp. 388–390 and 399–400. The PDF is a digital representation of the 1998 Royal Society memoir; it is a colleague's retrospective, and Kibble identifies family/collaborators as information sources. P. 388 states that Salam's first paper appeared at age 17; p. 400 lists ref. (1) as the 1943 paper A problem of Ramanujam.",
 "s-ictp-essay":"Printed pp. 29–30 read in the complete edited 2004 book. Editor says drawn from multiple interviews and sentences mostly Salam's; not one verbatim interview.",
 "s-salam-lecture":"Official Nobel lecture read in full as a first-person scientific/historical retrospective, not diary or neutral attribution record.",
 "s-weinberg-1967":"Original APS three-page PDF visually inspected in cross-comparison; its 1967 publication must be distinguished from Salam's 1967 lecture and 1968 proceedings paper. No local scan acquired.",
 "s-salam-ward-1959":"Bibliographic metadata only; original paper pages not acquired for this portrait.",
 "s-salam-ward-1964":"Bibliographic metadata only; original paper pages not acquired for this portrait.",
 "s-salam-1968":"Proceedings citation metadata only; original pages not obtained.",
 "s-early-paper":"Citation details found through Kibble; original paper not separately obtained.",
 "s-scalar":"APS metadata/abstract read; original page scan not obtained.",
 "s-thesis":"EThOS catalogue record only; no thesis full text inspected.",
 "s-nobel-award":"Official prize rationale and award metadata; not exhaustive priority history.",
 "s-royalsociety":"Authority and career catalogue record only; no associated archival file opened.",
 "s-archive":"Finding aid only; no boxes or files consulted.",
 "s-odnb":"Entry metadata/abstract only; complete subscription entry not read.",
 "s-second-amendment":"National Assembly Gazette scan read; reported as state legal classification, not as theological judgment.",
 "s-english-heritage":"Later institutional biography read; not contemporary evidence.",
 "s-ictp-history":"Institutional history read; institutional interpretation is not substituted for Salam's stated motives.",
 "s-twas":"Institutional history for founding and first-presidency facts.",
 "s-banquet":"Address text reproduced by Ahmadiyya Muslim Community; original sound recording or printed programme not independently inspected.",
 "s-wz":"Later CERN institutional account of discovery; experimental collaboration context.",
 "s-photo":"Commons file page identifies an extracted crop from a larger National Archives image and CC BY-SA 3.0 Netherlands terms. This 1520x1872 crop was visually inspected and used without further alteration; it is not the uncropped archive frame."
}
sources=[{**v,"access_limit":limits.get(k,"See entry for precise access description; no broader claim of full source access.")} for k,v in refs.items()]
events=[
 {"date":"1926-01-29","event":"Born; Salam's own edited retrospective names Jhang while Kibble and ODNB name Santokdas. No birth register was inspected.","sources":["s-ictp-essay","s-kibble","s-odnb"]},
 {"date":"c.1940","event":"Won scholarship to Government College, Lahore, aged fourteen; chronology comes from later accounts.","sources":["s-kibble","s-ictp-essay"]},
 {"date":"1943","event":"Kibble identifies Salam's first paper as 'A problem of Ramanujam,' The Mathematics Student XI, 1–2; original journal issue not inspected.","sources":["s-kibble","s-early-paper"]},
 {"date":"1946–1949","event":"Studied mathematics and experimental physics at Cambridge; graduated 1949.","sources":["s-kibble","s-ictp-essay"]},
 {"date":"1949","event":"Married Amtul Hafeez Begum; returned to Cambridge alone after six weeks because scholarship would not support a wife, according to Kibble.","sources":["s-kibble"]},
 {"date":"1950–1952","event":"Won Smith's Prize and completed doctoral thesis on field theory; prize/thesis sequence attributed to Kibble.","sources":["s-kibble","s-thesis"]},
 {"date":"1951","event":"Returned to Pakistan to teach at Government College and Punjab University; he later described weak research access and isolation.","sources":["s-kibble","s-ictp-essay"]},
 {"date":"1953–1954","event":"Anti-Ahmadi violence and warnings were part of the setting for his January 1954 return to Cambridge; do not reduce move to one cause.","sources":["s-kibble"]},
 {"date":"1957 / 1960","event":"Joined Imperial as Professor of Applied Mathematics, then Professor of Theoretical Physics.","sources":["s-kibble","s-royalsociety"]},
 {"date":"1964","event":"International Centre for Theoretical Physics opened in Trieste, following work with Paulo Budinich and institutional support.","sources":["s-kibble","s-ictp-essay","s-ictp-history"]},
 {"date":"autumn 1967","event":"Gave a postgraduate course on weak/electromagnetic interactions at Imperial, as separately described in Salam's Nobel lecture.","sources":["s-salam-lecture"]},
 {"date":"early 1968","event":"Contributed an account at the Eighth Nobel Symposium, later published in its 1968 proceedings; the available record does not establish this as a written version of the 1967 Imperial course.","sources":["s-salam-lecture","s-salam-1968"]},
 {"date":"1974","event":"Pakistan adopted Second Amendment; Royal Society catalogue lists Salam's scientific-adviser resignation in 1974 but supplies no reason.","sources":["s-second-amendment","s-royalsociety"]},
 {"date":"1979","event":"Shared Nobel Prize with Glashow and Weinberg; award rationale cited contributions to unified weak/electromagnetic interaction and neutral current prediction.","sources":["s-nobel-award","s-salam-lecture"]},
 {"date":"1983","event":"Third World Academy of Sciences founded in Trieste, with Salam as founding president.","sources":["s-twas","s-kibble"]},
 {"date":"mid-1980s–1996","event":"Kibble reports progressive supranuclear palsy and Salam's later work/travel; he died in Oxford in 1996 and was buried in Rabwah.","sources":["s-kibble","s-english-heritage"]}
]
relationships=[
 {"from":"Abdus Salam","to":"Choudhary Muhammad Hussain","kind":"parent-child","direction":"father; teacher/education official","sources":["s-kibble","s-ictp-essay"],"basis":"Kibble memoir and Salam's edited retrospective."},
 {"from":"Abdus Salam","to":"Amtul Hafeez Begum","kind":"spouses","direction":"married in 1949; four children reported by Kibble","sources":["s-kibble"],"basis":"Colleague-authored memoir; family details attributed to it."},
 {"from":"Abdus Salam","to":"Louise Johnson","kind":"spouses and scientific colleagues","direction":"married in London in 1968; molecular biophysicist","sources":["s-kibble","s-english-heritage"],"basis":"Kibble and later English Heritage account; no private correspondence consulted."},
 {"from":"Abdus Salam","to":"six children","kind":"parent-child","direction":"four with Amtul Hafeez Begum, two with Louise Johnson","sources":["s-kibble","s-english-heritage"],"basis":"Family structure supported by scholarly memoir and later institutional account; no private records used."},
 {"from":"Abdus Salam","to":"Nicholas Kemmer","kind":"mentor","direction":"directed him toward theoretical field-theory problems","sources":["s-kibble"],"basis":"Kibble's memoir."},
 {"from":"Abdus Salam","to":"Paul Matthews","kind":"collaborator/colleague","direction":"research collaborators, Cambridge and later Imperial group","sources":["s-kibble","s-scalar"],"basis":"Scholarly memoir and publication record; only cited paper metadata inspected."},
 {"from":"Abdus Salam","to":"John C. Ward","kind":"coauthor/collaborator","direction":"coauthored work on electromagnetic and weak interactions","sources":["s-salam-ward-1959","s-salam-ward-1964","s-kibble"],"basis":"Byline metadata and Kibble; no friendship/mentorship inferred from coauthorship."},
 {"from":"Abdus Salam","to":"Paulo Budinich","kind":"institution-building collaborator","direction":"worked together on the creation of ICTP","sources":["s-kibble","s-ictp-history"],"basis":"Institutional and colleague history; no undocumented private relationship claimed."},
 {"from":"Abdus Salam","to":"Tom W. B. Kibble","kind":"colleague and biographer","direction":"Kibble joined Salam's Imperial group and wrote later memoir","sources":["s-kibble"],"basis":"Kibble's own account."},
 {"from":"Abdus Salam","to":"Sheldon Glashow and Steven Weinberg","kind":"independent and convergent electroweak contributors","direction":"shared 1979 Nobel award; no single joint paper implied","sources":["s-nobel-award","s-salam-lecture","s-weinberg-1967"],"basis":"Official award, participant retrospective, and Weinberg article bibliographic/page-scan evidence."}
]
image={"id":"s-photo","local_path":"book/research/life-salam-portrait.jpg","sha256":"12b997074c6a372dc0411ee672b4389ed8dc7c8a7d3e78140d4ee455bd202338","creator":"Bart Molendijk / Anefo","work":"Abdus Salam at an event in Amsterdam, 30 May 1987","archive":"Dutch National Archives, 2.24.01.05, item 933-9976","representation":"Commons-extracted crop from larger National Archives photograph; 1520x1872","license":"CC BY-SA 3.0 Netherlands","altered":False,"inspection":"Local extracted crop visually inspected and used without further alteration; Commons/Dutch archive provenance and license checked."}
for name,obj in [("source-ledger",{"portrait":"Abdus Salam","sources":sources}),("claim-ledger",{"portrait":"Abdus Salam","claims":claims}),("event-ledger",{"portrait":"Abdus Salam","events":events}),("relationship-ledger",{"portrait":"Abdus Salam","edges":relationships}),("image-ledger",{"portrait":"Abdus Salam","images":[image]})]:
 (OUT/f"life-salam-{name}.json").write_text(json.dumps(obj,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
source_ids={x["id"] for x in sources}; html_ids={c["id"] for c in claims}; unknown={s for c in claims for s in c["sources"]}|{s for e in events for s in e["sources"]}|{s for e in relationships for s in e["sources"]}; unknown-=source_ids
anchors=set(re.findall(r'\bid="([^"]+)"',raw)); fragments=set(re.findall(r'href="#([^"]+)"',raw)); broken_fragments=sorted(fragments-anchors)
local=[]
for href in re.findall(r'\b(?:href|src)="([^"]+)"',raw):
 if href.startswith(("https://","http://","#","data:")):continue
 p=(HTML.parent/href.split("#")[0]).resolve();local.append({"href":href,"exists":p.exists()})
actual=hashlib.sha256((ROOT/image["local_path"]).read_bytes()).hexdigest()
result={"html_sha256":hashlib.sha256(HTML.read_bytes()).hexdigest(),"html_claim_count":len(html_ids),"claims":len(claims),"source_count":len(sources),"events":len(events),"relationship_edges":len(relationships),"unknown_source_ids":sorted(unknown),"broken_fragments":broken_fragments,"local_targets":local,"image_hash_expected":image["sha256"],"image_hash_actual":actual,"pass":len(html_ids)==len(claims) and not unknown and not broken_fragments and all(x["exists"] for x in local) and actual==image["sha256"]}
(OUT/"life-salam-static-check.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
print(json.dumps(result,indent=2))
