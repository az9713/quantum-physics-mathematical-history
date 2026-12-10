"""Public C38 source acquisition; record errors and page scopes separately."""
from pathlib import Path
import requests,concurrent.futures,json,hashlib,fitz
ROOT=Path(__file__).resolve().parents[1]
items=[
("fermi1934de","https://www.nssp.uni-saarland.de/lehre/Vorlesung/Kernphysik_SS19/History/Papers/Fermi_1.pdf"),
("fermi1934it","https://ipparco.roma1.infn.it/pagine/deposito/archivio/fermi/FB.pdf"),
("fermi1933","https://neutrino-history.in2p3.fr/wp-content/uploads/2023/03/1933_Fermi_Tentativo-di-una-teoria-dellemissione-dei-raggi-beta.pdf"),
("pauli1930","https://cds.cern.ch/record/83282/files/meitner_0393.pdf"),
("shull1949_UNUSED","https://invalid.invalid/")][:-1]
def run(x):
 name,url=x
 rec=dict(id=name,url=url)
 try:
  r=requests.get(url,timeout=45);rec.update(status=r.status_code,bytes=len(r.content))
  if r.ok and r.content[:4]==b"%PDF":
   p=ROOT/"sources"/"primary"/("ch38_"+name+".pdf");p.write_bytes(r.content)
   d=fitz.open(p);rec.update(sha256=hashlib.sha256(r.content).hexdigest(),pages=len(d),path=str(p.relative_to(ROOT)))
   (ROOT/"research"/("ch38-"+name+"-ocr.txt")).write_text("\n".join(pg.get_text() for pg in d),encoding="utf-8")
   for i,page in enumerate(d):page.get_pixmap(matrix=fitz.Matrix(1.4,1.4)).save(ROOT/"research"/f"ch38-{name}-pdf{i+1}.png")
  else:rec["scope"]="Not acquired; no original reading claimed"
 except Exception as e:rec["error"]=str(e)
 return rec
if __name__=="__main__":
 with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:out=list(ex.map(run,items))
 (ROOT/"research"/"ch38-acquisition.json").write_text(json.dumps(out,indent=2),encoding="utf-8")
 print(json.dumps(out,indent=2))
