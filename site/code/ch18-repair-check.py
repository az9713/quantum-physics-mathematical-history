"""Additional author checks for the C18 review repairs; not independent review.

All numbers are dimensionless with hbar=1. Quadratures test the conditional
state's complex phase and momentum, a non-position rank-one projection, the
non-Schwartz shear-domain example, and the historical phase normalization.
"""
from pathlib import Path
import json
import platform
import numpy as np
import scipy
from scipy.integrate import quad

ROOT = Path(__file__).resolve().parents[1]


def real_integral(f, lo=-np.inf, hi=np.inf):
    return quad(f, lo, hi, epsabs=3e-10, epsrel=3e-10, limit=300)[0]


def complex_integral(f):
    return (real_integral(lambda x: float(np.real(f(x))))
            + 1j*real_integral(lambda x: float(np.imag(f(x)))))


def gaussian(x, a, b, s, r):
    y = x-a
    return (2*np.pi*s*s)**(-.25)*np.exp(
        -(1-1j*r)*y*y/(4*s*s)+1j*b*y)


s, d, g = 1.1, .7, 1.3
a, b, rs, rp = .4, .9, .7, -.4
psi = lambda x: gaussian(x, a, b, s, rs)
phi = lambda q: gaussian(q, 0., 0., d, rp)
chi = lambda x: gaussian(x, -.2, .5, .8, .6)
results = {"environment": {"python": platform.python_version(),
                           "numpy": np.__version__, "scipy": scipy.__version__},
           "units": "dimensionless, hbar=1",
           "tolerance": "quadrature epsabs/epsrel=3e-10",
           "conditional_checks": []}
alpha = (1-1j*rs)/(4*s*s)+g*g*(1-1j*rp)/(4*d*d)
for m in [-1.2, .1, 1.4]:
    vm = lambda x: np.sqrt(g)*psi(x)*phi(g*(m-x))
    pm = real_integral(lambda x: abs(vm(x))**2)
    state = lambda x: vm(x)/np.sqrt(pm)
    beta = (1-1j*rs)*a/(2*s*s)+1j*b+g*g*(1-1j*rp)*m/(2*d*d)
    mean = np.real(beta)/(2*np.real(alpha))
    variance = 1/(4*np.real(alpha))
    momentum_mean = -2*np.imag(alpha)*mean+np.imag(beta)
    momentum_variance = abs(alpha)**2/np.real(alpha)
    numerical_mean = real_integral(lambda x: x*abs(state(x))**2)
    numerical_xvar = real_integral(lambda x: (x-mean)**2*abs(state(x))**2)
    pstate = lambda x: -1j*(-2*alpha*x+beta)*state(x)
    numerical_pmean = complex_integral(lambda x: np.conj(state(x))*pstate(x))
    numerical_pvar = real_integral(lambda x: abs(pstate(x)-momentum_mean*state(x))**2)
    projection_probability = abs(complex_integral(
        lambda x: np.conj(chi(x))*state(x)))**2
    errors = [abs(mean-numerical_mean), abs(variance-numerical_xvar),
              abs(momentum_mean-numerical_pmean),
              abs(momentum_variance-numerical_pvar)]
    assert max(errors) < 2e-9
    assert 0 <= projection_probability <= 1
    results["conditional_checks"].append({
        "outcome": m, "density": pm, "mean": mean, "variance": variance,
        "momentum_mean": momentum_mean, "momentum_variance": momentum_variance,
        "rank_one_projection_probability": projection_probability,
        "max_moment_residual": max(errors)})

# Compare the same non-position joint projection using physical q and
# calibrated m integrals. The q route has no inserted Jacobian factor.
lo, hi = -1.2, .9
amplitude_q = lambda q: complex_integral(
    lambda x: np.conj(chi(x))*psi(x)*phi(q-g*x))
joint_q = real_integral(lambda q: abs(amplitude_q(q))**2, g*lo, g*hi)
joint_m = real_integral(
    lambda m: abs(complex_integral(
        lambda x: np.conj(chi(x))*np.sqrt(g)*psi(x)*phi(g*(m-x))))**2,
    lo, hi)
assert abs(joint_q-joint_m) < 2e-9
results["joint_projection"] = {"q_route": joint_q, "m_route": joint_m,
                               "absolute_residual": abs(joint_q-joint_m)}

# A normalized rational tail belongs to H1 intersect D(X), but is not Schwartz.
lam = .8
normalization = np.sqrt(2/np.pi)
rational = lambda x: normalization/(1+x*x)
derivative = lambda x: -2*normalization*x/(1+x*x)**2
bstate = lambda x: -1j*derivative(x)-lam*x*rational(x)
norm = real_integral(lambda x: abs(rational(x))**2)
x2 = real_integral(lambda x: x*x*abs(rational(x))**2)
p2 = real_integral(lambda x: abs(derivative(x))**2)
b2 = real_integral(lambda x: abs(bstate(x))**2)
assert max(abs(norm-1), abs(x2-1), abs(b2-p2-lam*lam*x2)) < 2e-9
grid = np.linspace(-4, 4, 1001)
step = 1e-5
f = lambda x: np.exp(-1j*lam*x*x/2)*rational(x)
transported = np.exp(1j*lam*grid*grid/2)*(-1j)*(f(grid+step)-f(grid-step))/(2*step)
residual = float(np.max(np.abs(transported-bstate(grid))))
assert residual < 2e-9
results["non_schwartz_shear"] = {"norm": norm, "x_second_moment": x2,
                                  "p_second_moment": p2, "B_second_moment": b2,
                                  "max_derivative_residual": residual}

# Historical coefficient beta, after conjugating Kennard's amplitude.
qi, phase_beta, phase_c = 1.6, .3, -.7
ks = qi/np.sqrt(2)
kr = -4*ks*ks*phase_beta
varp = (1+kr*kr)/(4*ks*ks)
actual = 2*varp*qi*qi
expected = 1+4*phase_beta*phase_beta*qi**4
assert abs(actual-expected) < 1e-12
results["kennard_reconstruction"] = {"q_i": qi, "phase_beta": phase_beta,
                                       "mean_p_after_conjugation": -phase_c,
                                       "r_after_conjugation": kr,
                                       "width_product_squared": actual,
                                       "formula": expected}
(ROOT/"research/ch18-repair-checks.json").write_text(
    json.dumps(results, indent=2)+"\n", encoding="utf8")
print(json.dumps(results, indent=2))
