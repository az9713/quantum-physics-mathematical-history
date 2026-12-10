"""Independent finite/core mathematics checks. No author-module imports."""
from pathlib import Path
import json,hashlib,itertools
import numpy as np
from scipy.linalg import eigh,toeplitz
B=Path(__file__).resolve().parents[1];out={'sha256':hashlib.sha256((B/'chapters/ch35.html').read_bytes()).hexdigest(),'circle':[],'chain':[],'transfer':[],'szego':[]}
rng=np.random.default_rng(350035)
for n in range(2,9):
 for sample in range(3):
  edges=[(i,j,float(rng.uniform(0,1.5))) for i in range(n) for j in range(i+1,n) if rng.random()<.5]
  coef=np.zeros(n+1)
  for mask in range(1<<n):coef[mask.bit_count()]+=np.exp(-2*sum(k for i,j,k in edges if ((mask>>i)^(mask>>j))&1))
  roots=np.roots(coef[::-1]);err=float(max(abs(abs(roots)-1)));assert err<1e-7,(n,err)
  out['circle'].append({'n':n,'sample':sample,'edges':len(edges),'radial_error':err})
for n in [3,4,7,11]:
 for K in [.13,.5,1.1]:
  coef=np.zeros(n+1)
  for mask in range(1<<n):
   s=np.array([1-2*(mask>>i&1) for i in range(n)]);coef[mask.bit_count()]+=np.exp(K*np.sum(s*np.roll(s,1))-K*n)
  theta=2*np.arccos(np.sqrt(1-np.exp(-4*K))*np.cos((2*np.arange(1,n+1)-1)*np.pi/(2*n)))
  err=float(max(abs(np.polynomial.polynomial.polyval(np.exp(1j*theta),coef))));assert err<1e-9,(n,K,err)
  out['chain'].append({'n':n,'K':K,'zero_polynomial_error':err})
# Odd and even finite circumferences; direct transfer eigensystem vs spinor symbol.
for L in [3,4,5,6,7]:
 configurations=np.array(list(itertools.product([-1.,1.],repeat=L)))
 horizontal=np.sum(configurations*np.roll(configurations,1,axis=1),axis=1)
 for kh,kv in [(.8,.6),(.2,.3),(.5,.5*np.arcsinh(1/np.sinh(1))),(.01,1.2)]:
  T=np.exp(kh*(horizontal[:,None]+horizontal[None,:])/2+kv*(configurations@configurations.T));ev,V=eigh(T);p=V[:,-1]**2
  q=(2*np.arange(L)+1)*np.pi/L;z=np.exp(1j*q);t=np.arctanh(np.exp(-2*kv));c,s=np.cosh(kh),np.sinh(kh);C,S=np.cosh(2*t),np.sinh(2*t)
  Rh=np.array([[[c,1j*s/zz],[-1j*s*zz,c]] for zz in z]);Rv=np.array([[C,-1j*S],[1j*S,C]]);R=Rh@Rv@Rh
  D=1j*R[:,0,1];gam=np.arccosh((R[:,0,0]+R[:,1,1]).real/2)
  predlog=L*.5*np.log(2*np.sinh(2*kv))+.5*sum(gam);errlog=float(abs(predlog-np.log(ev[-1])));assert errlog<3e-12
  raw=-z*D/abs(D)
  for r in range(1,L):
   A=np.array([[np.mean(raw*z**(-(i-j))) for j in range(r)] for i in range(r)]);pred=np.linalg.det(A);exact=p@(configurations[:,0]*configurations[:,r]);err=float(abs(pred-exact));assert err<3e-11,(L,kh,kv,r,err)
   out['transfer'].append({'L':L,'kh':kh,'kv':kv,'r':r,'correlation_error':err,'pressure_error':errlog})
# Analytic complex zero-index Szego and inverse/cofactor check.
M=32768;q=2*np.pi*(np.arange(M)+.5)/M;z=np.exp(1j*q)
for ap,am in [([.2,.07],[-.3,.02]),([.1+.2j,-.04j],[.11-.17j,.03]),([-.5],[.6])]:
 symbol=np.exp(sum(a*z**(k+1) for k,a in enumerate(ap))+sum(a*z**(-k-1) for k,a in enumerate(am)))
 f=lambda k:np.mean(symbol*z**(-k));limit=np.exp(sum((k+1)*a*b for k,(a,b) in enumerate(zip(ap,am))))
 for n in [4,8,16,32]:
  A=toeplitz([f(k) for k in range(n)],[f(-k) for k in range(n)]);det=np.linalg.det(A);err=float(abs(det-limit))
  out['szego'].append({'n':n,'limit_error':err,'inverse_norm':float(np.linalg.norm(np.linalg.inv(A),2))})
  if n>=16:assert err<2e-12
  AA=toeplitz([f(k) for k in range(n+1)],[f(-k) for k in range(n+1)]);minor=toeplitz([f(k+1) for k in range(n)],[f(1-k) for k in range(n)]);lhs=np.linalg.det(minor);rhs=(-1)**n*np.linalg.det(AA)*np.linalg.inv(AA)[n,0];assert abs(lhs-rhs)<2e-13
(B/'reviews/ch35-review-check-results.json').write_text(json.dumps(out,indent=2));print(json.dumps({'sha256':out['sha256'],'circle_cases':len(out['circle']),'chain_cases':len(out['chain']),'transfer_correlations':len(out['transfer']),'transfer_error':max(x['correlation_error'] for x in out['transfer']),'szego_cases':len(out['szego'])},indent=2))
