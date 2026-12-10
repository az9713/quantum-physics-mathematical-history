from math import pi,exp,expm1
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import exp1
import json
M=0.5171248572817967;N=2;e=0.1
def beta(z):
 def integrand(s):
  def part(x):
   a=-s*x*(1-x)*z
   return 4*s*expm1(a)+exp(a)*s*s*(8*M*M+2*z)
  return N*exp(-s*M*M)*quad(part,0,1,epsabs=1e-11)[0]/(32*pi*pi*s**3)
 return quad(integrand,1,float('inf'),epsabs=1e-11)[0]
m2=brentq(lambda x:x-2*e*e*beta(-x),0.,.05)
leading=2*e*e*beta(0.)
assert m2<4*M*M and abs(m2-2*e*e*beta(-m2))<1e-11
print(json.dumps({'M':M,'N':N,'e':e,'pole_m2':m2,'leading_m2':leading,'threshold':4*M*M,'scope':'finite-cutoff parity-even leading-N quadratic pole'}))
