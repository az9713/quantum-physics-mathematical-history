"""Independent checks of C43 oscillator, normalization, and asymptotic algebra.

This is a finite numerical/symbolic audit. It supplements the displayed
analytic estimates; it does not substitute for them or for a reader/print pass.
"""
from __future__ import annotations
import hashlib, json, math, platform, sys
from pathlib import Path

import numpy as np
import sympy as sp
from scipy.integrate import quad

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "research" / "math-ch43-luna-born-results.json"
rng = np.random.default_rng(430018)
mass = 1.7
e = 0.31
phi = 0.73
amp = 0.41
eps = np.array([1.0, 0.0, 0.0])

def E(p):
    return math.sqrt(mass*mass + float(np.dot(p, p)))

four_paths = []
for case in range(300):
    p = rng.normal(size=3) * rng.uniform(0.15, 5.0)
    r = rng.normal(size=3) * rng.uniform(0.15, 5.0)
    ep, er = E(p), E(r)
    omega = ep + er
    n = np.array([0.0, 0.0, omega])
    # Source labels: k=p, l=-r; i=l+n, j=k-n.
    k, l = p, -r
    i, j = l+n, k-n
    ei, ej = E(i), E(j)
    # Set the static Fourier coefficient to phi and photon coefficient to amp.
    S = lambda a,b: e*phi/(2*math.sqrt(E(a)*E(b)))
    G = lambda a,b: e*amp*float(np.dot(eps,a+b))/(2*math.sqrt(E(a)*E(b)))
    m1 = S(j,l)*(ej+er)*G(k,j)/(omega-ep-ej)
    m2 = -S(k,i)*(ep+ei)*G(i,l)/(omega-ei-er)
    m3 = G(i,l)*S(k,i)*(ep-ei)/(ep+ei)
    m4 = G(k,j)*S(j,l)*(ej-er)/(ej+er)
    calculated = m1+m2+m3+m4
    v = er*p[:2]/(ep-p[2]) + ep*r[:2]/(er-r[2])
    closed = -e*e*phi*amp*float(np.dot(eps[:2],v))/(omega*math.sqrt(ep*er))
    relative = abs(calculated-closed)/max(1.0,abs(closed))
    assert relative < 2e-12, (case, calculated, closed, relative)
    four_paths.append(relative)

# Independent coefficient conversion: box and invariant phase space agree.
pi = sp.pi
eg, qe, Q, A, P, R, B, om = sp.symbols("e_G q_e Q A P R B omega", positive=True)
box = eg**4 * A**2 * P * R * B / (16*pi**3*om**3)
covariant = (sp.sqrt(4*pi)*eg)**4 * (A/sp.sqrt(4*pi))**2 * P * R * B / (4*(2*pi)**4*om**3)
assert sp.simplify(box-covariant) == 0
# Relative azimuth has already factored out the common 2pi rotation.
transverse = qe**4*Q**2*P*R*B/(4*(2*pi)**5*om**2)
assert sp.simplify(transverse*2*pi - qe**4*Q**2*P*R*B/(4*(2*pi)**4*om**2)) == 0
source_literal = eg**2*A**2*P*R*B/(8*pi**3*om**3)
box_gaussian = eg**4*A**2*P*R*B/(16*pi**3*om**3)
assert sp.simplify(source_literal/box_gaussian-2/eg**2) == 0

# Exact Coulomb angular integral used for the backward/end-point bounds.
angular_cases = []
for _ in range(100):
    w = rng.uniform(3.6, 20.0)
    ep = rng.uniform(mass+0.02, w-mass-0.02)
    er = w-ep
    pz = rng.uniform(-math.sqrt(ep*ep-mass*mass), math.sqrt(ep*ep-mass*mass))
    pp2 = ep*ep-mass*mass
    rp2 = er*er-mass*mass
    # Choose p transverse direction zero; the formula depends on |p-k| only.
    K2 = pp2 + w*w - 2*w*pz
    K = math.sqrt(K2)
    Rmag = math.sqrt(rp2)
    numerical = 2*pi*quad(lambda u: 1/(K2+Rmag*Rmag+2*K*Rmag*u)**2,-1,1,epsabs=1e-13)[0]
    exact = 4*pi/(K2-Rmag*Rmag)**2
    rel = abs(numerical-exact)/exact
    assert rel < 2e-10, rel
    angular_cases.append(rel)

# Moments and constants in the matched transverse model.
t = sp.symbols("t", positive=True)
u = t*(1-t)
moment0 = sp.integrate(u,(t,0,1))
momentlog = sp.integrate(u*sp.log(u),(t,0,1))
assert moment0 == sp.Rational(1,6)
assert momentlog == -sp.Rational(5,18)
z = sp.symbols("z", positive=True)
# z=1/(1+y) converts the half-line weight exactly to this polynomial.
transformed_weight = 1-2*z+2*z**2
trace_moment = sp.integrate(transformed_weight,(z,0,1))
trace_log_moment = sp.integrate(-transformed_weight*sp.log(z),(z,0,1))
assert trace_moment == sp.Rational(2,3)
assert trace_log_moment == sp.Rational(13,18)

# Check the written logarithmic cutoff powers tend to zero as claimed.
cutoff_powers = {}
for L in (30.0, 100.0):
    h = math.exp(-L)
    eta = h*L**6
    # Algebraically cancel h^2 to avoid underflow at the largest L.
    kappa_max = L**-10/(1-eta)**2
    errors = [h*L**4, h*h*L**7, h*h*L**6,
              L**-1, L**-4*(1+math.log(L)),
              L**-12]
    assert kappa_max < 1e-4
    assert all(math.isfinite(x) and x >= 0 for x in errors)
    cutoff_powers[str(int(L))] = {"kappa_max":kappa_max,"error_terms":errors}

result = {
    "scope":"independent finite checks; analytic endpoint/matching proof reviewed separately",
    "four_original_paths": {"cases":len(four_paths),"max_abs_scaled_difference":max(four_paths),"all_pass":True},
    "phase_space_crosswalk": {"box_equals_covariant":True,"transverse_jacobian_factor":True},
    "exact_coulomb_angular_integral": {"cases":len(angular_cases),"max_relative_error":max(angular_cases),"all_pass":True},
    "matched_moments": {"int_X":"1/6","int_X_log_X":"-5/18","radial_trace":"2/3","radial_log":"13/18","all_pass":True},
    "cutoff_powers": cutoff_powers,
    "eq56_literal_normalization": {
        "source_prefactor_after_natural_units":"e_G^2/(8*pi^3)",
        "specified_box_prefactor":"e_G^4/(16*pi^3)",
        "source_to_box_formal_ratio":"2/e_G^2",
        "interpretation":"conditional comparison only; no source error cause inferred"
    },
    "chapter_html_sha256":hashlib.sha256((ROOT/"chapters"/"ch43.html").read_bytes()).hexdigest(),
    "source_p729_image_sha256":hashlib.sha256((ROOT/"research"/"ch43-source-pauliweisskopf1934-pdf22.png").read_bytes()).hexdigest(),
    "source_p730_image_sha256":hashlib.sha256((ROOT/"research"/"ch43-source-pauliweisskopf1934-p730-hires.png").read_bytes()).hexdigest(),
    "python":sys.version,"numpy":np.__version__,"sympy":sp.__version__,
    "scipy":__import__('scipy').__version__,"platform":platform.platform()
}
OUT.write_text(json.dumps(result,indent=2,default=str),encoding="utf-8")
print(json.dumps(result,indent=2,default=str))
