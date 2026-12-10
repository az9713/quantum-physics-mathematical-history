"""Map deposited vector vertices back through the labels' actual calibration."""
import numpy as np, math as m, mpmath as mp, re, json, hashlib
import xml.etree.ElementTree as ET
from pathlib import Path
from scipy.integrate import quad
root=Path(__file__).resolve().parents[1];R={}
mp.mp.dps=26
def factor(T,g):
 if g==0:return 1
 p=mp.sqrt(T*(T+2));h=mp.sqrt(1-g*g);y=g*(1+T)/p
 return float(4*(.04*p)**(2*h-2)*mp.exp(mp.pi*y)*abs(mp.gamma(h+1j*y)/mp.gamma(1+2*h))**2)
def weight(T,g,mass):
 return factor(T,g)*m.sqrt(T*(T+2))*(T+1)*(3-T)*m.sqrt(max(0,(3-T)**2-mass**2))
params=[(0,0),(.25,0),(.25,.3)]
norm=[quad(lambda u:weight((3-b)*m.sin(u)**2,a,b)*(3-b)*m.sin(2*u),0,m.pi/2,epsabs=1e-11)[0] for a,b in params]
def ordinate(name,ax,j,t):
 if name=='time':
  if not ax:return (1-m.cos(.4*t))/2 if j==0 else .04*t*t
  return 1 if j else quad(lambda y:(1-y/t)*m.exp(-y*y/2),0,t)[0]*m.sqrt(2/m.pi)
 if name=='spectrum':
  if ax:return m.log10(factor(t,[.1,.3,.6][j]))
  return weight(t,*params[j])/norm[j]
 if name=='endpoint':
  d=max(0,4-t)
  if ax and j:return m.hypot(m.sqrt(.7)*d,m.sqrt(.3)*max(0,d-.35))
  return m.sqrt(d*m.sqrt(max(0,d*d-[0,.2,.35][j]**2)))
 y=.6*m.hypot(1,t)/t
 a=float(t**1.6*mp.exp(mp.pi*y)*abs(mp.gamma(.8+1j*y))**2)
 b=t*(4.5+1.6*t)
 return 100*(b-a)/a if ax else [a,b][j]
for f in sorted((root/'figures').glob('ch38-*.svg')):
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
  paths=[a for a in ax.findall('.//{*}path') if a.get('clip-path') and re.search('#(5ed8cc|ef96a5|f6c86d)',a.get('style',''))]
  for j,path in enumerate(paths):
   vals=[]
   for X,Y in re.findall(r'[ML]\s+([0-9.\-]+)\s+([0-9.\-]+)',path.get('d')):
    t=(float(X)-x0)/sx
    if name=='time' and i:t=10**t
    if not (name=='time' and i and j):
     ar={'time':[np.linspace(0,10,600),np.geomspace(.1,50,500)],'endpoint':[np.linspace(3.2,4.05,700)]*2,'spectrum':[np.linspace(1e-7,3,700),np.linspace(.0001,4,600)],'original-shape':[np.linspace(.03,10,650)]*2}[name][i]
     nearest=ar[np.argmin(abs(ar-t))]
     if abs(nearest-t)<2e-6:t=float(nearest)
    vals.append(abs(float(Y)-y0-sy*ordinate(name,i,j,t)))
   res.append([i,j,len(vals),float(max(vals))])
print(R)
(root/'research/ch38-review-svg.json').write_text(json.dumps(R,indent=2),'utf8')
assert len(R)==4 and sum(len(k['lines']) for k in R.values())==18 and max(row[-1] for k in R.values() for row in k['lines'])<.001
