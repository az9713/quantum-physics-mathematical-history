"""Reproduce C31 public IA issue acquisition/extraction; preserve existing masters.
No private archive file is requested. Existing extracts are not regenerated."""
from pathlib import Path
import requests,fitz,json,hashlib
ROOT=Path(__file__).resolve().parents[1]
ITEMS=[
("a1950","sim_physical-review_1950-07-15_79_2",104,110,350),
("a1951","sim_physical-review_1951-09-15_83_6",182,183,1260),
("a1952","sim_physical-review_1952-06-01_86_5",34,41,694),
("ah1955","sim_physical-review_1955-10-15_100_2",235,241,675)]
records=[]
for name,ident,start,end,printed in ITEMS:
 rec=dict(id=name,identifier=ident,pdf_pages_one_based=[start,end],first_printed=printed)
 master=ROOT/"sources"/"primary"/("ch31_"+name+("_correct_issue.pdf" if name in ["a1951","ah1955"] else "_issue.pdf"))
 if not master.exists():
  data=requests.get("https://archive.org/metadata/"+ident,timeout=30).json()
  choices=[f for f in data.get("files",[]) if f["name"].endswith(".pdf") and not f.get("private")]
  if not choices:raise RuntimeError("No public PDF for "+ident)
  rec["url"]="https://archive.org/download/"+ident+"/"+choices[0]["name"]
  r=requests.get(rec["url"],timeout=120);r.raise_for_status()
  assert r.content[:4]==b"%PDF";master.write_bytes(r.content)
 rec["master_sha256"]=hashlib.sha256(master.read_bytes()).hexdigest()
 article=ROOT/"sources"/"primary"/("ch31_"+name+"_extract.pdf")
 if not article.exists():
  d=fitz.open(master);o=fitz.open();o.insert_pdf(d,from_page=start-1,to_page=end-1);o.save(article)
 rec["article_sha256"]=hashlib.sha256(article.read_bytes()).hexdigest()
 rec["inspection_limit"]="See source ledger; A51extract includes unrelated1261; extraction is not reading"
 records.append(rec)
(ROOT/"research"/"ch31-archive-reproduction.json").write_text(json.dumps(records,indent=2),encoding="utf-8")
print(json.dumps(records,indent=2))
