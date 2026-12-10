"""Lawful public-source fetch; no credentials or access-control workarounds."""
from pathlib import Path
import concurrent.futures,hashlib,json,urllib.request,urllib.error
B=Path(__file__).resolve().parents[1]
jobs=[
('pv1949','https://journals.aps.org/rmp/pdf/10.1103/RevModPhys.21.434','root-source-pv1949.pdf'),
('proca1936-metadata','https://api.crossref.org/works/10.1051/jphysrad:0193600708034700','root-source-proca1936-crossref.json')]
def fetch(job):
 name,url,file=job; row={'source':name,'url':url}
 try:
  req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0','Accept':'application/pdf,application/json;q=0.9,*/*;q=0.8'})
  with urllib.request.urlopen(req,timeout=20) as res:
   dat=res.read();row.update(status=res.status,final_url=res.url,content_type=res.headers.get('Content-Type'),bytes=len(dat))
  if name=='pv1949' and not dat.startswith(b'%PDF'):raise ValueError('Not a PDF')
  p=B/'research'/file;p.write_bytes(dat);row.update(path=p.relative_to(B).as_posix(),sha256=hashlib.sha256(dat).hexdigest())
  if name.endswith('metadata'):row['links']=json.loads(dat)['message'].get('link',[])
 except Exception as e:row['error']=str(e)
 return row
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:rows=list(pool.map(fetch,jobs))
(B/'research/root-primary-access-check.json').write_text(json.dumps(rows,indent=2)+'\n',encoding='utf-8')
print(json.dumps(rows))
