"""Map deposited vector vertices back through the labels' actual calibration."""
import numpy as np, math as m, mpmath as mp, re, json, hashlib
import xml.etree.ElementTree as ET
from pathlib import Path
from scipy.integrate import quad
root=Path(__file__).resolve().parents[1];R={}
mp.mp.dps=26
from scipy.special import gammainc
def model(name,i,j,t):
 if name=='moderation':
  n=[5,10,20][j]
  return t**(n-1)*m.exp(-t)/m.factorial(n-1)
 if name=='scattering':
  if i==0:return 1-m.tan(t)/t
  x=1.45;a=1-m.tan(x)/x;re=1-1/(a*x*x)-1/(3*a*a)
  p=m.hypot(t,x)
  if j==0:return m.sin(m.atan2(t*m.sin(p)/p,m.cos(p))-t)**2
  return t*t/((1/a-(re*t*t/2 if j==2 else 0))**2+t*t)
 if name=='bound-proton':
  def part(n):
   if t<=n:return 0
   y=m.sqrt(t);z=m.sqrt(t-n)
   return (gammainc(n+1,(y+z)**2)-gammainc(n+1,(y-z)**2))/t
  return sum(map(part,range(4))) if j==4 else part(j)
 raise ValueError(name)
for f in sorted((root/'figures').glob('ch39-*.svg')):
 name=f.stem[5:];doc=ET.parse(f);res=[];R[name]=dict(sha=hashlib.sha256(f.read_bytes()).hexdigest(),lines=res)
 for i,ax in enumerate([el for el in doc.findall('.//{*}g') if el.get('id','').startswith('axes_')]):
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
  paths=[a for a in ax.findall('.//{*}path') if a.get('clip-path') and re.search('#(78d8e8|ffc56c|b7a1ff|e998b7|e5eaf2)',a.get('style',''))]
  for j,path in enumerate(paths):
   vals=[]
   pts=[((float(x)-x0)/sx,(float(y)-y0)/sy) for x,y in re.findall(r'[ML]\s+([0-9.\-]+)\s+([0-9.\-]+)',path.get('d'))]
   if name=='moderation' and not i:
    if j==27:assert max(abs(t-10) for t,y in pts)<1e-6;continue
    assert abs((max(t for t,y in pts)+min(t for t,y in pts))/2-j)<1e-6
    vals.append(abs(sy*(max(y for t,y in pts)-m.exp(-10)*10**j/m.factorial(j))))
   else:
    for t,y in pts:
     if name=='scattering' and not i and j==1:assert abs(t-m.pi/2)<1e-7;continue
     if name=='moderation' and not i:continue
     if name=='scattering' and not i and abs(y)>12:continue
     vals.append(abs(sy*(y-model(name,i,j,t))))
   if vals:res.append([i,j,len(vals),float(max(vals))])
print([(k,len(v['lines']),max(a[-1] for a in v['lines'])) for k,v in R.items()])
(root/'research/ch39-review-svg.json').write_text(json.dumps(R,indent=2),'utf8')
assert sum(len(v['lines']) for v in R.values())==39 and max(a[-1] for v in R.values() for a in v['lines'])<.001

