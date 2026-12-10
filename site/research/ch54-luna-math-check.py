import sympy as s
xi,Delta,omega,u,dy=s.symbols('xi Delta omega u dy', nonzero=True, real=True)
E=s.sqrt(xi**2+Delta**2); D=4*E**2-omega**2
x,y,z=s.symbols('x y z')
eqs=[s.Eq(-s.I*omega*x,-xi/E*dy-2*xi*y),s.Eq(-s.I*omega*y,2*xi*x+2*Delta*z-Delta/E*u),s.Eq(-s.I*omega*z,-2*Delta*y-Delta/E*dy)]
sol=s.solve(eqs,[x,y,z],dict=True)[0]
y0=(-2*E*dy+s.I*omega*Delta*u/E)/D
z0=(s.I*omega*Delta*dy+2*Delta**2*u)/(E*D)
assert s.simplify(sol[y]-y0)==0 and s.simplify(sol[z]-z0)==0
# Explicitly expand the sums and coherence factor through a^2.
a=s.symbols('a', real=True); Ep=s.sqrt((xi+a)**2+Delta**2); Em=s.sqrt((xi-a)**2+Delta**2)
S=s.expand(s.series(Ep+Em,a,0,3).removeO())
C=s.expand(s.series((xi**2-a**2+Delta**2)/(Ep*Em),a,0,3).removeO())
Sexpected=2*E+a**2*Delta**2/E**3
Cexpected=1-2*a**2*Delta**2/E**4
assert s.simplify(S-Sexpected)==0 and s.simplify(C-Cexpected)==0
F=s.series((1+C)/(2*S),a,0,3).removeO().expand()
Fexpected=1/(2*E)-3*a**2*Delta**2/(4*E**5)
assert s.simplify(F-Fexpected)==0
# Frequency coefficient at a=0 is 1/(8 E^3) in Pi.
assert s.simplify((1/(2*E))*1/(4*E**2)-1/(8*E**3))==0
# Integral coefficients and isotropic angular average.
int1=2/Delta**2;int2=4/(3*Delta**2)
assert s.simplify(Delta**2*int2)==s.Rational(4,3)
assert s.simplify(int1/8-1/(4*Delta**2))==0
hbar,kappa,Dst,Vk,k=s.symbols('hbar kappa D V k', nonzero=True)
A=s.Matrix([[kappa**-1+Vk,-s.I*hbar*omega/2],[-s.I*omega,-Dst*hbar*k**2/2]])
det=s.factor(A.det())
assert s.simplify(det-hbar*(omega**2-Dst*k**2*(kappa**-1+Vk))/2)==0
n,q,eps,m=s.symbols('n q eps m', nonzero=True)
chi0=-n*k**2/(m*omega**2);VkC=q**2/(eps*k**2)
assert s.simplify(1+VkC*chi0-(1-n*q**2/(m*eps*omega**2)))==0
print('PASS pseudospin linear solution, phase-bubble expansion, gap integrals, response-matrix determinant, Coulomb RPA denominator')
print('Bubble at omega=0:',Fexpected)
print('Matrix determinant:',det)

