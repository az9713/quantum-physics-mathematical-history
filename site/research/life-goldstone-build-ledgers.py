import json, re
from datetime import date
from html.parser import HTMLParser
from pathlib import Path
ROOT=Path(r"workspace")
HTML=ROOT/"book"/"lives"/"goldstone.html"
OUT=ROOT/"book"/"research"
text=HTML.read_text(encoding="utf-8-sig")
class Extract(HTMLParser):
    def __init__(self):
        super().__init__(); self.ids=[]; self.links=[]; self.claims=[]; self.sources=[]; self.claim=None; self.source=None
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if a.get("id"): self.ids.append(a["id"])
        if tag=="a" and a.get("href"): self.links.append(a["href"])
        if tag=="p" and re.fullmatch(r"LG\d+",a.get("id","")):
            self.claim={"id":a["id"],"evidence_type":a.get("data-evidence",""),"text":"","source_ids":[]}
        if tag=="li" and re.fullmatch(r"s-[a-z0-9-]+",a.get("id","")):
            self.source={"id":a["id"],"text":"","url":""}
        if tag=="a" and self.claim is not None and a.get("href","").startswith("#s-"):
            sid=a["href"][1:]
            if sid not in self.claim["source_ids"]: self.claim["source_ids"].append(sid)
        if tag=="a" and self.source is not None and not self.source["url"] and a.get("href","").startswith("http"):
            self.source["url"]=a["href"]
    def handle_data(self,data):
        if self.claim is not None: self.claim["text"]+=data
        if self.source is not None: self.source["text"]+=data
    def handle_endtag(self,tag):
        if tag=="p" and self.claim is not None: self.claims.append(self.claim); self.claim=None
        if tag=="li" and self.source is not None: self.sources.append(self.source); self.source=None
p=Extract(); p.feed(text)
source_types={
 "s-mit-memorial":"MIT institutional memorial read in full; includes attributed colleague memories and reports a quoted 1976 letter, whose original was not inspected",
 "s-mit-profile":"official MIT faculty biography and honors record",
 "s-trinity":"Trinity College institutional tribute and attributed retrospective memories",
 "s-cambridge-history":"institutional department history for broad context, not a personal biography",
 "s-royal":"Royal Society institutional fellow profile",
 "s-brueckner":"original 1957 journal article scan; all pages retained, selected pages checked for biographical details",
 "s-goldstone1961":"1961 journal metadata and reproduced first page only; complete article not inspected",
 "s-nambu1960":"APS metadata and abstract only; full paper not inspected",
 "s-broken":"original six-page 1962 article scan; selected pages read for byline, date, and stated proof limit",
 "s-qaoa":"arXiv metadata and abstract only; full preprint not inspected",
 "s-adqc":"arXiv metadata and abstract only; full preprint not inspected",
 "s-aaas":"official American Academy member profile",
}
support={s["id"]:[] for s in p.sources}
for c in p.claims:
 for sid in c["source_ids"]: support.setdefault(sid,[]).append(c["id"])
sources=[]
for s in p.sources:
 if not s["url"]: continue
 sources.append({"id":s["id"],"type":source_types.get(s["id"],"source record"),"citation_and_access_limit":s["text"].strip(),"url":s["url"],"read_status":"See the HTML source entry for exact pages, derivative version, inspection scope, and limitations.","supports":support.get(s["id"],[])})
