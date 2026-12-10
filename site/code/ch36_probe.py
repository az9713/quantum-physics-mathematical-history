import requests,json,concurrent.futures
from pathlib import Path
B=Path(__file__).resolve().parents[1]
urls={'cu':'https://cnyangarchive.cuhk.edu.hk/About.aspx','iap':'https://archive.org/advancedsearch.php?q=title%3A%28%22physical+review%22%29+AND+year%3A1968&fl[]=identifier&rows=300&output=json','ias':'https://archive.org/advancedsearch.php?q=title%3A%28%22selected+papers%22%29+AND+creator%3A%28%22Yang%22%29&fl[]=identifier&rows=100&output=json','inspire':'https://inspirehep.net/api/literature/52772','gaudin':'https://integrability.org/1967.Gaudin.PLA.24.html'}
for d in ['10.1103/PhysRev.168.1920','10.1103/PhysRevLett.19.1312','10.1103/PhysRev.130.1605','10.1103/PhysRev.130.1616','10.1063/1.1664947','10.1007/BF01341708']:
 for label,base in [('oa','https://api.openalex.org/works/https://doi.org/'),('cr','https://api.crossref.org/works/')]:
  urls[label+d.split('/')[-1]]=base+d
def go(item):
 k,u=item
 try:
  r=requests.get(u,timeout=12);print(k,r.status_code,len(r.content))
  if r.ok:(B/'research'/('ch36-probe-'+k+'.txt')).write_bytes(r.content)
 except Exception as e:print(k,str(e)[:80])
with concurrent.futures.ThreadPoolExecutor(6) as pool:list(pool.map(go,urls.items()))
