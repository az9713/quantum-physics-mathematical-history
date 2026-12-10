import json
import re
from datetime import date
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(r"workspace")
HTML = ROOT / "book" / "lives" / "mills.html"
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
        if tag == "p" and re.fullmatch(r"LM\d+", a.get("id", "")):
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
            if not self.claim["source_ids"] and self.claim["id"] == "LM30":
                self.claim["source_ids"] = ["s-marateck", "s-osu"]
            self.claims.append(self.claim)
            self.claim = None
        if tag == "li" and self.source is not None:
            self.sources.append(self.source)
            self.source = None

p = Extract(); p.feed(html)
source_types = {
 "s-marateck":"retrospective memorial and attributed collaborator recollections",
 "s-aip":"institutional biographical notice",
 "s-ias":"institutional membership record and directory",
 "s-washpost":"contemporary obituary",
 "s-columbia":"archived alumni obituary; current URL unavailable",
 "s-rumford":"official prize-recipient record",
 "s-yangmills":"original scientific publication and publisher metadata",
 "s-1966":"scientific publication metadata; full article not inspected",
 "s-1959":"publisher record and abstract; full article not inspected",
 "s-1971":"publisher record and abstract; full article not inspected",
 "s-1979":"publisher record and abstract; full article not inspected",
 "s-gauge-review":"authorized translation/reprint of a 1989 review article",
 "s-mielke":"later publication reproducing a 1989 Mills letter",
 "s-osu":"institutional reproduction of a later student recollection",
 "s-osu-archive":"institutional finding aid for an undigitized biographical file",
 "s-degree":"source-access note; exact degree chronology unverified",
 "s-image":"licensed image metadata; image not visually inspected or embedded"
}
source_support = {s["id"]: [] for s in p.sources}
for c in p.claims:
    for sid in c["source_ids"]:
        source_support.setdefault(sid, []).append(c["id"])
sources = []
for s in p.sources:
    if not s["url"]:
        continue
    sources.append({"id": s["id"], "type": source_types.get(s["id"], "source record"),
        "citation_and_access_limit": s["text"].strip(), "url": s["url"],
        "read_status": "The entry specifies the inspected pages/text and access limits; metadata-only and retrospective sources are identified as such.",
        "supports": source_support.get(s["id"], [])})
