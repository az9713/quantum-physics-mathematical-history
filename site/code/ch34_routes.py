from ch34_acquire import *
from bs4 import BeautifulSoup
other={'italy':'https://chimera.roma1.infn.it/ENZO/SISDIS/PAPERS/','italy2':'https://chimera.roma1.infn.it/ENZO/SISDIS/','skacademia':'https://www.academia.edu/13059496/Solvable_Model_of_a_Spin_Glass','iop':'https://iopscience.iop.org/article/10.1088/0305-4608/5/5/017','eden':'https://www.tcm.phy.cam.ac.uk/~mw141/Edwards_pubs_08.pdf','ea75view':'https://www.scribd.com/document/962490056/Edwards-1975','ks78alt':'https://chimera.roma1.infn.it/ENZO/SISDIS/PAPERS/sherrington_kirkpatrick_prb_17_1978_4384.pdf','ea75i':'https://archive.org/metadata/sim_journal-of-physics-f-metal-physics_1975-05_5_5','sk75i':'https://archive.org/metadata/sim_physical-review-letters_1975-12-29_35_26','ea76i':'https://archive.org/metadata/sim_journal-of-physics-f-metal-physics_1976-10_6_10','ea75o':'https://api.openalex.org/works/https://doi.org/10.1088/0305-4608/5/5/017','ea76o':'https://api.openalex.org/works/https://doi.org/10.1088/0305-4608/6/10/022'}
for k,u in urls.items():
 if 'harvest' in u:
  other[k+'aps']='https://journals.aps.org/'+('prl' if 'Lett' in u else 'prb')+'/pdf/'+u.split('articles/')[1].split('/fulltext')[0]
def probe(item):
 k,u=item
 try:
  a=requests.get(u,timeout=16);out=dict(name=k,url=u,status=a.status_code,size=len(a.content))
  if a.content[:4]==b'%PDF':
   (p/f'ch34_{k}.pdf').write_bytes(a.content);out.update(pages=len(fitz.open(stream=a.content,filetype='pdf')))
  elif 'json' in a.headers.get('content-type','') or 'archive.org' in u:
   j=a.json();out.update(oa=j.get('open_access'),pdf=[f['name'] for f in j.get('files',[]) if f.get('name','').endswith('.pdf') and not f.get('private')],urls=[f.get('pdf_url') for f in j.get('locations',[])])
  else:
   soup=BeautifulSoup(a.content,'html.parser');out.update(title=str(soup.title),links=[e.get('href') for e in soup.select('a[href]') if any(x in e.get('href','').lower() for x in ['.pdf','edwar','1975','sherring'])][:30])
  print(str(out).encode('ascii','ignore'),flush=True);return out
 except Exception as ex: print(k,str(ex),flush=True);return dict(url=u,error=str(ex))
if __name__=='__main__':
 with cf.ThreadPoolExecutor(10) as pool:res=list(pool.map(probe,other.items()))
 (r/'ch34-routes.json').write_text(json.dumps(res,indent=2))
