"""Bounded public original retrieval retries, not acceptance of metadata as images."""
from pathlib import Path
import requests,concurrent.futures,hashlib,json,fitz
ROOT=Path(__file__).resolve().parents[1]
items=[
("pauli_inspire","https://inspirehep.net/files/ceda89eb81759764d867728e46fc3755"),
("pauli_commons","https://upload.wikimedia.org/wikipedia/commons/a/a8/Pauli_letter_collection%2C_letter_to_Lise_Meitner_4_December_1930.pdf?download=1"),
("pauli_cern","https://cds.cern.ch/record/83282/files/meitner_0393.pdf?download=1"),
("ellis_narod","https://acmephysics.narod.ru/b_r/ellis.zip"),
("ellis_royal","https://royalsocietypublishing.org/doi/pdf/10.1098/rspa.1927.0168"),
("pauli_lapp_links","https://lappweb.in2p3.fr/neutrinos/aplettre.html")]
def get(item):
 name,url=item
 rec=dict(id=name,url=url)
 try:
  r=requests.get(url,timeout=18,headers={"User-Agent":"Mozilla/5.0"});rec.update(status=r.status_code,bytes=len(r.content),type=r.headers.get("content-type"),final=r.url)
  if r.ok and r.content.startswith(b"%PDF"):
   p=ROOT/"sources"/"primary"/f"ch38_{name}.pdf";p.write_bytes(r.content)
   d=fitz.open(p);rec.update(path=str(p.relative_to(ROOT)),sha256=hashlib.sha256(r.content).hexdigest(),pages=len(d))
   for i,pg in enumerate(d):pg.get_pixmap(matrix=fitz.Matrix(1.5,1.5)).save(ROOT/"research"/f"ch38-{name}-pdf{i+1}.png")
  elif r.ok and r.content[:2]==b"PK":
   import zipfile,io
   z=zipfile.ZipFile(io.BytesIO(r.content));rec["members"]=z.namelist()
   for i,n in enumerate(z.namelist()):
    data=z.read(n)
    if data.startswith(b"%PDF"):
     p=ROOT/"sources"/"primary"/f"ch38_ellis1927_{i}.pdf";p.write_bytes(data)
     d=fitz.open(p);rec.update(path=str(p.relative_to(ROOT)),sha256=hashlib.sha256(data).hexdigest(),pages=len(d))
     for j,pg in enumerate(d):pg.get_pixmap(matrix=fitz.Matrix(1.3,1.3)).save(ROOT/"research"/f"ch38-ellis1927-pdf{j+1}.png")
  elif name=="pauli_lapp_links":
   from bs4 import BeautifulSoup
   rec["links"]=[a.get("href") for a in BeautifulSoup(r.text,"html.parser").find_all(["a","img"])]
 except Exception as e:rec["error"]=str(e)
 return rec
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:out=list(ex.map(get,items))
(ROOT/"research"/"ch38-source-retry.json").write_text(json.dumps(out,indent=2),encoding="utf-8")
print(json.dumps(out,indent=2))