events = [
 ("LME01","1927-04-15","Born in Englewood, New Jersey.",["LM01"],["s-aip","s-marateck"]),
 ("LME02","early 1944","Graduated from George School and entered Columbia College in March, according to Marateck.",["LM02"],["s-marateck"]),
 ("LME03","1944-1947","Served in the United States Merchant Marine while continuing college during leaves.",["LM02","LM03"],["s-marateck","s-aip"]),
 ("LME04","1948","Was one of the Putnam winners and completed undergraduate study at Columbia.",["LM03","LM04","LM05"],["s-marateck","s-washpost","s-aip"]),
 ("LME05","Between Columbia undergraduate study and Columbia PhD; exact dates unverified","Studied at Cambridge; exact dates are not stated in the inspected biographical sources.",["LM05"],["s-marateck","s-washpost","s-aip"]),
 ("LME06","1953-1955","Research associate at Brookhaven National Laboratory; shared an office with Yang during the 1953-54 collaboration period in Yang’s later recollection.",["LM06","LM07","LM08"],["s-marateck","s-ias"]),
 ("LME07","1954-06-28 / 1954-10-01","Yang and Mills paper received and published, respectively.",["LM09","LM10","LM11"],["s-yangmills"]),
 ("LME08","1955","Completed Columbia PhD under Norman Kroll on radiative corrections in QED.",["LM06","LM07"],["s-marateck","s-ias"]),
 ("LME09","1955-09 to 1956-06","Member of the Institute for Advanced Study.",["LM07","LM13"],["s-ias","s-marateck"]),
 ("LME10","1956","Joined Ohio State University’s physics department.",["LM12"],["s-marateck","s-aip"]),
 ("LME11","1959-06-15","Cooper, Mills and Sessler paper on possible superfluidity published.",["LM14","LM15"],["s-1959"]),
 ("LME12","1962","Promoted to full professor at Ohio State, according to Marateck.",["LM12"],["s-marateck"]),
 ("LME13","1966","Mills and Yang published their paper on overlapping divergences in the photon self-energy function.",["LM13"],["s-1966","s-marateck"]),
 ("LME14","1969","Published Propagators for Many-Particle Systems.",["LM21"],["s-marateck","s-aip"]),
 ("LME15","1971-06-15","Published paper on propagator gauge transformations.",["LM22"],["s-1971"]),
 ("LME16","1979-08-20","Published classical model of confinement for gauge theories.",["LM23"],["s-1979"]),
 ("LME17","1980","Shared Rumford Prize with Chen Ning Yang.",["LM20"],["s-rumford","s-marateck"]),
 ("LME18","1989-07-25","Wrote letter later reproduced by Eckehard Mielke; separately published Gauge Fields review that year.",["LM24"],["s-mielke","s-gauge-review"]),
 ("LME19","1994","Published Space, Time and Quanta.",["LM21"],["s-marateck","s-aip"]),
 ("LME20","1995","Retired from Ohio State after a career beginning in 1956.",["LM12","LM27"],["s-marateck","s-aip","s-washpost"]),
 ("LME21","One year after 1995 retirement; calendar year unstated","Taught as a Fulbright scholar at St Patrick’s College in Ireland.",["LM27"],["s-marateck","s-aip"]),
 ("LME22","1999-10-27","Died at age 72; contemporary obituary reports prostate cancer and East Charleston, Vermont.",["LM28"],["s-washpost","s-marateck"])
]
event_rows = [{"id":i,"date":d,"event":e,"claim_ids":cs,"source_ids":ss} for i,d,e,cs,ss in events]
relationships = [
 {"id":"LMR01","subject":"Name not given in inspected account","relationship_type":"father; Columbia economics professor","evidence_and_limit":"Marateck identifies the father’s occupation but does not name him; no family documents inspected.","source_ids":["s-marateck"]},
 {"id":"LMR02","subject":"Chen Ning Yang","relationship_type":"Brookhaven office mate, scientific collaborator and coauthor","evidence_and_limit":"1954 paper byline plus Yang’s later recollection as printed by Marateck; no contemporary correspondence inspected.","source_ids":["s-yangmills","s-marateck"]},
 {"id":"LMR03","subject":"Norman M. Kroll","relationship_type":"doctoral adviser","evidence_and_limit":"Identified in later biographical account; thesis and advising correspondence not inspected.","source_ids":["s-marateck"]},
 {"id":"LMR04","subject":"Andrew M. Sessler","relationship_type":"many-body collaborator and colleague","evidence_and_limit":"Marateck’s retrospective account and attributed quotation; direct oral history not inspected.","source_ids":["s-marateck","s-1959"]},
 {"id":"LMR05","subject":"Leon N. Cooper","relationship_type":"many-body collaborator and colleague","evidence_and_limit":"1959 byline and retrospective private-communication recollection to Marateck.","source_ids":["s-1959","s-marateck"]},
 {"id":"LMR06","subject":"Lee Mills","relationship_type":"wife and community-service award co-recipient","evidence_and_limit":"Marateck acknowledges her career information and records shared award; no family correspondence or oral history inspected.","source_ids":["s-marateck"]},
 {"id":"LMR07","subject":"Evelyn Kinzel","relationship_type":"former student and later witness to teaching recollection","evidence_and_limit":"Her 2013 reprinted letter is a later memory, not a transcript.","source_ids":["s-osu"]},
 {"id":"LMR08","subject":"Alpheus Smith","relationship_type":"senior colleague whom Mills reportedly visited and read to","evidence_and_limit":"Reported only in Kinzel’s later recollection; no independent record located.","source_ids":["s-osu"]}
]
claims_path = OUT / "life-mills-claim-ledger.json"
sources_path = OUT / "life-mills-source-ledger.json"
events_path = OUT / "life-mills-event-ledger.json"
relationships_path = OUT / "life-mills-relationship-ledger.json"
claims_path.write_text(json.dumps({"subject":"Robert L. Mills","created":str(date.today()),"claims":p.claims},ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
sources_path.write_text(json.dumps({"subject":"Robert L. Mills","created":str(date.today()),"sources":sources},ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
events_path.write_text(json.dumps({"subject":"Robert L. Mills","events":[{"id":i,"date":d,"event":e,"claim_ids":cs,"source_ids":ss} for i,d,e,cs,ss in events]},ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
relationships_path.write_text(json.dumps({"subject":"Robert L. Mills","relationships":relationships},ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
image_ledger = {"subject":"Robert L. Mills","embedded_images":[],"decision":"No photo is embedded: the licensed Commons candidate has verified caption/provenance/reuse metadata but was not visually inspected in this task. Other AIP/archival-hosted photographs are linked only because reuse rights were not established.","candidates":[
 {"id":"commons-peter-frisch","description":"Portrait captioned Physicist Robert L. Mills; photographer Peter A. Frisch; date unknown.","source_url":"https://commons.wikimedia.org/wiki/File:Robert_Laurence_Mills.jpg","identity_status":"Commons caption and category identify Mills; image pixels not visually inspected by author.","provenance_status":"Personal collection, attributed to Peter A. Frisch; Wikimedia page reports VRT permission confirmation.","rights_status":"CC BY-SA 4.0; attribution/share-alike terms are shown on Commons.","action":"Link only until visual identity and reproduction suitability are checked."},
 {"id":"aip-photo","description":"Portrait included in the 2019 AIP biography, credit says State University of New York at Stony Brook, courtesy AIP Emilio Segrè Visual Archives.","source_url":"https://physicstoday.aip.org/news/robert-l-mills","identity_status":"Publisher caption identifies the image as Mills; image not reused.","provenance_status":"AIP visual archive credit, but underlying catalog record not checked.","rights_status":"Reuse permission not established.","action":"Link to the biography page only."}
]}
(OUT / "life-mills-image-ledger.json").write_text(json.dumps(image_ledger,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
print(json.dumps({"claims":len(p.claims),"sources":len(sources),"events":len(events),"relationships":len(relationships),"html_ids":len(p.ids),"html_links":len(p.links)},indent=2))
