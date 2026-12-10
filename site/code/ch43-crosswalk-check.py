# Symbolic checks for the author’s two normalization crosswalks.
import sympy as s
pi=s.pi
e,omega,P,R,B,phi=s.symbols('e omega P R B phi', positive=True)
q=s.sqrt(4*pi)*e
phi_hl=phi/s.sqrt(4*pi)
modern=s.simplify(q**4*phi_hl**2*P*R*B/(4*(2*pi)**4*omega**3))
gaussian=e**4*phi**2*P*R*B/(16*pi**3*omega**3)
assert s.simplify(modern-gaussian)==0
printed=e**2*phi**2*P*R*B/(8*pi**3*omega**3)
print('modern HL equals normalized Gaussian:',s.simplify(modern/gaussian))
print('literal Eq.56 / specified Gaussian:',s.factor(printed/gaussian))
# For an axially invariant integrand the unintegrated common azimuth is 2π.
assert s.simplify(gaussian/(2*pi*P*R))==e**4*phi**2*B/(32*pi**4*omega**3)
print('PASS; source comparison remains conditional on normalization conventions')
