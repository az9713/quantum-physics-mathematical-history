"""Finite-dimensional spin and continuum angular/overlap checks."""
from pathlib import Path
import json,numpy as np
from scipy.integrate import quad
from scipy.special import spherical_jn
s=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
I=np.eye(2); psi=np.array([0,1,-1,0])/np.sqrt(2)
rng=np.random.default_rng(8326);R={}
def check(key,value):
 e=float(abs(value));R[key]=max(R.get(key,0.),e);assert e<1e-9
for _ in range(50):
 a,b=rng.normal(size=2)
 D=np.array([a*np.kron(x,I)+b*np.kron(I,x) for x in s])
 v=D@psi
 check('singlet',np.linalg.norm(v@psi))
 check('spin',np.linalg.norm([email omitted]().T-(a-b)**2*np.eye(3)))
 k,K=rng.uniform(.2,1.7,size=2)
 f=-a/(1+1j*k*a)
 C=np.sqrt(K/(2*np.pi))
 g=lambda r:4*np.pi*C*np.exp(-K*r)*(r*np.sinc(k*r/np.pi)+f*np.exp(1j*k*r))
 J=quad(g,0,np.inf,complex_func=True,limit=300,epsabs=1e-12,epsrel=1e-12)[0]
 check('M1',J-4*np.pi*C*(1-a*K)/((K*K+k*k)*(1+1j*k*a)))
 d=quad(lambda r:4*np.pi*C*np.exp(-K*r)*r*r*spherical_jn(1,k*r),0,np.inf,limit=300,epsabs=1e-12,epsrel=1e-12)[0]
 check('E1',d-8*np.pi*C*k/(K*K+k*k)**2)
print(R)
(Path(__file__).resolve().parents[1]/'research/ch39-review-spin.json').write_text(json.dumps(R,indent=2))

