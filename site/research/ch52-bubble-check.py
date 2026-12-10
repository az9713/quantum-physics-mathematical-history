from scipy.integrate import quad
from math import pi
E=1.3; W=.8
fun=lambda p:4*(p*(p+W)+E*E)/((p*p+E*E)*((p+W)**2+E*E))/(2*pi)
val,err=quad(fun,-float('inf'),float('inf'),epsabs=1e-11)
expected=8*E/(W*W+4*E*E)
print(f'E={E} Omega={W} quadrature={val:.12f} exact={expected:.12f} diff={val-expected:.3e}')
assert abs(val-expected)<1e-10
