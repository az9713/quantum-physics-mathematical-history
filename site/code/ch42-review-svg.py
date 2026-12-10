from pathlib import Path
import math as m, re, json,hashlib,numpy as np
from scipy.special import expn, k1
import xml.etree.ElementTree as ET
root=Path(__file__).resolve().parents[1];R={}
def model(name,j,t):
 if name=='radial':
  T=[.5,1,2,3][j]
  def primitive(x):return 0 if x>=1 else .5*m.e*(1-x*x)*expn(2,1/(1-x*x))
  if abs(t)<1.e-7:return T*m.exp(1-1/(1-T*T)) if T<1 else 0
  return (primitive(abs(t-T))-primitive(t+T))/(2*t)
 if name=='correlation':return 0 if j else (1 if abs(t)<1e-7 else t*k1(t))
 return t if j else m.log10(m.hypot(1,m.sqrt(2)*10**(-t)))
for f in sorted((root/'figures').glob('ch42-*.svg')):
 name=f.stem[5:];doc=ET.parse(f);res=[];R[name]=dict(sha=hashlib.sha256(f.read_bytes()).hexdigest(),lines=res)
 ax=next(el for el in doc.findall('.//{*}g') if el.get('id')=='axes_1')
 def axis(q):
  cal=[]
  for a in ax.findall('.//{*}g'):
   if not a.get('id','').startswith(q+'tick_'):continue
   t=a.find('.//{*}text')
   if t is None: continue
   token=''.join(t.itertext()).strip().replace('−','-').split()[-1]
   cal.append([float(token),float(a.find('.//{*}use').get(q))])
  c=np.array(cal);return np.polyfit(c[:,0],c[:,1],1)
 sx,x0=axis('x');sy,y0=axis('y')
 paths=[a for a in ax.findall('.//{*}path') if a.get('clip-path') and 'stroke-width: 1.5' in a.get('style','')]
 for j,path in enumerate(paths):
  vals=[]
  for X,Y in re.findall(r'[ML]\s+([0-9.\-]+)\s+([0-9.\-]+)',path.get('d')):
   vals.append(abs(float(Y)-y0-sy*model(name,j,(float(X)-x0)/sx)))
  res.append([j,len(vals),float(max(vals))])
print(R)
(root/'research/ch42-review-svg.json').write_text(json.dumps(R,indent=2),'utf8')
assert len(R)==3 and sum(len(k['lines']) for k in R.values())==8 and max(row[-1] for k in R.values() for row in k['lines'])<.001

