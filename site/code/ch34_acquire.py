import requests,concurrent.futures as cf,hashlib,fitz,json
from pathlib import Path
b=Path(__file__).resolve().parents[1]
r=b/'research'
p=b/'sources/primary'
urls={'ea75':'https://iopscience.iop.org/article/10.1088/0305-4608/5/5/017/pdf','ea76':'https://iopscience.iop.org/article/10.1088/0305-4608/6/10/022/pdf','ea85':'https://garfield.library.upenn.edu/classics1985/A1985APZ5700001.pdf','tal06':'https://annals.math.princeton.edu/wp-content/uploads/annals-v163-n1-p04.pdf','guerra':'https://arxiv.org/pdf/cond-mat/0205123','gt':'https://arxiv.org/pdf/cond-mat/0204280','chen':'https://arxiv.org/pdf/1402.5132','pan':'https://arxiv.org/pdf/1112.1003'}
for k,doi in [('sk75','PhysRevLett.35.1792'),('ks78','PhysRevB.17.4384'),('ap78','PhysRevLett.40.903'),('gauge','PhysRevB.18.4875'),('pari79','PhysRevLett.43.1754'),('pari83','PhysRevLett.50.1946'),('pari84','PhysRevLett.52.1156')]:
 urls[k]='https://harvest.aps.org/v2/journals/articles/10.1103/'+doi+'/fulltext'
def get(item):
 k,u=item;path=p/f'ch34_{k}.pdf';meta=dict(url=u)
 try:
  if not path.exists():
   a=requests.get(u,timeout=32);meta.update(status=a.status_code,mime=a.headers.get('Content-Type'))
   if a.content.startswith(b'%PDF'):path.write_bytes(a.content)
  if path.exists():
   d=fitz.open(path);meta.update(pages=len(d),sha256=hashlib.sha256(path.read_bytes()).hexdigest())
   (r/f'ch34-{k}.txt').write_text('\n'.join(x.get_text() for x in d),encoding='utf8')
   print(k,len(d),d[0].get_text()[:80].encode('ascii','ignore'),flush=True)
  else:print(k,meta,flush=True)
 except Exception as ex:meta.update(error=str(ex));print(k,str(ex),flush=True)
 return k,meta
if __name__=='__main__':
 with cf.ThreadPoolExecutor(7) as pool:acq=dict(pool.map(get,urls.items()))
 (r/'ch34-acquisition.json').write_text(json.dumps(acq,indent=2))
