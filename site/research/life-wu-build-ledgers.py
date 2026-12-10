import json, re
from datetime import date
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(r"workspace")
HTML = ROOT / "book" / "lives" / "wu.html"
OUT = ROOT / "book" / "research"
html = HTML.read_text(encoding="utf-8-sig")

class Extract(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.links, self.claims, self.sources = [], [], [], []
        self.claim = None
        self.source = None
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get("id"):
            self.ids.append(a["id"])
        if tag == "a" and a.get("href"):
            self.links.append(a["href"])
        if tag == "p" and re.fullmatch(r"LW\d+", a.get("id", "")):
            self.claim = {"id": a["id"], "evidence_type": a.get("data-evidence", ""), "text": "", "source_ids": []}
        if tag == "li" and re.fullmatch(r"s-[a-z0-9-]+", a.get("id", "")):
            self.source = {"id": a["id"], "text": "", "url": ""}
        if tag == "a" and self.source is not None and not self.source["url"] and a.get("href", "").startswith("http"):
            self.source["url"] = a["href"]
        if tag == "a" and self.claim is not None and a.get("href", "").startswith("#s-"):
            sid = a["href"][1:]
            if sid not in self.claim["source_ids"]:
                self.claim["source_ids"].append(sid)
    def handle_data(self, data):
        if self.claim is not None:
            self.claim["text"] += data
        if self.source is not None:
            self.source["text"] += data
    def handle_endtag(self, tag):
        if tag == "p" and self.claim is not None:
            self.claims.append(self.claim); self.claim = None
        if tag == "li" and self.source is not None:
            self.sources.append(self.source); self.source = None

p = Extract(); p.feed(html)
source_types = {
    "s-nas":"retrospective scholarly memoir by a colleague and former student",
    "s-radcliffe":"first-person retrospective speech in scanned typescript",
    "s-anb":"scholarly biography extract; complete article inaccessible",
    "s-seu":"institutional biography and memorial account",
    "s-nju":"institutional commemorative biography",
    "s-berkeley":"institutional biography cited as a conflicting chronology",
    "s-columbia-obit":"contemporary university obituary",
    "s-aps-presidents":"official professional-society chronology",
    "s-aps-commemoration":"institutional retrospective account",
    "s-aip-catalog":"archival catalog record with chronology conflicts",
    "s-columbia-aid":"archival finding aid only; folder contents not inspected",
    "s-npg":"late family interview transcript; granddaughter's recollections",
    "s-nps":"institutional biographical summary cited for contradictory geography",
    "s-wushaknov":"original scientific paper page visually inspected",
    "s-wu57":"original scientific paper pages visually inspected",
    "s-glw":"neighboring original scientific report; first page inspected",
    "s-nobel":"official award record; committee records not inspected",
    "s-hanford":"Department of Energy institutional history; dates the reactor crisis, not Wu-Fermi consultation",
    "s-rmp1950":"publisher metadata only; full review not inspected",
    "s-cvc":"publisher metadata only; full review not inspected",
}
support = {s["id"]: [] for s in p.sources}
for c in p.claims:
    for sid in c["source_ids"]:
        support.setdefault(sid, []).append(c["id"])
sources = []
for s in p.sources:
    if not s["url"]:
        continue
    sources.append({"id":s["id"],"type":source_types.get(s["id"],"source record"),
        "citation_and_access_limit":s["text"].strip(),"url":s["url"],
        "read_status":"The source entry identifies inspected pages and source limitations; metadata-only and retrospective sources are marked.",
        "supports":support.get(s["id"],[])})

events = [
 ("LWE01","1912-05-31","Born in Liuhe near Shanghai, Jiangsu.",["LW01","LW02"],["s-nas","s-anb","s-seu"]),
 ("LWE02","1923","Left home for the Soochow School for Girls.",["LW03"],["s-nas","s-radcliffe"]),
 ("LWE03","1929-1930","Completed schooling at Soochow and attended Shanghai Gong Xue.",["LW04"],["s-nas","s-seu"]),
 ("LWE04","1930-1934","Studied at National Central University in Nanjing, shifting from mathematics to physics.",["LW04","LW05"],["s-nas","s-seu","s-nju","s-anb","s-berkeley","s-nps"]),
 ("LWE05","1934","Graduated with top honors and a physics bachelor's degree; one Berkeley biography gives conflicting 1932.",["LW05"],["s-nas","s-seu","s-nju","s-anb","s-berkeley"]),
 ("LWE06","1935-1936","Taught at National Chekiang University and conducted early X-ray crystallography research at Academia Sinica.",["LW07"],["s-nas"]),
 ("LWE07","1936","Left China intending graduate study at Michigan; enrolled at Berkeley after visiting.",["LW08"],["s-nas","s-radcliffe"]),
 ("LWE08","1940","Completed Berkeley PhD research on uranium fission products.",["LW09","LW10"],["s-nas","s-seu"]),
 ("LWE09","1939-1942","Worked on nuclear fission under Emilio Segrè, according to Wu's later account.",["LW09"],["s-radcliffe","s-nas"]),
 ("LWE10","1942-05","Married Luke Yuan and moved east later that summer.",["LW11"],["s-radcliffe","s-nas"]),
 ("LWE11","1943","Accepted a teaching appointment at Princeton.",["LW12"],["s-radcliffe","s-nas"]),
 ("LWE12","1944-03","Joined the Columbia Manhattan District project; worked on gaseous diffusion and radiation detection.",["LW12","LW13"],["s-radcliffe","s-nas","s-seu"]),
 ("LWE13","1947","Son Vincent (Wei-Cheng Yuan) was born in Princeton.",["LW32"],["s-nas","s-npg"]),
 ("LWE14","1945-1952","Worked on beta-ray spectra, with publication trail including a 1950 review; full corpus not audited here.",["LW15"],["s-nas","s-rmp1950"]),
 ("LWE15","1949-11-21 / 1950-01-01","Wu and Shaknov paper received and published, respectively.",["LW16","LW18","LW19"],["s-wushaknov"]),
 ("LWE16","1952","Promoted to Columbia associate professor and tenured faculty member.",["LW14"],["s-columbia-obit","s-nas"]),
 ("LWE17","1956-12","A reproducible cobalt-60 beta asymmetry was observed by the collaboration.",["LW21","LW22"],["s-wu57","s-nas"]),
 ("LWE18","1957-01-15 / 1957-02-15","Parity paper received and published, respectively; Nobel Prize later awarded to Lee and Yang.",["LW22","LW23","LW24"],["s-wu57","s-glw","s-nobel"]),
 ("LWE19","1958","Promoted to Columbia full professor; conflicting AIP catalog year 1948 is not used.",["LW14","LW25"],["s-columbia-obit","s-nas","s-aip-catalog"]),
 ("LWE20","1973","Named first Michael I. Pupin Professor; returned to mainland China according to Southeast University.",["LW25","LW34"],["s-columbia-obit","s-nas","s-seu","s-aip-catalog"]),
 ("LWE21","1975","Served as first woman president of the American Physical Society.",["LW25","LW27","LW35"],["s-aps-presidents","s-columbia-obit","s-seu"]),
 ("LWE22","1978","Received inaugural Wolf Prize in Physics.",["LW24","LW35"],["s-nas","s-columbia-obit"]),
 ("LWE23","1980 / 1981","Retirement year differs between Columbia obituary (1980) and NAS memoir (1981).",["LW35"],["s-columbia-obit","s-nas"]),
 ("LWE24","undated, likely 1980s","Radcliffe address: a forty-years-after-1943 statement suggests c. 1983, but image p. 3 cites an ACE Fact Book for 1984–85; exact date remains unresolved.",["LW03","LW08","LW12","LW26","LW27","LW35"],["s-radcliffe"]),
 ("LWE25","1997-02-16","Died in Manhattan after a stroke, according to contemporary Columbia obituary.",["LW36"],["s-columbia-obit","s-nas","s-seu"]),
 ("LWE26","2002-02","Southeast University account says 88 boxes of manuscripts and letters were transferred from Columbia.",["LW34","LW36"],["s-seu"]),
 ("LWE27","1944-09","Hanford B Reactor's xenon-poisoning crisis followed its September startup; DOE dates the reactor event to 1944, while the NAS memoir's account of Wu's consultation is retrospective and not precisely dated.",["LW10"],["s-hanford","s-nas"]),
]
event_rows = [{"id":i,"date":d,"event":e,"claim_ids":cs,"source_ids":ss} for i,d,e,cs,ss in events]
relationships = [
 {"id":"LWR01","subject":"Wu Zhongyi and Fan Fuhua","relationship_type":"parents; supporters of education","evidence_and_limit":"NAS memoir and Wu's later address; no family correspondence or civil record inspected.","source_ids":["s-nas","s-radcliffe"]},
 {"id":"LWR02","subject":"Hu Shih","relationship_type":"teacher and long-term intellectual mentor","evidence_and_limit":"Relationship described by Benczer-Koller; letters not inspected.","source_ids":["s-nas"]},
 {"id":"LWR03","subject":"Jing-Wei Gu","relationship_type":"early research mentor at Academia Sinica","evidence_and_limit":"Retrospective scholarly memoir; laboratory records not inspected.","source_ids":["s-nas"]},
 {"id":"LWR04","subject":"Luke Chia-Liu Yuan","relationship_type":"friend, husband, physicist and family partner","evidence_and_limit":"Wu's retrospective address, colleague memoir and granddaughter's later recollection; no couple's correspondence inspected.","source_ids":["s-radcliffe","s-nas","s-npg"]},
 {"id":"LWR05","subject":"Emilio Segrè","relationship_type":"direct Berkeley research supervisor and fission collaborator","evidence_and_limit":"Wu's retrospective account and NAS memoir; contemporaneous fission paper trail not audited in this portrait.","source_ids":["s-radcliffe","s-nas"]},
 {"id":"LWR06","subject":"Ernest Lawrence","relationship_type":"official doctoral adviser at Berkeley","evidence_and_limit":"Retrospective NAS memoir; advising file not inspected.","source_ids":["s-nas"]},
 {"id":"LWR07","subject":"Tsung-Dao Lee and Chen Ning Yang","relationship_type":"theoretical collaborators in identifying and framing a parity test","evidence_and_limit":"Original Wu paper cites their work; colleague memoir describes consultation; private correspondence and Nobel committee files not inspected.","source_ids":["s-wu57","s-nas","s-nobel"]},
 {"id":"LWR08","subject":"Ernest Ambler, Raymond Hayward, Dale Hoppes and Ralph Hudson","relationship_type":"NBS collaborators on the cobalt-60 experiment","evidence_and_limit":"Original 1957 paper byline and affiliations; work division beyond the paper is not reconstructed here.","source_ids":["s-wu57"]},
 {"id":"LWR09","subject":"I. Shaknov","relationship_type":"coauthor on annihilation-photon correlation experiment","evidence_and_limit":"Original 1950 paper byline; private or later recollections not inspected.","source_ids":["s-wushaknov"]},
 {"id":"LWR10","subject":"Vincent (Wei-Cheng Yuan)","relationship_type":"son and later physicist","evidence_and_limit":"NAS memoir and granddaughter's later account; family papers not inspected.","source_ids":["s-nas","s-npg"]},
]

def write(name, obj):
    (OUT/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
write("life-wu-claim-ledger.json",{"subject":"Chien-Shiung Wu","created":str(date.today()),"claims":p.claims})
write("life-wu-source-ledger.json",{"subject":"Chien-Shiung Wu","created":str(date.today()),"sources":sources})
write("life-wu-event-ledger.json",{"subject":"Chien-Shiung Wu","events":event_rows})
write("life-wu-relationship-ledger.json",{"subject":"Chien-Shiung Wu","relationships":relationships})
write("life-wu-image-ledger.json",{
 "subject":"Chien-Shiung Wu","embedded_images":[],
 "decision":"No image is embedded. Publicly viewable does not establish reuse rights; no image has both an inspected rights grant and an author-verified identity appropriate to this page.",
 "candidates":[
  {"id":"radcliffe-speech-scan","description":"Partial scanned typescript of Wu's Radcliffe address; every page image inspected.","source_url":"https://www.physics.columbia.edu/sites/default/files/content/Radcliffe%20%28part%201%29%20%281%29.pdf","identity_status":"Speech text identifies Wu as speaker and the 40th-anniversary context; typed scan with handwriting, no shelfmark visible.","provenance_status":"Hosted by Columbia Physics; precise archival provenance not supplied in the file.","rights_status":"Reuse license not verified.","action":"Link only; do not reproduce image."},
  {"id":"parity-paper-pages","description":"Original Physical Review pages 1413–1415 with Wu et al.'s parity report.","source_url":"https://journals.aps.org/pr/abstract/10.1103/PhysRev.105.1413","identity_status":"Title, authors, journal issue and page numbers verified from publisher record and page images.","provenance_status":"Publisher's journal scan; pages also locally inspected through C50 source bundle.","rights_status":"Portrait does not have a separate image-reuse permission record.","action":"Link to the article and chapter; no facsimile image embedded."},
  {"id":"shaknov-paper-page","description":"Original Physical Review p. 136 showing Wu and Shaknov's annihilation-photon correlation report.","source_url":"https://journals.aps.org/pr/abstract/10.1103/PhysRev.77.136","identity_status":"Byline, title and date verified from publisher metadata and original page image.","provenance_status":"Publisher's original journal page image; locally inspected in the C50 source bundle.","rights_status":"Portrait does not have separate image-reuse permission.","action":"Link only; no facsimile embedded."},
  {"id":"nps-1958-photo","description":"Photo captioned as Wu at Columbia in 1958; NPS credits Smithsonian collections.","source_url":"https://home.nps.gov/people/dr-chien-shiung-wu-the-first-lady-of-physics.htm","identity_status":"Caption and credit read; pixels not independently inspected.","provenance_status":"Smithsonian photo credit repeated by NPS; underlying catalog record not checked.","rights_status":"NPS page provides no reuse grant for this portrait.","action":"Not embedded; link only if useful."}
 ]
})

print(json.dumps({"claims":len(p.claims),"sources":len(sources),"events":len(event_rows),"relationships":len(relationships),"html_ids":len(p.ids),"html_links":len(p.links)},indent=2))
