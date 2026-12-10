import hashlib
import json
import re
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(r"workspace")
HTML_PATH = ROOT / "book" / "lives" / "lee.html"
OUT = ROOT / "book" / "research"
html = HTML_PATH.read_text(encoding="utf-8-sig")

class Parser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.hrefs, self.claims, self.sources = [], [], [], []
        self.current_claim = None
        self.current_source = None
        self.capture_text = None
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.ids.append(a["id"])
        if tag == "a" and "href" in a:
            self.hrefs.append(a["href"])
        if tag == "p" and a.get("id", "").startswith("LL") and re.fullmatch(r"LL\d+", a["id"]):
            self.current_claim = {"id": a["id"], "evidence_type": a.get("data-evidence", ""), "text": "", "source_ids": []}
        if tag == "li" and a.get("id", "").startswith("s-"):
            self.current_source = {"id": a["id"], "text": "", "url": ""}
        if tag == "a" and self.current_source is not None and not self.current_source["url"]:
            if a.get("href", "").startswith("http"):
                self.current_source["url"] = a["href"]
    def handle_data(self, data):
        if self.current_claim is not None:
            self.current_claim["text"] += data
        if self.current_source is not None:
            self.current_source["text"] += data
    def handle_endtag(self, tag):
        if tag == "p" and self.current_claim is not None:
            self.claims.append(self.current_claim)
            self.current_claim = None
        if tag == "li" and self.current_source is not None:
            self.sources.append(self.current_source)
            self.current_source = None

p = Parser()
p.feed(html)
for claim in p.claims:
    for sid in re.findall(r'href="#(s-[a-z0-9-]+)"', re.search(r'<p\b[^>]*id="' + claim["id"] + r'".*?</p>', html, re.S).group(0)):
        if sid not in claim["source_ids"]:
            claim["source_ids"].append(sid)

type_map = {
    "s-ias-profile": "contemporaneous institutional profile and publication list",
    "s-ias-file": "digitized institutional file containing typed copies/transcriptions of correspondence",
    "s-ias-memorial": "institutional memorial and archival source guide",
    "s-aip-zuckerman": "oral-history catalog metadata; transcript not read",
    "s-aip-guide": "oral-history finding-aid summary; transcript unavailable online",
    "s-wang": "scholarly biographical reference entry",
    "s-nature": "retrospective scholarly obituary",
    "s-guardian": "retrospective newspaper obituary",
    "s-columbia": "institutional memorial and career record",
    "s-newyorker": "near-contemporary journalistic profile",
    "s-adler": "institutional retrospective quoting participant memoirs",
    "s-wang-chengzhi": "scholarly article; abstract read, full text inaccessible",
    "s-nobel-lecture": "participant's contemporary public lecture",
    "s-nobel": "award record; biography page inaccessible",
    "s-lindau": "institutional research profile",
    "s-network": "family-linked university library genealogy/exhibition page",
    "s-sjtu-bio": "curated institutional biography",
    "s-cuspea": "institutional program history",
    "s-wang-cuspea": "scholarly policy-history article",
    "s-bnl-1997": "contemporary laboratory bulletin",
    "s-riken": "institutional retrospective",
    "s-ihep": "institutional death notice",
    "s-pas": "institutional scientific biography and selected publication list",
}
source_records = []
for s in p.sources:
    text = re.sub(r"\s+", " ", s["text"]).strip()
    supports = [c["id"] for c in p.claims if s["id"] in c["source_ids"]]
    source_records.append({
        "id": s["id"],
        "type": type_map.get(s["id"], "source described in manuscript apparatus"),
        "citation_and_access_limit": text,
        "url": s["url"],
        "read_status": "See the source-specific access and inspection statement in the cited manuscript entry.",
        "supports": supports,
    })

