"""Acquire public C31 originals; retain failures as evidence, never bypass access controls."""
from pathlib import Path
import requests, json, hashlib, concurrent.futures
ROOT=Path(__file__).resolve().parents[1]
BASE="https://electronicsandbooks.com/edt/manual/Magazine/P/Physical%20Review/"
items=[
("a1950","10.1103/PhysRev.79.350","https://harvest.aps.org/v2/journals/articles/10.1103/PhysRev.79.350/fulltext"),
("a1952","10.1103/PhysRev.86.694","https://harvest.aps.org/v2/journals/articles/10.1103/PhysRev.86.694/fulltext"),
("a1959","10.1103/PhysRev.115.2",BASE+"Physical%20Review%201957-1959/root/data/PhysRev%201957-1959/pdf/PR/v115/i1/PR_v115_p2_1.pdf"),
("ah1955","10.1103/PhysRev.100.675","https://harvest.aps.org/v2/journals/articles/10.1103/PhysRev.100.675/fulltext"),
("a1956","10.1103/PhysRev.102.1008","https://harvest.aps.org/v2/journals/articles/10.1103/PhysRev.102.1008/fulltext"),
("nas","secondary","https://www.nasonline.org/wp-content/uploads/2024/07/Anderson-Philip-1.pdf"),
]
def get(item):
 name,doi,url=item
 rec=dict(id=name,doi=doi,url=url)
 try:
  r=requests.get(url,timeout=50);rec.update(status=r.status_code,bytes=len(r.content))
  if r.ok and r.content[:4]==b"%PDF":
   p=ROOT/"sources"/"primary"/("ch31_"+name+".pdf");p.write_bytes(r.content)
   rec.update(path=str(p.relative_to(ROOT)),sha256=hashlib.sha256(r.content).hexdigest(),access="public original scan" if name!="nas" else "institutional retrospective biography")
  else:rec["access"]="Failed or non-PDF; no claim of page inspection"
 except Exception as e:rec["error"]=str(e)
 return rec
if __name__=="__main__":
 with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex: result=list(ex.map(get,items))
 (ROOT/"research"/"ch31-acquisition.json").write_text(json.dumps(result,indent=2),encoding="utf-8")
 print(json.dumps(result,indent=2))
