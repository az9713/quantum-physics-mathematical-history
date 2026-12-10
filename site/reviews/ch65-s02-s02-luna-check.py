"""Independent spot-checks of the C65-S02 displayed massive-pion formulas."""
from __future__ import annotations
import hashlib, json, sys
from pathlib import Path
import sympy as s
import mpmath as mp

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "research"))
import chapter_navigation as nav

raw = (ROOT / "chapters/ch65-s02.html").read_bytes()
manifest = nav.load_manifest()
binding = nav.inspect(ROOT / "chapters/ch65-s02.html", manifest)
assert binding["navigation_stripped_sha256"] == "d47754da98a1f31d55a7d7699c949314ee50b0511553d258327a5168d68bbc5e"
assert binding["actual_raw_sha256"] == "b560ad9e8c7c7edfd64b2bf6662e25c591e2d2e56149c4f4a5042db93e9deb9f"

D, m, q, A, B, eps, t, u = s.symbols("D m q A B eps t u", nonzero=True)
a = (A/2 + (m-q/4)*B)/(D-1)
b = ((D-2)*A/(2*q) + (D/4-m/q)*B)/(D-1)
assert s.simplify(D*a+q*b-A-m*B) == 0
assert s.simplify(q*a+q*q*b-q*A/2-q*q*B/4) == 0

d = 4-2*eps
CA = (4*d*m-d*q-2*t)/(2*(d-1))
CB = (4*d*m**2-4*d*m*q+d*q**2+12*m**2-4*m*q-8*m*t+2*q*t)/(4*(d-1))
assert s.simplify(CA.subs(eps,0)-(8*m-2*q-t)/3) == 0
assert s.simplify(s.diff(CA,eps).subs(eps,0)-(4*m-q-2*t)/9) == 0
assert s.simplify(CB.subs(eps,0)-(14*m**2-10*m*q-4*m*t+2*q**2+q*t)/6) == 0
assert s.simplify(s.diff(CB,eps).subs(eps,0)-(q-4*m)*(q-4*m+2*t)/18) == 0

u_expr = 4*m-q-t
Ecross = (4*m**2-3*m*q)/9+(t**2+u_expr**2-2*q**2)/18
from_eps = lambda z: m*(4*m-z-2*q)/9+(z-4*m)*(z-4*m+2*q)/18
assert s.simplify(from_eps(t)+from_eps(u_expr)-Ecross) == 0

x, ss, tt = s.symbols("x s t", real=True)
uu = 4*x-ss-tt
K = ((ss-2*x)**2+(tt-2*x)**2+(uu-2*x)**2)/3
gamma = (s.Rational(1,3),s.Rational(2,3),-s.Rational(1,2),s.Integer(2))
l1,l2,l3,l4,L = s.symbols("l1 l2 l3 l4 L")
local_flow = -2*gamma[0]*(ss-2*x)**2-gamma[1]*((tt-2*x)**2+(uu-2*x)**2)-2*gamma[2]*x**2-2*gamma[3]*x*(ss-x)
poly = -8*x**2/s.Integer(9)+2*x*ss/3+(tt**2+uu**2-2*ss**2)/18-(K+2*x*ss-s.Rational(5,2)*x**2)*L
assert s.simplify(local_flow+2*(K+2*x*ss-s.Rational(5,2)*x**2)) == 0

# Independently substitute threshold kinematics into the full displayed A,
# including every nonzero subtracted bubble.
def amp(sv,tv,uv):
    kk=((sv-2*x)**2+(tv-2*x)**2+(uv-2*x)**2)/3
    cs=(sv**2-x**2)/2
    ct=(14*x**2+tv*(sv+2*tv)-2*x*(2*sv+5*tv))/6
    cu=(14*x**2+uv*(sv+2*uv)-2*x*(2*sv+5*uv))/6
    p=-8*x**2/s.Integer(9)+2*x*sv/3+(tv**2+uv**2-2*sv**2)/18-(kk+2*x*sv-s.Rational(5,2)*x**2)*L
    cc=2*l1*(sv-2*x)**2+l2*((tv-2*x)**2+(uv-2*x)**2)+2*l3*x**2+2*l4*x*(sv-x)
    bubble=0
    for ch,co in ((sv,cs),(tv,ct),(uv,cu)):
        if s.simplify(ch-4*x)==0: bubble += 2*co  # 16 pi^2 Jbar(4x)=2
    return s.expand(cc+p+bubble)
As=amp(4*x,0,0); Ac=amp(0,4*x,0)
assert s.simplify(3*As+2*Ac-x**2*(2*(20*l1+20*l2+5*l3+7*l4)+49-s.Rational(63,2)*L)) == 0
assert s.simplify(2*Ac-x**2*(4*(4*l1+4*l2+l3-l4)+4-3*L)) == 0

# On-shell local basis determinant and chiral-limit polynomial.
matrix=s.Matrix([[2,0,-8,8],[s.Rational(1,2),s.Rational(1,2),0,0],[0,0,0,2],[0,0,2,-2]])
assert matrix.det() == -4
assert s.simplify(2*(ss**2+tt**2+uu**2)/3+(tt**2+uu**2-2*ss**2)/18-(5*ss**2/9+13*(tt**2+uu**2)/18)) == 0

# Physical-parameter redefinition loop polynomial bridge.
Lm=s.symbols("Lm")
shift=(2*m*q-s.Rational(5,2)*m**2)*(1-Lm)
Ppre=-((q-2*m)**2+(t-2*m)**2+(u_expr-2*m)**2)*Lm/3 +m*(-q+s.Rational(7,6)*m)+Ecross+shift
Pshown=-8*m**2/9+2*m*q/3+(t**2+u_expr**2-2*q**2)/18-(((q-2*m)**2+(t-2*m)**2+(u_expr-2*m)**2)/3+2*m*q-s.Rational(5,2)*m**2)*Lm
assert s.simplify(Ppre-Pshown) == 0

# Check the stated below-threshold elementary integral independently.
for r in map(mp.mpf, ("0.01","0.2","0.8","0.999")):
    integ=-mp.quad(lambda z:mp.log(1-r+r*z*z),[0,1])
    closed=2-2*mp.sqrt((1-r)/r)*mp.atan(mp.sqrt(r/(1-r)))
    assert abs(integ-closed)<mp.mpf("1e-12")

result={"result":"PASS","raw_html_sha256":binding["actual_raw_sha256"],
        "science_html_sha256":binding["navigation_stripped_sha256"],
        "tensor_moments":"exact trace and P-double-contraction identities",
        "crossed_bubble":"exact d=4-2epsilon coefficients and epsilon-pole polynomial",
        "scale_cancellation":"exact symbolic cancellation",
        "threshold":"both isospin polynomials including nonzero crossed bubble",
        "physical_parameter_polynomial":"exact symbolic equality",
        "local_basis_determinant":str(matrix.det()),
        "bubble_integral_samples":4,
        "figure_sha256":hashlib.sha256((ROOT/"research/ch65-s02-bubble.svg").read_bytes()).hexdigest()}
(ROOT/"reviews/ch65-s02-s02-luna-check-results.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
print(json.dumps(result,indent=2))
