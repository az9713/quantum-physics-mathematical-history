import numpy as np,json,re,xml.etree.ElementTree as ET
from pathlib import Path
from scipy.optimize import brentq, root
from hashlib import sha256
D=json.loads(Path('book/research/ch36-results.json').read_text(encoding='utf8')); errs=[]; counts=0
num=re.compile(r'[-+]?\d+(?:\.\d+)?(?:[eE][-+]?\d+)?')
def pts(path):return np.array([float(s) for s in num.findall(path.get('d'))]).reshape(-1,2)
def xpair(g):return brentq(lambda x:x*np.tan(x)-g/4,0,np.pi/2-1e-12)
def roots(n,c,k0=None):
 q=2*np.pi*(np.arange(n)-(n-1)/2)/n
 def f(k):return k+2*np.arctan((k[:,None]-k[None,:])/c).sum(axis=1)/n-q
 res=root(f,q if k0 is None else k0,tol=1e-11)
 assert np.max(abs(f(res.x)))<3e-10
 return res.x
p=D['pair']['curves']; pairruns=[]
for row in p['data']:
 x=xpair(row['cL']); t=np.array(p['t']); y=np.cos(x*(2*t-1))**2/(.5+np.sin(2*x)/(4*x));errs.append(np.max(abs(y-np.array(row['probability']))));pairruns.append((t,y))
xs=np.array([xpair(g) for g in p['g']]); yy=1/(.5+np.sin(2*xs)/(4*xs)); contact=np.cos(xs)**2*yy; E=(2*xs/np.pi)**2
errs.extend([max(abs(contact-np.array(p['contact']))),max(abs(E-np.array(p['normalized_energy'])))])
r=D['roots']['curves']; rootruns=[];energyruns=[]
for row in r['finite']:
 n=row['N']; k=roots(n,2);errs.append(max(abs(k-np.array(row['k']))));rootruns.append((row['s'],k))
 energies=[]; guess=None
 for c in r['c_over_nu']:
  guess=roots(n,c,guess);energies.append(np.dot(guess,guess)/n)
 errs.append(max(abs(np.array(energies)-np.array(row['energy']))));energyruns.append((np.log10(r['c_over_nu']),energies))
for name,axes in [('pair',[(pairruns,(0,1,0,2.12)), ([(np.log10(p['g']),E),(np.log10(p['g']),contact)],(np.log10(.05),3,-.035,1.04))]),('roots',[(rootruns[::-1],(0,1,-2.05,2.05)),(energyruns+[([-1,2],[np.pi**2/3]*2)],(-1,2,0,3.53))])]:
 file=Path('book/figures/ch36-'+name+'.svg'); xml=ET.parse(file)
 for j,(runs,bounds) in enumerate(axes,1):
  ax=xml.find(f".//*[@id='axes_{j}']"); frame=pts(ax[0].find('{*}path')); x0,y0=frame.min(axis=0);x1,y1=frame.max(axis=0)
  lines=[g for g in ax if g.get('id','').startswith('line2d_')]; assert len(lines)==len(runs)
  for line,(xx,yy) in zip(lines,runs):
   path=line.find('{*}path'); v=pts(path) if path is not None else np.array([[float(u.get('x')),float(u.get('y'))] for u in line.findall('.//{*}use')]);a,b,c,d=bounds
   expected=np.stack((x0+(np.array(xx)-a)/(b-a)*(x1-x0),y1-(np.array(yy)-c)/(d-c)*(y1-y0)),axis=1)
   assert v.shape==expected.shape; errs.append(np.max(abs(v-expected))); counts+=len(v)
 print(name,'sha256',sha256(file.read_bytes()).hexdigest())
print('tested vertices',counts,'largest error across numeric values and SVG coordinates',max(errs))
