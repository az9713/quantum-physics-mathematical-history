"""C21 supplementary public source acquisition; image inspection remains manual."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import hashlib,json
import requests,fitz
R=Path(__file__).resolve().parents[1]/'research'
leads={
 'street1937':'http://hep.ucsb.edu/courses/ph225a/street_stevenson_muon.pdf',
 'blackett1933':'http://hep.ucsb.edu/courses/ph225a/blackettocchialini.pdf',
 'conversi1947':'http://hep.ucsb.edu/courses/ph225a/munotpi.pdf',
 'lattes1947':'http://kirkmcd.princeton.edu/examples/QED/lattes_nature_159_694_47.pdf',
 'yukawa1935':'http://web.ihep.su/dbserv/compas/src/yukawa35/eng.pdf',
 'conversi1947-erratum':'http://articles.adsabs.harvard.edu/pdf/1947PhRv...71..557C',
}
def one(kv):
 n,u=kv;p=R/f'ch21-{n}.pdf';o={'name':n,'url':u}
 try:
  if not p.exists():
   a=requests.get(u,timeout=20);o.update(status=a.status_code,bytes=len(a.content))
   if a.ok and a.content.startswith(b'%PDF'):p.write_bytes(a.content)
  if p.exists():
   d=fitz.open(p);o.update(pages=len(d),sha256=hashlib.sha256(p.read_bytes()).hexdigest())
   (R/f'ch21-{n}.txt').write_text('\n\n'.join(f'PDF PAGE {i+1}\n'+x.get_text() for i,x in enumerate(d)),encoding='utf-8')
   for i,x in enumerate(d):x.get_pixmap(matrix=fitz.Matrix(1.6,1.6)).save(R/f'ch21-{n}-p{i+1}.png')
 except Exception as e:o['error']=str(e)
 return o
if __name__=='__main__':
 out=list(ThreadPoolExecutor(max_workers=6).map(one,leads.items()))
 (R/'ch21-supplementary-access.json').write_text(json.dumps(out,indent=2),encoding='utf-8');print(json.dumps(out,indent=2))
