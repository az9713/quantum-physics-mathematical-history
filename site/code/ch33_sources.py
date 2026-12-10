"""Acquire C33 public primary-source PDFs, record provenance, render pages.
Downloading and extracting text is not a claim of personal page inspection.
"""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import hashlib,json
import requests,fitz
R=Path(__file__).resolve().parents[1]/'research'
LEADS={
 'anderson1958':'https://www.lcf.institutoptique.fr/sites/default/files/2019-05/anderson_physrev58.pdf',
 'scaling1979':'https://users.ictp.it/~mkiselev/Problems/Club/abra1.pdf',
 'aizenman-molchanov1993':'https://projecteuclid.org/journals/communications-in-mathematical-physics/volume-157/issue-2/Localization-at-large-disorder-and-at-extreme-energies--An/cmp/1104253939.pdf',
 'abou-chacra1973':'https://iopscience.iop.org/article/10.1088/0022-3719/6/10/009/pdf',
}
def one(item):
 n,u=item;p=R/f'ch33-{n}.pdf';a={'name':n,'url':u}
 try:
  if not p.exists():
   r=requests.get(u,timeout=20);a.update(status=r.status_code,bytes=len(r.content))
   if r.ok and r.content.startswith(b'%PDF'):p.write_bytes(r.content)
  if p.exists():
   d=fitz.open(p);a.update(pages=len(d),sha256=hashlib.sha256(p.read_bytes()).hexdigest())
   (R/f'ch33-{n}.txt').write_text('\n\n'.join(f'PDF PAGE {i+1}\n'+x.get_text() for i,x in enumerate(d)),encoding='utf-8')
   for i,x in enumerate(d):x.get_pixmap(matrix=fitz.Matrix(1.8,1.8)).save(R/f'ch33-{n}-p{i+1}.png')
 except Exception as e:a['error']=str(e)
 return a
if __name__=='__main__':
 out=list(ThreadPoolExecutor(max_workers=4).map(one,LEADS.items()))
 (R/'ch33-source-access.json').write_text(json.dumps(out,indent=2),encoding='utf-8');print(json.dumps(out,indent=2))
