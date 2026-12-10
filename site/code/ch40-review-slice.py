"""Independent checks of the early kinematic and statistical slice."""
from pathlib import Path
from scipy.integrate import quad
import numpy as np, math as m, json
from scipy.special import gammaln,logsumexp
rng=np.random.default_rng(405022)
errors=[]
for mass in [0,.5,1.,10.]:
 for p in [.1,1.,5.]:
  E=m.hypot(mass,p)
  for b in [0.,.2,.86,.998]+([p/E] if mass else []):
   g=1/m.sqrt(1-b*b);a=b*E/p
   def D(u):return m.hypot(g*(u+a),m.sqrt(max(0,1-u*u)))
   def v(u):return g*(u+a)/D(u) if D(u)>1e-12 else 0.
   points=[-1,1] if a<=1+1e-14 else [-1,-1/a,1]
   for l,r in zip(points[:-1],points[1:]):
    I=quad(lambda u:g*(1+a*u)/D(u)**3,l,r,epsabs=2e-10,limit=300)[0]
    errors.append(abs(I-v(r)+v(l)))
   u=rng.uniform(-1,1)
   errors.append(abs((g*(E+b*p*u))**2-(p*D(u))**2-mass**2)/(1+g*g*E*E))
jac=[]
for n in range(2,11):
 mass=rng.uniform(.1,4,n)
 A=np.diag(1/mass[:-1])+np.ones((n-1,n-1))/mass[-1]
 jac.append(abs(np.linalg.det(A)**(-1.5)/(mass.prod()/mass.sum())**1.5-1))
phi=[]
for n in range(3,10):
 s=4.8
 def V(n,t):return t**(n-2)/(2*(4*m.pi)**(2*n-3)*m.factorial(n-1)*m.factorial(n-2))
 # Integrate the momentum of the remaining massless particle directly.
 val=quad(lambda p:p*V(n-1,s-2*m.sqrt(s)*p)/(4*m.pi**2),0,m.sqrt(s)/2)[0]
 phi.append(abs(val/V(n,s)-1))
f50=[]
for w in [2.5,3.,3.5,4.,5.]:
 n=np.arange(80)
 q=251*(w-2)**3/w
 def prob(h):
  l=n*m.log(q)-gammaln(3*n+h)
  return np.exp(l-logsumexp(l))
 p=prob(1.5)
 f50.append(dict(w=w,corrected=list(100*p[:8]),mean=n@p,literal20mean=n@prob(3)))
assert max(errors)<1e-7 and max(jac+phi)<1e-12
R=dict(boost=max(errors),determinant=max(jac),phase=max(phi),F50=f50)
print(R);(Path(__file__).resolve().parents[1]/'research/ch40-review-slice.json').write_text(json.dumps(R,indent=2),'utf8')
