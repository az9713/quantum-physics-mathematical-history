import concurrent.futures,requests,subprocess
from pathlib import Path
root=Path('book/research')
def fetch(i):
 try:
  u=f'https://www.e-periodica.ch/download/hpa-001:1939:12::{i}/pdf?bot=1'; r=requests.get(u,timeout=20);p=root/f'ch43-source-meeting1939-candidate-{i}.pdf';p.write_bytes(r.content)
  if r.content[:4]!=b'%PDF': return (i,'not_pdf')
  t=subprocess.run(['pdftotext','-layout',str(p),'-'],capture_output=True,text=True,encoding='utf-8',errors='replace').stdout
  if 'Fierz' in t or 'FIERZ' in t: return (i,'MATCH',t[-4000:])
  return (i, 'no')
 except Exception as e:return(i,str(e))
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
 for result in pool.map(fetch,range(631,640)):
  if result[1]!='no':print(result)
