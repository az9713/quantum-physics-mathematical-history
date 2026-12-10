"""Public IA original-volume route and existing C38 extract audit.
Default audits retained unique extracts. --download-masters reproduces public source access
and creates missing extracts only; no existing source or reviewer master is overwritten.
"""
from pathlib import Path
import argparse,json,hashlib,requests,fitz
ROOT=Path(__file__).resolve().parents[1]
ITEMS=[
("ch38_chadwick1914","verhandlungen-der-deutschen-physikalischen-gesellschaft-vol-16",397,405),
("ch38_ellis_wooster1927","in.ernet.dli.2015.27087",126,140),
("ch38_hulme1931","dli.ernet.27027",412,437),
("ch38_sargent1933","in.ernet.dli.2015.534428",694,708),
("ch38_krp1935","sim_physical-review_1935-07-15_48_2",57,58),
("ch38_krp1936","sim_physical-review_1936-03-01_49_5",28,41),
("ch38_gamow_teller1936","sim_physical-review_1936-06-15_49_12",1,5)
]
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
 ap=argparse.ArgumentParser();ap.add_argument("--download-masters",action="store_true");args=ap.parse_args()
 records=[]
 for name,identifier,first,last in ITEMS:
  rec={"id":name,"identifier":identifier,"archive_url":"https://archive.org/details/"+identifier,"master_pdf_pages":[first,last]}
  target=ROOT/"sources/primary"/(name+".pdf")
  if args.download_masters:
   metadata=requests.get("https://archive.org/metadata/"+identifier,timeout=25)
   metadata.raise_for_status();d=metadata.json()
   (ROOT/"research"/(name+"-ia-metadata.json")).write_text(json.dumps(d,indent=2),encoding="utf-8")
   if str(d.get("metadata",{}).get("access-restricted-item","false")).lower()=="true":
    rec["access"]="Restricted metadata; no authenticated retrieval attempted";records.append(rec);continue
   files=[f for f in d.get("files",[]) if f.get("name","").endswith(".pdf") and not f.get("private")]
   if not files:rec["access"]="No public PDF in metadata";records.append(rec);continue
   preferred=next((f for f in files if f["name"]==identifier+".pdf"),files[0])
   url="https://archive.org/download/"+identifier+"/"+requests.utils.quote(preferred["name"])
   master=ROOT/"sources/primary"/(name+"_public_volume.pdf")
   if not master.exists():
    r=requests.get(url,timeout=90);r.raise_for_status();assert r.content.startswith(b"%PDF");master.write_bytes(r.content)
   rec.update(download_url=url,master_sha256=digest(master))
   if not target.exists():
    src=fitz.open(master);out=fitz.open();out.insert_pdf(src,from_page=first-1,to_page=last-1);out.save(target)
  if target.exists():
   rec.update(extract=str(target.relative_to(ROOT)),sha256=digest(target),pages=len(fitz.open(target)),scope="Page inspection is per source ledger; existence is not inspection.")
  else:rec["access"]="Extract absent; acquisition not claimed."
  records.append(rec)
 (ROOT/"research/ch38-archive-reproduction.json").write_text(json.dumps(records,indent=2),encoding="utf-8")
 print(json.dumps(records,indent=2))
if __name__=="__main__":main()
