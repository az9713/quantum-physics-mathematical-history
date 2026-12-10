from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import json,requests,fitz,hashlib
B=Path(__file__).resolve().parents[1]
items={'luders54':'https://gymarkiv.sdu.dk/MFM/kdvs/mfm%2020-29/mfm-28-5.pdf','jost57':'https://www.e-periodica.ch/download/hpa-001:1957:30::998/pdf?bot=1','vnpart1':'https://www.mathnet.ru/links/04cc3ddf8f2335ab9383410fa442a2a5/sm5424.pdf','jvnw34':'https://www.jstor.org/stable/pdf/1968117.pdf','ia35':'https://archive.org/metadata/sim_annals-of-mathematics_1934-01_35_1','ia35b':'https://archive.org/metadata/annals-of-mathematics_1934_35','hall57':'https://gymarkiv.sdu.dk/MFM/kdvs/mfm%2030-39/mfm-31-5.pdf'}
def get(kv):
 k,u=kv
 row=dict(key=k,url=u)
 try:
  p=B/f'sources/primary/ch45-{k}.pdf'
  if p.exists(): b=p.read_bytes()
  else:
   r=requests.get(u,timeout=25);b=r.content;row.update(status=r.status_code,final=r.url)
  row.update(size=len(b),sha=hashlib.sha256(b).hexdigest())
  if b.startswith(b'%PDF'):
   doc=fitz.open(stream=b,filetype='pdf');row.update(pages=len(doc),first=doc[0].get_text()[:300]);p.write_bytes(b)
   for pg in doc:pg.get_pixmap().save(B/f'research/ch45-{k}-{pg.number}.png')
  elif k.startswith('ia'):
   row.update(files=[(f['name'],f.get('private'))for f in r.json().get('files',[])if f['name'].endswith('.pdf')])
 except Exception as e:row.update(error=str(e))
 print(row,flush=True);return row
if __name__=='__main__':
 with ThreadPoolExecutor(7)as pool:(B/'research/ch45-access.json').write_text(json.dumps(list(pool.map(get,items.items())),indent=2))

