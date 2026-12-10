from scipy.integrate import quad
from math import pi,sqrt
M=.7;p=1.2;E=sqrt(M*M+p*p);W=.8
A=lambda t:t*t+E*E
B=lambda t:(t+W)**2+E*E
pion=lambda t:4*(t*(t+W)+E*E)/(A(t)*B(t))/(2*pi)
scalar=lambda t:4*(t*(t+W)+E*E-2*M*M)/(A(t)*B(t))/(2*pi)
vp=quad(pion,-float('inf'),float('inf'),epsabs=1e-11)[0]
vs=quad(scalar,-float('inf'),float('inf'),epsabs=1e-11)[0]
expected=8*M*M/(E*(W*W+4*E*E))
print('bubble difference',vp-vs,'expected',expected,'error',vp-vs-expected)
assert abs(vp-vs-expected)<1e-10
