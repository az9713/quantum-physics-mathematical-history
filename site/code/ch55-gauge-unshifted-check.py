"""Independent quadrature of the unshifted momentum-space heat-kernel expansion."""
import numpy as np
from scipy.integrate import quad
from numpy.polynomial.hermite import hermgauss
from numpy.polynomial.legendre import leggauss
from math import pi,exp,sqrt
M=0.5171248572817967
h,hw=hermgauss(80);x,xw=leggauss(32);x=(x+1)/2;xw=xw/2

def beta_direct(q2):
 q=sqrt(q2)
 def fs(s):
  I0=(16*pi*pi*s*s)**-1
  contact=-4*s*I0
  transverse=16*(1/(2*s)+M*M)+4*q2
  J=0.
  for t,weight in zip(x,xw):
   # Integrate p0 in its original unshifted coordinates by Gauss-Hermite;
   # the remaining three Gaussian momenta are integrated analytically.
   e=np.exp(-2*sqrt(s)*(t-.5)*q*h-s*q2/4)
   ip0=np.dot(hw,e)/(2*pi*sqrt(s))
   iperp=(1/(2*sqrt(pi*s)))**3
   J+=weight*ip0*iperp*transverse
  return .5*exp(-s*M*M)*(contact+.5*s*s*J)/s
 return quad(fs,1,100,epsabs=2e-11,limit=250)[0]
for q,expected in [(0.,.00672146992658699),(.1,.006808788999532021),(1.,.007064137094408783)]:
 observed=beta_direct(q)
 print(q,observed,expected,abs(observed-expected))
 assert abs(observed-expected)<1e-10
