import sympy as s
from sympy.physics.matrices import mgamma
g=[mgamma(0)]+[s.I*mgamma(i) for i in range(1,4)];g5=mgamma(5)
p=s.symbols('p0:4',real=True);q,M=s.symbols('q M',real=True)
for mu in range(4):
 for nu in range(4):
  S_mu=(g[0]*g[mu]-g[mu]*g[0])/2;S_nu=(g[0]*g[nu]-g[nu]*g[0])/2
  Wm=-2*p[mu]*g5-q*S_mu*g5-2*s.I*M*g[mu]*g5
  Wn=-2*p[nu]*g5+q*S_nu*g5-2*s.I*M*g[nu]*g5
  target=16*(p[mu]*p[nu]+M*M*int(mu==nu))+4*q*q*(int(mu==nu)-int(mu==0 and nu==0))
  assert s.simplify(s.trace(Wm*Wn)-target)==0,(mu,nu,s.simplify(s.trace(Wm*Wn)-target))
print('all 16 momentum-dependent W traces pass')
from math import pi,exp,expm1
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import exp1
import json
Lambda=1.; gc=4*pi*pi/Lambda**2; coupling=2*gc
def i1(m):return (Lambda**2*exp(-m*m/Lambda**2)-m*m*exp1(m*m/Lambda**2))/(16*pi*pi)
def i2(m):return exp1(m*m/Lambda**2)/(16*pi*pi)
m=brentq(lambda x:4*i1(x)-1/coupling,1e-10,3)
def beta(Q2):
 def fs(t):
  def fx(x):
   a=-t*x*(1-x)*Q2
   return 4*t*expm1(a)+exp(a)*t*t*(8*m*m+2*Q2)
  return exp(-t*m*m)*quad(fx,0,1,epsabs=1e-10)[0]/t**3/(32*pi*pi)
 return quad(fs,1/Lambda**2,float('inf'),epsabs=1e-10)[0]
vals={str(q):beta(q) for q in (0.,.1,1.)}
assert abs(vals['0.0']-4*m*m*i2(m))<1e-11
print(json.dumps({'M':m,'beta_per_flavor':vals,'zero_momentum_identity':'passed','regulator':'proper-time lower limit, transverse Euclidean response','scope':'specified one-loop parity-even finite-cutoff model'}))