events = [
    ("LLE01", "1926-11-24 or 1926-11-25", "Born in Shanghai; sources disagree by one day on the birth date.", ["LL01"], ["s-network", "s-lindau", "s-wang"]),
    ("LLE02", "1937 onward", "Japanese invasion disrupted Lee's schooling; later wartime moves are summarized inconsistently.", ["LL03", "LL04"], ["s-aip-guide", "s-nature", "s-sjtu-bio"]),
    ("LLE03", "1943-1945", "Studied at National Chekiang/Zhejiang University and later National Southwest Associated University; exact transfer sequence varies in short sources.", ["LL04", "LL05"], ["s-lindau", "s-sjtu-bio", "s-aip-guide"]),
    ("LLE04", "1945-12", "AIP guide summary refers to student killings during strikes in Kunming; Lee's participation or eyewitness status is not established.", ["LL06"], ["s-aip-guide"]),
    ("LLE05", "1946", "Received government fellowship and entered University of Chicago without a standard completed bachelor's credential, according to later summaries.", ["LL07", "LL08"], ["s-ias-profile", "s-lindau", "s-guardian"]),
    ("LLE06", "1948", "Fermi selected Lee as doctoral student; formal start date and selection date are distinct claims.", ["LL08"], ["s-nature", "s-lindau"]),
    ("LLE07", "1949", "Published early research with Robert Rosenbluth and Chen Ning Yang on weak-interaction processes.", ["LL10"], ["s-lindau", "s-wang"]),
    ("LLE08", "1950", "Completed Chicago PhD on hydrogen content of white dwarfs; worked at Yerkes with Chandrasekhar.", ["LL09", "LL11"], ["s-ias-profile", "s-ias-memorial", "s-lindau"]),
    ("LLE09", "1950-1951", "Held research/lecturing appointments including Berkeley after Yerkes.", ["LL11", "LL12"], ["s-ias-profile", "s-lindau"]),
    ("LLE10", "1951-1953", "IAS member; collaboration with Yang included statistical mechanics and phase-transition work.", ["LL12", "LL13"], ["s-ias-profile", "s-adler"]),
    ("LLE11", "1950-06", "Married Hui-Chun Chin; sources identify two sons born in 1952 and 1956.", ["LL29", "LL30"], ["s-network", "s-ias-profile", "s-guardian"]),
    ("LLE12", "1953", "Joined Columbia as assistant professor.", ["LL14"], ["s-columbia", "s-ias-profile"]),
    ("LLE13", "1954", "Published early simplified renormalizable field-theory model later known as Lee model.", ["LL15"], ["s-pas", "s-ias-profile"]),
    ("LLE14", "1956", "Became Columbia full professor; worked with Yang on weak-interaction parity question.", ["LL14", "LL16", "LL17", "LL18"], ["s-columbia", "s-ias-profile", "s-newyorker"]),
    ("LLE15", "1956-1957", "Wu and collaborators performed decisive experiments; Lee and Yang received the 1957 Physics Nobel Prize.", ["LL19", "LL20", "LL21", "LL22"], ["s-nobel-lecture", "s-nobel", "s-columbia", "s-newyorker"]),
    ("LLE16", "1957-1958", "Returned to IAS as a member; later received IAS faculty appointment in 1960.", ["LL12"], ["s-ias-profile", "s-ias-memorial"]),
    ("LLE17", "1962", "Lee resigned his IAS position citing personal and unusual circumstances; Oppenheimer's copy refers to unnamed trouble affecting two friends.", ["LL23", "LL24"], ["s-ias-file"]),
    ("LLE18", "1962 onward", "Lee and Yang's collaboration broke down; later sources discuss credit friction, but private causes remain unsettled here.", ["LL25", "LL26", "LL27"], ["s-adler", "s-wang", "s-wang-chengzhi", "s-ias-file"]),
    ("LLE19", "1960-1962", "Served as IAS faculty and later remained at Columbia, continuing theoretical research across several areas.", ["LL12", "LL28", "LL31"], ["s-ias-profile", "s-ias-memorial", "s-columbia", "s-pas"]),
    ("LLE20", "1979-1989 (program period; formal start cited as 1981)", "Organized CUSPEA, a route for Chinese physics graduates to pursue North American doctoral studies; 915 students recorded by Lee Library.", ["LL32", "LL33", "LL34"], ["s-cuspea", "s-wang-cuspea", "s-ias-memorial"]),
    ("LLE21", "1989", "IAS memorial identifies Lee's later letter to Stanley Deser on education exchange after Tiananmen; letter itself not inspected.", ["LL35"], ["s-ias-memorial"]),
    ("LLE22", "1997-2003", "Founding director of RIKEN-BNL Research Center; program included RHIC-related research and training.", ["LL36"], ["s-bnl-1997", "s-riken", "s-columbia"]),
    ("LLE23", "2011-2012", "Retired from Columbia in 2011; 2012 gardening remark survives via later obituary attribution.", ["LL38"], ["s-columbia", "s-guardian"]),
    ("LLE24", "1996", "Hui-Chun Chin died; later CURE educational endowment was named in memory of her.", ["LL30"], ["s-network", "s-sjtu-bio"]),
    ("LLE25", "2024-08-04", "Died aged 97 at home in San Francisco.", ["LL39"], ["s-ias-memorial", "s-ihep", "s-columbia"]),
]
event_records = [dict(id=i, date=d, event=t, claim_ids=c, source_ids=s) for i,d,t,c,s in events]

