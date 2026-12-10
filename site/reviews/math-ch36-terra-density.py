import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import quad
from hashlib import sha256
from pathlib import Path
from math import pi,cosh,exp
c=1.3;Q=1.1;B=.85
P=lambda s,x:s/(pi*(s*s+x*x))
for n in [32,64,128]:
 t,w=leggauss(n); p=Q*t;x=B*t;wp=Q*w;wx=B*w
 A=P(c/2,p[:,None]-x[None,:])*wx[None,:]
 D=P(c/2,x[:,None]-p[None,:])*wp[None,:]
 E=P(c,x[:,None]-x[None,:])*wx[None,:]
 sig=np.linalg.solve(np.eye(n)+E-D@A,[email omitted](n,1/(2*pi)));rho=1/(2*pi)+A@sig
 print('quadrature n,masses,energy',n,np.dot(wp,rho),np.dot(wx,sig),np.dot(wp,rho*p*p))
for xi in [0,.5,2,5]:
 def S(x):return 1/(2*c*cosh(pi*x/c)) if abs(x)<250*c/pi else 0
 v=2*quad(lambda x:S(x)*np.cos(xi*x),0,100,epsabs=1e-13)[0]
 print('full-line transform xi,numerical,exact',xi,v,1/(2*cosh(c*xi/2)))
print('hash',sha256(Path('book/chapters/ch36.html').read_bytes()).hexdigest())
