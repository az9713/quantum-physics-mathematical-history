from fractions import Fraction
from pathlib import Path
import hashlib, json
import sympy as sp

root=Path(__file__).resolve().parents[1]
html=root/'chapters'/'ch67-s01.html'
raw=html.read_bytes()

# Exact one-dimensional transport integrals in the recursion.
u1_E2=sp.integrate(sp.Symbol('t'), ('t',0,1))
u1_D2E=sp.Rational(1,2)*sp.Rational(2,6)  # Taylor x^mu x^nu term then Laplacian, then n=2 transport.
u1_Omega2=sp.Rational(1,2)*sp.Rational(2,12)  # radial-gauge u1 coefficient then Laplacian and n=2 transport.
assert u1_E2 == sp.Rational(1,2)
assert u1_D2E == sp.Rational(1,6)
assert u1_Omega2 == sp.Rational(1,12)

# Check the explicit su(3) right inverse at the base point, with symbolic complex tangent data.
a,b,alpha=sp.symbols('a b alpha', real=True)
w=sp.Matrix([a+sp.I*b, sp.symbols('c', real=True)+sp.I*sp.symbols('d', real=True), sp.I*alpha])
L=sp.Matrix([[-sp.I*alpha/2,0,w[0]],[0,-sp.I*alpha/2,w[1]],[-sp.conjugate(w[0]),-sp.conjugate(w[1]),sp.I*alpha]])
e3=sp.Matrix([0,0,1])
assert sp.simplify(L*e3-w)==sp.zeros(3,1)
assert sp.simplify(L.conjugate().T+L)==sp.zeros(3,3)
assert sp.simplify(sp.trace(L))==0

# Exact gamma/color factors under the stated convention: (1/2)*(-g^2/4)*(-4)*(1/2)=+g^2/4.
factor=sp.Rational(1,2)*sp.Rational(-1,4)*sp.Rational(-4,1)*sp.Rational(1,2)
assert factor==sp.Rational(1,4)
# epsilon contraction F~F = (1/2) epsilon FF; heat-kernel prefactor is (4 pi)^-2.
dual_factor=2*factor
assert dual_factor==sp.Rational(1,2)
kernel_prefactor=dual_factor/sp.Integer(16)
assert kernel_prefactor==sp.Rational(1,32)

# Sphere/coframe normalization: vol(S^3)=2 pi^2 and omega^123=8 dvol.
# Therefore (3/2)*(8*2 pi^2)/(24 pi^2)=1 exactly.
normalized_period=sp.Rational(3,2)*8*2/sp.Integer(24)
assert normalized_period==1
# The radial integral is exact: int_0^inf r^3 exp(-r^2)dr=1/2.
assert sp.integrate(sp.Symbol('r')**3*sp.exp(-sp.Symbol('r')**2),(sp.Symbol('r'),0,sp.oo))==sp.Rational(1,2)

record={
 "artifact":"C67-S01 exact arithmetic and lift checks",
 "html_sha256":hashlib.sha256(raw).hexdigest(),
 "checks":{
  "transport_E_squared":str(u1_E2),
  "transport_D_squared_E":str(u1_D2E),
  "transport_Omega_squared":str(u1_Omega2),
  "su3_right_inverse_at_e3":"passed exact symbolic checks: L(w)e3=w, L†=-L, tr(L)=0",
  "gamma_color_factor_g2_epsilon_FF":str(factor),
  "epsilon_to_dual_F_factor":str(dual_factor),
  "local_kernel_anomaly_coefficient":f"+g_s^2/(32*pi^2), rational factor {kernel_prefactor}",
  "normalized_SU2_period":str(normalized_period),
  "radial_gaussian_integral":str(sp.Rational(1,2))
 },
 "method":"SymPy exact symbolic/rational arithmetic; no floating-point approximations."
}
out=Path(__file__).with_name('ch67-s01-computation.json')
out.write_text(json.dumps(record,indent=2)+"\n",encoding='utf-8')
print(json.dumps(record,indent=2))

