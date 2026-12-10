from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import hashlib,requests,json,fitz,sys
B=Path(__file__).resolve().parents[1]
def get(item):
 name,url=item
 try:
  r=requests.get(url,timeout=22)
  info=[name,url,r.status_code,len(r.content),r.headers.get('Content-Type')]
  if r.content.startswith(b'%PDF'):
   d=fitz.open(stream=r.content,filetype='pdf')
   info.extend([len(d),hashlib.sha256(r.content).hexdigest(),d[0].get_text()[:160]])
   (B/'sources/primary'/('ch36-'+name+'.pdf')).write_bytes(r.content)
  else:info.append(r.text[:90])
  return info
 except Exception as e:return [name,url,str(e)[:140]]
def run(tag,queries):
 with ThreadPoolExecutor(max_workers=6) as pool:rows=list(pool.map(get,queries.items()))
 (B/'research'/('ch36-'+tag+'.json')).write_text(json.dumps(rows,indent=2,ensure_ascii=False),'utf8')
 for row in rows: print(row[0],row[2:6])
if __name__=='__main__':
 urls={'yang67west':'https://wucj.lab.westlake.edu.cn/teach/CNYang/Yang_PRL1967.pdf','bethe31':'https://archive.org/download/zeitschrift-fuer-physik-a-atoms-and-nuclei_1931_71/zeitschrift-fuer-physik-a-atoms-and-nuclei_1931_71.pdf','andrei':'https://arxiv.org/pdf/cond-mat/9408101'}
 for nm,id in [('y67','PhysRevLett.19.1312'),('y68','PhysRev.168.1920'),('ll63','PhysRev.130.1605'),('l63','PhysRev.130.1616'),('yy69','PhysRev.150.321')]:
  urls[nm+'harvest']='https://harvest.aps.org/v2/journals/articles/10.1103/'+id+'/fulltext'
  urls[nm+'aps']='https://journals.aps.org/'+('prl' if 'Lett' in id else 'pr')+'/pdf/10.1103/'+id
 run('access1',urls)
