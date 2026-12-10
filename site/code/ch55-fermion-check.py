import numpy as np, sympy as s
from sympy.physics.matrices import mgamma
from scipy.integrate import quad
ge=[mgamma(0)]+[s.I*mgamma(i) for i in range(1,4)]
g5=mgamma(5);one=s.eye(4);v=[s.Rational(1,3),s.Rational(-2,5),s.Rational(3,7),s.Rational(1,2)];M=s.Rational(7,5)
N=-s.I*sum((v[i]*ge[i] for i in range(4)),s.zeros(4))+M*one
for mu in range(4):
 for nu in range(4):
  val=s.trace(N*ge[nu]*g5*N*ge[mu]*g5-N*ge[nu]*N*ge[mu])
  assert s.simplify(val+8*M**2*int(mu==nu))==0
m=1.;cut=2.;numeric=quad(lambda r:r**3/(r*r+m*m)**2,0,cut)[0]/(8*np.pi**2)
exact=(np.log1p(cut*cut/m**2)-cut*cut/(cut*cut+m*m))/(16*np.pi**2)
assert abs(numeric-exact)<1e-13
print('all 16 Euclidean Dirac trace components PASS; radial cutoff integral',numeric,'analytic',exact)

