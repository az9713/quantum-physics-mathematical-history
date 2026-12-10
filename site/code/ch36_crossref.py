import requests,json,concurrent.futures
from pathlib import Path
D=['10.1103/PhysRevLett.26.832','10.1103/PhysRevLett.26.834','10.1016/0003-4916(72)90335-1','10.1016/0003-4916(72)90270-9','10.1016/0003-4916(73)90439-9','10.1016/0003-4916(73)90440-5','10.1016/0003-4916(73)90441-7','10.1007/BF02097001','10.1016/0375-9601(67)90193-4','10.1051/978-2-7598-0254-8.c011','10.1103/RevModPhys.85.1633','10.1063/1.1704156','10.1063/1.1704291','10.1063/1.1704798','10.1103/PhysRev.161.179','10.1103/PhysRev.150.321','10.1103/PhysRev.125.164','10.1103/PhysRev.150.327','10.1103/PhysRev.151.258']
def fetch(d):
 try:
  m=requests.get('https://api.crossref.org/works/'+d,timeout=12).json()['message']
  return {k:m.get(k) for k in ['DOI','title','author','page','volume','issue','published','relation','update-to','container-title']}
 except Exception as e:return {'DOI':d,'error':str(e)[:80]}
with concurrent.futures.ThreadPoolExecutor(3) as pool:rows=list(pool.map(fetch,D))
Path(__file__).resolve().parents[1].joinpath('research/ch36-crossref2.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2),'utf8')
for row in rows:print(row['DOI'],row.get('title'),row.get('page'))
