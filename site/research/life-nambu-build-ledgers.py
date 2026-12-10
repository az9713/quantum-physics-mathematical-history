import json,re
from datetime import date
from html.parser import HTMLParser
from pathlib import Path
R=Path(r"workspace"); H=R/"book/lives/nambu.html"; O=R/"book/research"; txt=H.read_text(encoding="utf-8-sig")
class P(HTMLParser):
 def __init__(self): super().__init__(); self.ids=[];self.links=[];self.claims=[];self.sources=[];self.c=None;self.s=None
 def handle_starttag(self,t,attrs):
  a=dict(attrs)
  if a.get("id"): self.ids.append(a["id"])
  if t=="a" and a.get("href"): self.links.append(a["href"])
  if t=="p" and re.fullmatch(r"LN\d+",a.get("id","")): self.c={"id":a["id"],"evidence_type":a.get("data-evidence",""),"text":"","source_ids":[]}
  if t=="li" and re.fullmatch(r"s-[a-z0-9-]+",a.get("id","")): self.s={"id":a["id"],"text":"","url":""}
  if t=="a" and self.c is not None and a.get("href","").startswith("#s-"):
   sid=a["href"][1:]
   if sid not in self.c["source_ids"]: self.c["source_ids"].append(sid)
  if t=="a" and self.s is not None and not self.s["url"] and a.get("href","").startswith("http"): self.s["url"]=a["href"]
 def handle_data(self,d):
  if self.c is not None:self.c["text"]+=d
  if self.s is not None:self.s["text"]+=d
 def handle_endtag(self,t):
  if t=="p" and self.c is not None:self.claims.append(self.c);self.c=None
  if t=="li" and self.s is not None:self.sources.append(self.s);self.s=None
p=P();p.feed(txt)
types={"s-uchicago-obit":"contemporaneous university obituary and institutional career summary","s-finding-aid":"archival finding aid and summary only; folders not inspected","s-aip-papers":"AIP collection catalog metadata only","s-aip-interview":"AIP oral-history catalog only; transcript link inaccessible","s-sciam-profile":"journalistic retrospective profile with attributed participant recollections","s-wartime-history":"coauthored 1998 retrospective essay by Brown and Nambu","s-uchicago-2008":"contemporary Nobel-day university magazine profile and interview","s-memorial":"2015 compilation of attributed colleague/student recollections","s-nobel-lecture":"Nambu-authored 2008 retrospective; selected page images inspected; presented by Jona-Lasinio","s-force-potentials":"OUP publisher record and metadata only; article not read","s-kinoshita":"APS publisher record and abstract; full paper not read","s-quasiparticles":"APS publisher record and abstract; full paper not read","s-axial":"APS record and abstract metadata; original first page indexed; full paper not read","s-njl1":"APS record, abstract, author footnote and references; full article not independently read","s-njl2":"APS bibliographic record; full paper not read","s-han-nambu":"APS record and abstract only; full paper not read","s-nobel":"official award record; no committee files inspected"}
support={x["id"]:[] for x in p.sources}
for c in p.claims:
 for sid in c["source_ids"]:support.setdefault(sid,[]).append(c["id"])
