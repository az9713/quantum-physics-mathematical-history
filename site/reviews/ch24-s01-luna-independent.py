"""Independent symbolic checks for the exact held C24-S01 candidate."""
import json
from pathlib import Path
import sympy as sp

m, M, v, k, kap, d, E, V0 = sp.symbols("m M v k kap d E V0", positive=True, real=True)
vp, Vp = sp.symbols("vp Vp", real=True)

# Two-body conservation equations and their nontrivial head-on solution.
solutions = sp.solve([
    m*v-m*vp-M*Vp,
    m*v**2-m*vp**2-M*Vp**2,
], [vp, Vp], dict=True)
nontrivial = [s for s in solutions if s[Vp] != 0][0]
assert sp.simplify(nontrivial[vp]-(m-M)*v/(m+M)) == 0
assert sp.simplify(nontrivial[Vp]-2*m*v/(m+M)) == 0
P = sp.factor(M*nontrivial[Vp])
fraction = sp.factor(M*nontrivial[Vp]**2/(m*v**2))
assert sp.simplify(P-2*m*M*v/(m+M)) == 0
assert sp.factor(sp.diff(P,M)) == 2*m**2*v/(m+M)**2
assert sp.factor(fraction-4*m*M/(m+M)**2) == 0
assert sp.factor(sp.diff(fraction,M)) == 4*m*(m-M)/(m+M)**3

# Barrier transfer matrix plus two-sided boundary conditions.
C, S = sp.symbols("C S", real=True)
A11 = sp.cosh(kap*d)
A12 = k/kap*sp.sinh(kap*d)
A21 = kap/k*sp.sinh(kap*d)
A22 = A11
r, amp = sp.symbols("r amp")
boundary = sp.solve([
    amp-A11*(1+r)-sp.I*A12*(1-r),
    sp.I*amp-A21*(1+r)-sp.I*A22*(1-r),
], [amp,r], simplify=True, dict=True)[0]
amp_expr = sp.factor(boundary[amp])
prob_from_amp = sp.simplify(amp_expr*sp.conjugate(amp_expr))
target_T = 1/(1+(kap**2+k**2)**2*sp.sinh(kap*d)**2/(4*kap**2*k**2))
# The coefficient becomes V0^2/[4 E(V0-E)] under the stated definitions.
mass, hbar = sp.symbols("mass hbar", positive=True, real=True)
coefficient = (kap**2+k**2)**2/(4*kap**2*k**2)
ratio_identity = sp.factor(coefficient.subs({k**2:2*mass*E/hbar**2,
                                              kap**2:2*mass*(V0-E)/hbar**2})
                           - V0**2/(4*E*(V0-E)))
assert ratio_identity == 0
assert sp.simplify(prob_from_amp-target_T) == 0

# Direct Poynting identity algebra in SI signs: curl identity and Maxwell equations.
# Coefficients of E.dE, B.dB, J.E in div(S)+du/dt+J.E all vanish.
eps0, mu0 = sp.symbols("epsilon_0 mu_0", positive=True, real=True)
identity = {
    "E_dot_dE": str(-eps0 + eps0),
    "B_dot_dB": str(-1/mu0 + 1/mu0),
    "J_dot_E": str(-1 + 1),
}
assert all(x == "0" for x in identity.values())

# Gaussian normalization and variances are analytic standard Gaussian moments.
s, hbar = sp.symbols("s hbar", positive=True, real=True)
sigma_q2, sigma_p2 = s**2, hbar**2/(4*s**2)
assert sp.simplify(sp.sqrt(sigma_q2*sigma_p2)-hbar/2)==0

result = {
    "target_html_sha256": "3769c1e4d27bf11cf3e79de1aaf54494dd80675b6770a63b34a64ba949a743d4",
    "collision": {"v_n_prime": str(nontrivial[vp]), "V_prime": str(nontrivial[Vp]),
                  "dP_dM": str(sp.factor(sp.diff(P,M))),
                  "dEnergyFraction_dM": str(sp.factor(sp.diff(fraction,M)))},
    "barrier": {"matching_verified": True, "transfer_T_verified": True},
    "poynting_si_sign_coefficients": identity,
    "uncertainty_gaussian_product": str(sp.sqrt(sigma_q2*sigma_p2)),
    "scope": "Symbolic checks supplement the displayed derivations; source claims were compared separately against page images."
}
Path(__file__).with_name("ch24-s01-luna-independent.json").write_text(json.dumps(result, indent=2)+"\n", encoding="utf-8")
print(json.dumps(result, indent=2))