relationships = [
    ("LLR01", "Tsing-Kong Lee and Ming-Chang Chang; siblings", "kinship", "Family-linked institutional genealogy; no civil or private family archive inspected.", ["s-network", "s-sjtu-bio"]),
    ("LLR02", "Hui-Chun Chin; James and Stephen Lee", "spouse and children", "Marriage, children and dates in curated family chronology and 1958 IAS profile; no household papers read.", ["s-network", "s-ias-profile", "s-guardian"]),
    ("LLR03", "Shu Xingbei and Wang Ganchang", "teachers", "Institutional Lee Library account; no student transcript or correspondence examined.", ["s-network"]),
    ("LLR04", "Wu Ta-you and Ye Qisun", "teachers and recommenders", "Institutional biography and oral-history guide summary; guide is not transcript.", ["s-aip-guide", "s-sjtu-bio"]),
    ("LLR05", "Enrico Fermi", "doctoral adviser and teacher", "1958 IAS profile and later biographies place Lee under Fermi; private correspondence not inspected.", ["s-ias-profile", "s-lindau", "s-nature"]),
    ("LLR06", "Subrahmanyan Chandrasekhar", "scientific colleague and professional advocate", "IAS memorial transcribes a recommendation excerpt; original document not separately viewed.", ["s-ias-memorial"]),
    ("LLR07", "Chen Ning Yang", "friend, coauthor and later estranged collaborator", "Coauthored publication record; 1962 profile; Lee/Oppenheimer letter copies; later memoir citations through Adler and secondary synthesis. No private motive or priority judgment.", ["s-newyorker", "s-ias-file", "s-adler", "s-wang", "s-wang-chengzhi"]),
    ("LLR08", "J. Robert Oppenheimer", "IAS director, mentor and correspondent", "IAS faculty file contains digital copies/transcriptions of 1962 letters; one response refers to trouble without naming participants.", ["s-ias-profile", "s-ias-file", "s-ias-memorial"]),
    ("LLR09", "Chien-Shiung Wu and NBS Low Temperature Group", "colleagues and experimental testers", "Lee's Nobel lecture and near-contemporary account distinguish theoretical proposal from experimental implementation.", ["s-nobel-lecture", "s-newyorker"]),
    ("LLR10", "Columbia, IAS, Brookhaven and RIKEN", "employers and institutions", "Appointment records and institutional histories; organizational links do not establish private relationships.", ["s-ias-profile", "s-columbia", "s-bnl-1997", "s-riken"]),
]
relation_records = [dict(id=i, subject=s, relationship_type=t, evidence_and_limit=e, source_ids=src) for i,s,t,e,src in relationships]

claim_obj = {"subject": "Tsung-Dao Lee", "created": "2026-12-09", "claims": p.claims}
source_obj = {"subject": "Tsung-Dao Lee (1926-2024)", "created": "2026-12-09", "sources": source_records}
event_obj = {"subject": "Tsung-Dao Lee", "events": event_records}
relation_obj = {"subject": "Tsung-Dao Lee", "relationships": relation_records}
(OUT / "life-lee-claim-ledger.json").write_text(json.dumps(claim_obj, indent=2, ensure_ascii=False), encoding="utf-8")
(OUT / "life-lee-source-ledger.json").write_text(json.dumps(source_obj, indent=2, ensure_ascii=False), encoding="utf-8")
(OUT / "life-lee-event-ledger.json").write_text(json.dumps(event_obj, indent=2, ensure_ascii=False), encoding="utf-8")
(OUT / "life-lee-relationship-ledger.json").write_text(json.dumps(relation_obj, indent=2, ensure_ascii=False), encoding="utf-8")

class LocalLinks(HTMLParser):
    def __init__(self): super().__init__(); self.ids=[]; self.hrefs=[]
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        if "id" in a: self.ids.append(a["id"])
        if tag=="a" and "href" in a: self.hrefs.append(a["href"])
lp=LocalLinks(); lp.feed(html)
idset=set(lp.ids)
duplicates=sorted({x for x in lp.ids if lp.ids.count(x)>1})
sourceids={x["id"] for x in source_records}
claimids={x["id"] for x in p.claims}
broken=[]
for href in lp.hrefs:
    if href.startswith(("http://", "https://", "mailto:")): continue
    f,_,frag=href.partition("#")
    dest=(HTML_PATH.parent/f).resolve() if f else HTML_PATH
    if not dest.exists(): broken.append(href)
    elif frag and not re.search(r'\bid="'+re.escape(frag)+r'"',dest.read_text(encoding="utf-8-sig")): broken.append(href)
bad_claims=[c["id"] for c in p.claims if not c["source_ids"] or any(s not in sourceids for s in c["source_ids"])]
bad_events=[e["id"] for e in event_records if any(c not in claimids for c in e["claim_ids"]) or any(s not in sourceids for s in e["source_ids"])]
bad_relations=[r["id"] for r in relation_records if any(s not in sourceids for s in r["source_ids"])]
summary={"html_sha256":hashlib.sha256(HTML_PATH.read_bytes()).hexdigest(),"words_approx":len(re.findall(r"\b[\w’'-]+\b",re.sub(r"<[^>]+>"," ",html))),"narrative_claim_paragraphs":len(p.claims),"claim_ledger_entries":len(p.claims),"events":len(event_records),"relationships":len(relation_records),"sources":len(source_records),"html_ids":len(lp.ids),"links":len(lp.hrefs),"duplicate_ids":duplicates,"broken_local_files_or_fragments":broken,"claims_without_sources_or_missing_source_ids":bad_claims,"events_with_missing_claims_or_sources":bad_events,"relationships_with_missing_sources":bad_relations,"embedded_images":len(re.findall(r"<img\b",html,re.I))}
(OUT/"life-lee-static-check.json").write_text(json.dumps(summary,indent=2),encoding="utf-8")
print(json.dumps(summary,indent=2))