sources=[{"id":s["id"],"type":types.get(s["id"],"source record"),"citation_and_access_limit":s["text"].strip(),"url":s["url"],"read_status":"See the source entry for exact version and inspection limits.","supports":support.get(s["id"],[])} for s in p.sources if s["url"]]
events=[
("LNE01","1921-01-18 / 1923","Born in Tokyo; family reportedly moved to Fukui after the Great Kantō earthquake.",["LN01"],["s-sciam-profile","s-uchicago-obit"]),
("LNE02","1937-1942","Mukerjee reports entry to a “premier college in Tokyo” in 1937; Wang distinguishes high school through 1937, three years at a Tokyo higher school, and Tokyo Imperial University enrollment in 1940, with graduation in 1942. Exact institutional terminology remains unverified.",["LN03","LN04"],["s-nambu-aa","s-sciam-profile","s-uchicago-obit","s-finding-aid"]),
("LNE03","1942-1945","Drafted into army radar research; encountered Tomonaga’s work; profile reports family wartime loss.",["LN04","LN05","LN06"],["s-finding-aid","s-wartime-history","s-sciam-profile"]),
("LNE04","1945-1949","Held a University of Tokyo assistant appointment during postwar rebuilding.",["LN07"],["s-aip-papers","s-sciam-profile"]),
("LNE05","1945","Married Chieko Hida, according to Chicago institutional record.",["LN06","LN26"],["s-uchicago-obit"]),
("LNE06","1949-1956 (AIP); associate professor by 1950 (Chicago)","Held Osaka City University appointment; exact start year varies by source.",["LN09","LN12"],["s-uchicago-obit","s-finding-aid","s-aip-papers"]),
("LNE07","1950","Published “Force Potentials in Quantum Field Theory.”",["LN08"],["s-force-potentials"]),
("LNE08","1952","Earned doctorate and visited IAS to work with Oppenheimer after Tomonaga recommendation.",["LN10"],["s-uchicago-obit","s-finding-aid"]),
("LNE09","1953-10-01 / 1954-05-01","Kinoshita–Nambu paper received and published.",["LN13"],["s-kinoshita"]),
("LNE10","1954","Joined University of Chicago as research associate while maintaining Osaka appointment.",["LN11","LN12"],["s-uchicago-obit","s-aip-papers"]),
("LNE11","1956","Recalled Schrieffer seminar as a starting point for his superconductivity questions.",["LN15"],["s-nobel-lecture"]),
("LNE12","1959-07-23 / 1960-02-01","Quasiparticle/gauge-invariance article received and published.",["LN15","LN16"],["s-quasiparticles","s-nobel-lecture"]),
("LNE13","1960-02-23 / 1960-04-01","Axial-current letter received and published.",["LN17"],["s-axial"]),
("LNE14","1960-10-27 / 1961-04-01","Nambu–Jona-Lasinio Part I received and published.",["LN18","LN20"],["s-njl1","s-nobel-lecture"]),
("LNE15","1961","Nambu–Jona-Lasinio Part II published.",["LN19"],["s-njl2","s-nobel-lecture"]),
("LNE16","1961-1962","Related publications by Nambu, Goldstone, Salam and Weinberg established a cross-field theorem chronology.",["LN20"],["s-quasiparticles","s-nobel-lecture","s-njl1"]),
("LNE17","1965-04-12 / 1965-08-23","Han–Nambu paper received and published.",["LN21"],["s-han-nambu"]),
("LNE18","1970","Became a U.S. citizen.",["LN12","LN25"],["s-uchicago-obit"]),
("LNE19","1974-1977","Chaired Chicago physics department; named distinguished service professor in 1977.",["LN23"],["s-uchicago-obit"]),
("LNE20","2008-10","Shared one half of Nobel Prize in Physics; lecture authored by Nambu and presented by Jona-Lasinio.",["LN19","LN24","LN25"],["s-nobel","s-uchicago-2008","s-uchicago-obit","s-nobel-lecture"]),
("LNE21","1991","Retired as professor emeritus, with later research activity noted by archive summary.",["LN27"],["s-uchicago-obit","s-finding-aid"]),
("LNE22","2015-07-05","Died in Osaka, aged 94, after an acute heart attack, according to university record.",["LN28"],["s-uchicago-obit","s-finding-aid"]),
]
rels=[
{"id":"LNR01","subject":"Kichiro and Kimiko Nambu","relationship_type":"parents","evidence_and_limit":"Identified in a 1995 magazine profile; family records not inspected.","source_ids":["s-sciam-profile"]},
{"id":"LNR02","subject":"Chieko Hida","relationship_type":"wife; married in 1945","evidence_and_limit":"University obituary and 2008 profile; no family interview or correspondence read.","source_ids":["s-uchicago-obit","s-uchicago-2008"]},
{"id":"LNR03","subject":"John J. Nambu","relationship_type":"son","evidence_and_limit":"Named in Chicago’s 2008 account and 2015 obituary.","source_ids":["s-uchicago-obit","s-uchicago-2008"]},
{"id":"LNR04","subject":"Shinichiro Tomonaga","relationship_type":"senior physicist encountered during radar service; recommended Nambu for IAS","evidence_and_limit":"Institutional biography and coauthored retrospective; wartime records not inspected.","source_ids":["s-finding-aid","s-uchicago-obit","s-wartime-history"]},
{"id":"LNR05","subject":"Hideki Yukawa and Yoshio Nishina","relationship_type":"physicists Nambu later named as influential in his path to particle physics","evidence_and_limit":"Nambu’s 2008 lecture; not proof of personal mentorship.","source_ids":["s-nobel-lecture"]},
{"id":"LNR06","subject":"Ziro Koba","relationship_type":"postwar Tokyo officemate and physics colleague","evidence_and_limit":"1995 profile reports shared office and Nambu’s memories; Koba papers not checked.","source_ids":["s-sciam-profile"]},
{"id":"LNR07","subject":"Toichiro Kinoshita","relationship_type":"coauthor on 1954 many-particle theory paper","evidence_and_limit":"APS author list and metadata; private working relationship undocumented here.","source_ids":["s-kinoshita"]},
{"id":"LNR08","subject":"J. Robert Oppenheimer","relationship_type":"IAS host and research mentor","evidence_and_limit":"University biographical summaries; personal correspondence not inspected.","source_ids":["s-uchicago-obit","s-finding-aid"]},
{"id":"LNR09","subject":"Giovanni Jona-Lasinio","relationship_type":"coauthor on 1961 model papers; presented Nambu’s Nobel lecture","evidence_and_limit":"APS author records and Nobel lecture presentation note; private letters not read.","source_ids":["s-njl1","s-njl2","s-nobel-lecture"]},
{"id":"LNR10","subject":"Moo-Young Han","relationship_type":"coauthor on 1965 three-triplet model","evidence_and_limit":"APS author record establishes publication collaboration, not a full account of their work.","source_ids":["s-han-nambu"]},
{"id":"LNR11","subject":"John Schrieffer","relationship_type":"gave 1956 superconductivity seminar, later known as BCS, as recalled by Nambu","evidence_and_limit":"Nambu’s 2008 retrospective; seminar program and notes not inspected.","source_ids":["s-nobel-lecture"]},
{"id":"LNR12","subject":"Madhusree Mukerjee","relationship_type":"Chicago doctoral advisee and later Nambu profile writer","evidence_and_limit":"Her 1995 profile; separate AIP interview transcript was not read.","source_ids":["s-sciam-profile","s-memorial"]},
]
for name,obj in [("claim-ledger",{"subject":"Yoichiro Nambu","created":str(date.today()),"claims":p.claims}),("source-ledger",{"subject":"Yoichiro Nambu","created":str(date.today()),"sources":sources}),("event-ledger",{"subject":"Yoichiro Nambu","events":[{"id":i,"date":d,"event":e,"claim_ids":cs,"source_ids":ss} for i,d,e,cs,ss in events]}),("relationship-ledger",{"subject":"Yoichiro Nambu","relationships":rels})]: (O/f"life-nambu-{name}.json").write_text(json.dumps(obj,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
img={"subject":"Yoichiro Nambu","embedded_images":[],"decision":"No image embedded; University of Chicago memorial photograph is credited to Lloyd DeGrane and the University of Chicago Photographic Archive, but reuse permission was not established.","candidates":[{"id":"uchicago-memorial-photo","description":"Photograph accompanying 2015 University memorial.","source_url":"https://magprod1.uchicago.edu/science-medicine/fleeting-force-physics","identity_status":"Page identifies Nambu through memorial context and archive caption.","provenance_status":"University of Chicago Photographic Archive, attributed to Lloyd DeGrane.","rights_status":"Reuse license not verified.","action":"Link to original memorial only; do not embed."}]}
(O/"life-nambu-image-ledger.json").write_text(json.dumps(img,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
print(json.dumps({"claims":len(p.claims),"sources":len(sources),"events":len(events),"relationships":len(rels),"ids":len(p.ids),"links":len(p.links)},indent=2))