events=[
 ("LGE01","1933-09-03","Born in Manchester, England.",["LG01"],["s-mit-profile","s-trinity"]),
 ("LGE02","1951","Entered Trinity College, Cambridge, after Manchester Grammar School; the entrance-score detail is a later College report.",["LG01","LG02"],["s-trinity"]),
 ("LGE03","1954","Received a BA in mathematics from Trinity.",["LG03"],["s-mit-profile"]),
 ("LGE04","1956-1960","Held a Trinity research fellowship; 1957 paper acknowledges advice from Bethe and Eden and a DSIR grant.",["LG05","LG06"],["s-trinity","s-brueckner","s-mit-profile"]),
 ("LGE05","1956-08-24 / 1957","1957 Brueckner many-body paper received and published.",["LG04","LG05"],["s-brueckner"]),
 ("LGE06","1958","Completed a PhD, according to MIT’s profile.",["LG03"],["s-mit-profile"]),
 ("LGE07","1959-1961","Pursued field-theory work with lower-symmetry solutions and zero-mass bosons; exact 1961 paper received 8 September 1960.",["LG07","LG08","LG09"],["s-trinity","s-goldstone1961"]),
 ("LGE08","1960","Nambu published a related superconductivity and gauge-invariance paper before Goldstone’s 1961 paper.",["LG10"],["s-nambu1960"]),
 ("LGE09","1962","Published “Broken Symmetries” with Abdus Salam and Steven Weinberg.",["LG10","LG11","LG12"],["s-broken","s-royal"]),
 ("LGE10","1962-1976","Worked at Cambridge as a professor and taught at Trinity.",["LG13"],["s-mit-profile","s-trinity"]),
 ("LGE11","early 1970s","Collaborated on relativistic string theory and quantum soliton research.",["LG15","LG16"],["s-mit-profile","s-mit-memorial"]),
 ("LGE12","1976-11","Wrote to Sidney Coleman about the difficulty of moving from Cambridge; source is MIT’s later quotation, not inspected letter.",["LG17"],["s-mit-memorial"]),
 ("LGE13","1977","Joined MIT; elected to Royal Society and American Academy that year.",["LG18","LG19"],["s-mit-profile","s-mit-memorial","s-royal","s-aaas"]),
 ("LGE14","1983-1989","Held the Cecil and Ida Green professorship and directed MIT’s Center for Theoretical Physics.",["LG18"],["s-mit-profile"]),
 ("LGE15","1997 onward","Collaborated on quantum-computing research with Farhi, Gutmann, and others.",["LG21","LG22"],["s-mit-profile","s-adqc","s-qaoa","s-trinity"]),
 ("LGE16","2004","Retired from MIT while continuing research.",["LG21","LG23"],["s-mit-profile","s-trinity","s-mit-memorial"]),
 ("LGE17","2000 / 2014","Published an adiabatic-evolution preprint with Farhi, Gutmann, and Sipser, then the QAOA preprint with Farhi and Gutmann.",["LG21"],["s-adqc","s-qaoa"]),
 ("LGE18","2026-10-12","Died aged 93, according to MIT and Trinity institutional notices.",["LG23"],["s-mit-profile","s-trinity","s-mit-memorial"]),
]
relationships=[
 {"id":"LGR01","subject":"Hans A. Bethe","relationship_type":"research mentor; advice and discussion acknowledged","evidence_and_limit":"Goldstone’s 1957 paper acknowledges advice; MIT describes Bethe as his research guide. No supervision file inspected.","source_ids":["s-brueckner","s-mit-profile"]},
 {"id":"LGR02","subject":"R. J. Eden","relationship_type":"adviser and discussion partner on 1957 research","evidence_and_limit":"Goldstone’s own publication acknowledgment; no private correspondence inspected.","source_ids":["s-brueckner"]},
 {"id":"LGR03","subject":"Yoichiro Nambu and Giovanni Jona-Lasinio","relationship_type":"related published work on superconductivity analogies and symmetry breaking","evidence_and_limit":"Publication chronology and citations only; no direct personal contact or private relationship established.","source_ids":["s-nambu1960","s-broken"]},
 {"id":"LGR04","subject":"Abdus Salam and Steven Weinberg","relationship_type":"coauthors on “Broken Symmetries” (1962)","evidence_and_limit":"Original article byline. No correspondence inspected.","source_ids":["s-broken"]},
 {"id":"LGR05","subject":"Peter Goddard","relationship_type":"Cambridge colleague and later collaborator; Goddard knew Goldstone while Goddard was a student","evidence_and_limit":"Trinity tribute reports Goddard’s retrospective account; no formal supervisory relationship is asserted and personal papers were not inspected.","source_ids":["s-trinity","s-mit-profile"]},
 {"id":"LGR06","subject":"Claudio Rebbi and Charles Thorn","relationship_type":"collaborators on string theory","evidence_and_limit":"Institutional account; detailed working records not examined.","source_ids":["s-mit-profile"]},
 {"id":"LGR07","subject":"Roman Jackiw and Frank Wilczek","relationship_type":"quantum soliton collaborators","evidence_and_limit":"MIT memorial and Wilczek’s retrospective account; interviews and correspondence not inspected.","source_ids":["s-mit-memorial"]},
 {"id":"LGR08","subject":"Edward Farhi, Sam Gutmann, and Michael Sipser","relationship_type":"quantum-computation collaborators; Sipser coauthored the 2000 adiabatic-evolution preprint","evidence_and_limit":"Author lists for the 2000 and 2014 preprints plus institutional biography; no private correspondence examined.","source_ids":["s-mit-profile","s-adqc","s-qaoa"]},
 {"id":"LGR09","subject":"Alan Guth","relationship_type":"MIT colleague and friend; Guth sought Goldstone’s help returning to MIT","evidence_and_limit":"Guth’s retrospective recollection as reported by MIT News; correspondence not consulted.","source_ids":["s-mit-memorial"]},
]
(OUT/"life-goldstone-claim-ledger.json").write_text(json.dumps({"subject":"Jeffrey Goldstone","created":str(date.today()),"claims":p.claims},ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
(OUT/"life-goldstone-source-ledger.json").write_text(json.dumps({"subject":"Jeffrey Goldstone","created":str(date.today()),"sources":sources},ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
(OUT/"life-goldstone-event-ledger.json").write_text(json.dumps({"subject":"Jeffrey Goldstone","events":[{"id":i,"date":d,"event":e,"claim_ids":cs,"source_ids":ss} for i,d,e,cs,ss in events]},ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
(OUT/"life-goldstone-relationship-ledger.json").write_text(json.dumps({"subject":"Jeffrey Goldstone","relationships":relationships},ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
image_ledger={"subject":"Jeffrey Goldstone","embedded_images":[],"decision":"No image is embedded. MIT’s memorial portrait is credited to the Department of Physics but no reuse permission was found. Linked scans are original scientific documents retained as evidence, not embedded in the portrait.","candidates":[{"id":"mit-memorial-portrait","description":"Portrait accompanying MIT News memorial.","source_url":"https://news.mit.edu/2026/physicist-jeffrey-goldstone-dies-1110","identity_status":"Caption identifies Jeffrey Goldstone.","provenance_status":"Credited courtesy of MIT Department of Physics; underlying original not identified.","rights_status":"Reuse permission not established.","action":"Do not embed; link to memorial only."},{"id":"brueckner-paper-scan","description":"1957 scientific paper page images.","source_url":"https://doi.org/10.1098/rspa.1957.0037","identity_status":"Title and author verified on original page image.","provenance_status":"Independent public scan; publisher record linked.","rights_status":"Reuse permission not established.","action":"Link to local scan/page images only."},{"id":"broken-symmetries-scan","description":"1962 journal paper page images.","source_url":"https://journals.aps.org/pr/abstract/10.1103/PhysRev.127.965","identity_status":"Byline and title verified on first page.","provenance_status":"Independent public scan; publisher record linked.","rights_status":"Reuse permission not established.","action":"Link only; not embedded."}]}
(OUT/"life-goldstone-image-ledger.json").write_text(json.dumps(image_ledger,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
print(json.dumps({"claims":len(p.claims),"sources":len(sources),"events":len(events),"relationships":len(relationships),"html_ids":len(p.ids),"html_links":len(p.links)},indent=2))
