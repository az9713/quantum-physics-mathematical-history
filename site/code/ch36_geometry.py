"""Reconstruct SVG data coordinates from each axes patch and the stated plot limits."""
from pathlib import Path
import numpy as np,json,re,xml.etree.ElementTree as ET,hashlib
B=Path(__file__).resolve().parents[1]
data=json.loads((B/'research/ch36-results.json').read_text('utf8'))
def numbers(node):
 return np.array([float(v) for v in re.findall(r'[-+]?\d+(?:\.\d+)?(?:e[-+]?\d+)?',node.get('d'))]).reshape(-1,2)
out={}
for name in ['roots','pair']:
 p=B/f'figures/ch36-{name}.svg';assert hashlib.sha256(p.read_bytes()).hexdigest()==data[name]['sha']
 spec=data[name]['curves'];xml=ET.parse(p)
 for j in [1,2]:
  ax=xml.find(f".//*[@id='axes_{j}']")
  rect=numbers(ax[0].find('{*}path'))
  x0,y1=rect.min(axis=0);x1,y0=rect.max(axis=0)
  if name=='pair' and j==1:
   bounds=[0,1,0,2.12];runs=[(spec['t'],v['probability'])for v in spec['data']]
  elif name=='pair':
   bounds=[np.log10(.05),3,-.035,1.04];runs=[(np.log10(spec['g']),spec[key])for key in ['normalized_energy','contact']]
  elif j==1:
   bounds=[0,1,-2.05,2.05];runs=[(r['s'],r['k'])for r in spec['finite'][::-1]]
  else:
   bounds=[-1,2,0,3.53];runs=[(np.log10(spec['c_over_nu']),r['energy'])for r in spec['finite']]+[([-1,2],[spec['bulk']]*2)]
  lines=[x for x in ax if x.get('id','').startswith('line2d_')];assert len(lines)==len(runs)
  a,b,c,d=bounds
  for line,(x,y) in zip(lines,runs):
   path=line.find('{*}path')
   pts=numbers(path) if path is not None else np.array([[float(u.get('x')),float(u.get('y'))] for u in line.findall('.//{*}use')])
   assert len(pts)==len(x)==len(y)
   assert np.all(pts.min(axis=0)>=[x0-1e-6,y1-1e-6]) and np.all(pts.max(axis=0)<=[x1+1e-6,y0+1e-6])
   err=np.abs((pts-[x0,y0])/[x1-x0,y1-y0]*[b-a,d-c]+[a,c]-np.array([x,y]).T)
   assert err.max()<5e-8
   out[name+'-'+line.get('id')]=[len(x),float(err.max())]
print(sum(n for n,e in out.values()),max(e for n,e in out.values()))
(B/'research/ch36-geometry.json').write_text(json.dumps(out,indent=2))

