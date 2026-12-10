from pathlib import Path
import json,math,hashlib
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.linalg import eigh
B=Path(__file__).resolve().parents[1];out={'sha256':hashlib.sha256((B/'chapters/ch32.html').read_bytes()).hexdigest()}
gam=.8;D=1.;sig=lambda E:gam/np.pi*np.log(abs((E+D)/(E-D)))
ep=brentq(lambda E:E-sig(E),1+1e-12,4);zp=1/(1+gam/np.pi*(1/(ep-1)-1/(ep+1)))
mass=quad(lambda E:gam/(np.pi*((E-sig(E))**2+gam*gam)),-1,1,epsabs=1e-13,epsrel=1e-13,limit=500)[0]
assert abs(mass+2*zp-1)<1e-11
out['spectral']={'exterior_energy':ep,'exterior_weight_each':zp,'band_mass':mass}
out['thermal_kernel']=[]
for beta,t,D in [(1.,.1,3.),(1.,.5,3.),(2.,1.7,5.)]:
 kernel=lambda x:(np.exp(-x*t)+np.exp(-x*(beta-t)))/(1+np.exp(-beta*x))
 full=quad(kernel,0,np.inf,epsabs=1e-12)[0];theory=np.pi/(beta*np.sin(np.pi*t/beta));finite=quad(kernel,0,D,epsabs=1e-12)[0]
 bound=np.exp(-D*t)/t+np.exp(-D*(beta-t))/(beta-t)
 assert abs(full-theory)<1e-11 and abs(finite-full)<=bound+1e-12
 out['thermal_kernel'].append({'beta':beta,'time':t,'infinite_error':abs(full-theory),'cut_error':abs(finite-full),'bound':bound})
C=quad(lambda x:np.tanh(x)/x if x else 1,0,1,epsabs=1e-12)[0]+quad(lambda x:-2/(np.expm1(2*x)+2)/x,1,300,epsabs=1e-12)[0]
out['thermal_constant']=C;out['thermal_remainders']=[]
for a in [1.,2.,5.,10.]:
 value=quad(lambda x:np.tanh(x)/x if x else 1,0,a,epsabs=1e-12)[0];err=value-np.log(a)-C
 assert err>=-1e-14 and err<=np.exp(-2*a)/a+1e-14
 out['thermal_remainders'].append({'a':a,'error':err,'bound':np.exp(-2*a)/a})
def h(x):
 if x<.01:return 1/6-x*x/60+x**4/1008
 return (x/np.tanh(x/2)-2)/(4*np.sinh(x/2)**2)
Ctr=2*quad(lambda x:h(x)*np.log(x),0,100,epsabs=2e-11,points=[1])[0]
out['transport_log_constant']=Ctr
out['chains']=[]
for q,M in [(.5,5),(.8,12),(.95,8)]:
 ee=np.r_[[-(1+q)*q**n/2 for n in range(M)],0,[(1+q)*q**n/2 for n in range(M)]]
 ww=np.r_[[(1-q)*q**n/2 for n in range(M)],q**M,[(1-q)*q**n/2 for n in range(M)]]
 assert abs(sum(ww)-1)<1e-14
 H=np.diag(ee);basis=[];v=np.sqrt(ww);aa=[];bb=[]
 for n in range(len(ee)):
  basis.append(v);a=v@H@v;aa.append(a);r=H@v-a*v
  if n:r-=bb[-1]*basis[-2]
  # Reorthogonalize only to bound floating-point loss, independently of exact
  # recurrence proof. Compare against full star eigenvalues afterward.
  for old in basis:r-=old*np.dot(old,r)
  b=np.linalg.norm(r)
  if n==len(ee)-1:break
  bb.append(b);v=r/b
 Q=np.array(basis).T;T=np.diag(aa)+np.diag(bb,1)+np.diag(bb,-1)
 orth=np.linalg.norm([email omitted](len(ee)),2);res=np.linalg.norm(H@Q-Q@T,2);spec=np.max(abs(np.linalg.eigvalsh(T)-np.sort(ee)))
 assert orth<1e-12 and res<1e-12 and spec<1e-12
 out['chains'].append({'q':q,'M':M,'size':len(ee),'orthogonality':orth,'recurrence_residual':res,'spectrum_error':spec})
(B/'reviews/ch32-review-continuum-results.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
