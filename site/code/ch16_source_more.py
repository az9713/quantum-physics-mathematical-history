from pathlib import Path
import urllib.request,fitz,json,hashlib
root=Path('book/research/ch16-sources')
urls={'born1926b':'https://www.informationphilosopher.com/solutions/scientists/born/QMCollisions2_1926.pdf','born1926b-en':'https://www.neo-classical-physics.info/uploads/3/4/3/6/34363841/born_-_qm_for_collisions_ii.pdf'}
for n,u in urls.items():
 try:
  data=urllib.request.urlopen(u,timeout=30).read();p=root/(n+'.pdf');p.write_bytes(data);d=fitz.open(p);(root/(n+'.txt')).write_text('\n'.join(f'\n--- PDF PAGE {i+1} ---\n'+x.get_text() for i,x in enumerate(d)),encoding='utf8');print(n,len(d),hashlib.sha256(data).hexdigest())
 except Exception as e:print(n,str(e))
