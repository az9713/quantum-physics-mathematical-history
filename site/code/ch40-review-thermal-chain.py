"""Independent comparisons for the thermal constants and two conventions for Fig.1."""
from pathlib import Path
import numpy as np, json, math
from scipy.integrate import quad
from scipy.fft import dst
from scipy.special import zeta
root=Path(__file__).resolve().parents[1]
D={}
for r in (2,3):
 for s in (-1,1):
  a=quad(lambda x:x**r*math.exp(-x)/(1+s*math.exp(-x)),0,np.inf,epsabs=1e-12,epsrel=1e-12)[0]
  b=math.factorial(r)*zeta(r+1)*(1 if s==-1 else 1-2**(-r))
  assert abs(a-b)<1e-12
  D[f'J{r}_{s}']=a
D['npi']=3*D['J2_-1']/(2*np.pi**2)
D['nN']=8*D['J2_1']/(2*np.pi**2)
D['A']=(3*D['J3_-1']+8*D['J3_1'])/(2*np.pi**2)
D['Api']=3*D['J3_-1']/(2*np.pi**2)
def run(L,h,steps):
 q=np.sin(np.pi*np.arange(1,L)/L);p=np.zeros(L-1)
 def acc():
  r=np.diff(np.r_[0,q,0]);return np.diff(r+.25*r*r)
 def energy():
  r=np.diff(np.r_[0,q,0]);return .5*(p@p+r@r)+(r**3).sum()/12
 H0=energy(); dmax=0;f=[];a=acc()
 w=2*np.sin(np.pi*np.arange(1,L)/(2*L))
 for n in range(steps+1):
  if n%(steps//3000)==0:
   e=.5*(dst(p,type=1,norm='ortho')**2+(w*dst(q,type=1,norm='ortho'))**2)
   assert abs(e.sum()-.5*(p@p+np.sum(np.diff(np.r_[0,q,0])**2)))<1e-13
   dmax=max(dmax,abs(energy()/H0-1));f.append(e[0]/H0)
  p+=.5*h*a;q+=h*p;a=acc();p+=.5*h*a
 return dict(H0=H0,max_sampled_drift=dmax,return_cycle=int(18000+10*np.argmax(f[1800:])),best_fraction=max(f[1800:]),min_fraction=min(f))
for L in [32,33]:
 for k in [1,2]: D[f'{L}_bonds_{k}']=run(L,math.sqrt(.125)/k,30000*k)
print(D)
(root/'research/ch40-review-thermal-chain.json').write_text(json.dumps(D,indent=2))
