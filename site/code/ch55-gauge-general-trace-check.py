import sympy as s
from sympy.physics.matrices import mgamma
g=[mgamma(0)]+[s.I*mgamma(i) for i in range(1,4)];g5=mgamma(5)
p=s.symbols('p0:4',real=True);q=s.symbols('q0:4',real=True);M=s.symbols('M',real=True)
for mu in range(4):
 for nu in range(4):
  S_mu=sum((q[a]*(g[a]*g[mu]-g[mu]*g[a])/2 for a in range(4)),s.zeros(4));S_nu=sum((q[a]*(g[a]*g[nu]-g[nu]*g[a])/2 for a in range(4)),s.zeros(4))
  Wm=-2*p[mu]*g5-S_mu*g5-2*s.I*M*g[mu]*g5
  Wn=-2*p[nu]*g5+S_nu*g5-2*s.I*M*g[nu]*g5
  expected=16*(p[mu]*p[nu]+M*M*int(mu==nu))+4*(sum(x*x for x in q)*int(mu==nu)-q[mu]*q[nu])
  assert s.simplify(s.trace(Wm*Wn)-expected)==0,(mu,nu)
print('all 16 traces PASS with arbitrary independent p and q components')
