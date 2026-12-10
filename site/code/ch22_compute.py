"""Reproduce C22 quantitative figures and author checks; dimensionless units.

Python 3, NumPy/SciPy/matplotlib. No measured constants or empirical data.
Integrals use energy/E_F or kinetic energy/(k_B T); all plots label units.
"""
from pathlib import Path
import hashlib
import itertools
import json
import math
import platform

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import scipy
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import expit, gamma

ROOT = Path(__file__).resolve().parents[1]
FIG = ROOT / "figures"
OUT = ROOT / "code" / "ch22-results.json"
plt.rcParams.update({
    "figure.facecolor": "#11161c", "axes.facecolor": "#11161c",
    "axes.edgecolor": "#b0bdcb", "text.color": "#e8edf3",
    "axes.labelcolor": "#e8edf3", "xtick.color": "#b0bdcb",
    "ytick.color": "#b0bdcb", "font.size": 11,
    "savefig.facecolor": "#11161c", "svg.fonttype": "none",
})
BLUE, GOLD, RED = "#8fd3ff", "#e8cb86", "#f28e82"
results = {
    "environment": {"python": platform.python_version(),
                    "numpy": np.__version__, "scipy": scipy.__version__,
                    "matplotlib": matplotlib.__version__},
    "units": "dimensionless; no external physical constants",
    "quadrature": {"epsabs": 2e-12, "epsrel": 2e-12,
                   "root_xtol": 2e-13},
    "figures": [], "checks": {},
}


def save(fig, name, definition):
    fig.tight_layout(pad=1.5)
    for ext in ["svg", "png"]:
        path = FIG / f"ch22-{name}.{ext}"
        fig.savefig(path, dpi=160)
    svg = FIG / f"ch22-{name}.svg"
    results["figures"].append({
        "path": str(svg.relative_to(ROOT)), "definition": definition,
        "sha256": hashlib.sha256(svg.read_bytes()).hexdigest(),
        "inspection": "pending actual image inspection",
    })
    plt.close(fig)


def integral(alpha, mu, temp):
    # Split at the edge; all integration pieces have smooth positive integrands.
    fn = lambda y: y ** alpha * expit((mu - y) / temp)
    edge = max(mu, 0.0)
    cuts = sorted(set([0.0, edge, max(edge + 40 * temp, 1.0)]))
    vals = [quad(fn, a, b, epsabs=2e-12, epsrel=2e-12, limit=300)
            for a, b in zip(cuts[:-1], cuts[1:])]
    tail = quad(fn, cuts[-1], np.inf, epsabs=2e-12, epsrel=2e-12)
    return sum(v[0] for v in vals) + tail[0]


def root_mu(theta):
    return brentq(lambda mu: 1.5 * integral(.5, mu, theta) - 1,
                  -max(100.0, 50 * theta), 3.0,
                  xtol=2e-13, rtol=1e-14)


def falling(alpha, r):
    return math.prod(alpha - j for j in range(r))


def sommerfeld_bound(alpha, t):
    a = 1 / (2 * t)
    e = [math.exp(-a) * math.factorial(r)
         * sum(a ** j / math.factorial(j) for j in range(r + 1))
         for r in range(4)]
    m5 = abs(falling(alpha, 5)) * .5 ** (alpha - 5)
    return (2 * m5 * t ** 6 + t * (2 * e[0]
            + (2 + 2 * abs(alpha)) * t * e[1] + t * t * e[2]
            + abs(falling(alpha, 3)) / 3 * t ** 3 * e[3]))


def mu4(theta):
    return 1 - np.pi ** 2 / 12 * theta ** 2 - np.pi ** 4 / 80 * theta ** 4


def mu_bound(theta):
    q = mu4(theta)
    sn = (q ** 1.5 + np.pi ** 2 / 8 * theta ** 2 / np.sqrt(q)
          + 7 * np.pi ** 4 / 640 * theta ** 4 * q ** -2.5)
    c0 = 3 / (2 * np.sqrt(2)) * (.5 - 1 / (np.e + 1))
    return (abs(sn - 1) + 1.5 * q ** 1.5
            * sommerfeld_bound(.5, theta / q)) / c0


fig, ax = plt.subplots(1, 2, figsize=(10, 4))
energy = np.linspace(0, 2, 500)
for t, col in zip([.03, .1, .3], [BLUE, GOLD, RED]):
    ax[0].plot(energy, expit((1 - energy) / t), color=col, label=f"kBT/mu = {t}")
ax[0].set(xlabel="Energy / mu", ylabel="Mean mode occupation", ylim=(-.02, 1.02))
ax[0].legend(fontsize=9)
f = np.linspace(0, 1, 300)
ax[1].plot(f, f * (1 - f), color=BLUE, label="Fermi: f(1-f)")
ax[1].plot(f, f, "--", color=GOLD, label="Poisson: f")
ax[1].set(xlabel="Mean occupation f", ylabel="Number variance")
ax[1].legend(fontsize=9)
save(fig, "occupation", "Equations22.4-22.5; fixed positive mu")

fig, ax = plt.subplots(1, 2, figsize=(10, 4))
s = np.arange(0, 31)
ax[0].plot(s, (s + 1) * (s + 2) / 2, "o", color=BLUE, ms=3, label="Exact Q(s)")
ax[0].plot(s, s * s / 2, color=GOLD, label="Leading s squared / 2")
ax[1].plot(s, (s + 1) * (s + 2) * (s + 3) / 6, "o", color=BLUE, ms=3,
           label="Exact cumulative capacity")
ax[1].plot(s, s ** 3 / 6, color=GOLD, label="Leading s cubed / 6")
for a in ax:
    a.set_xlabel("Shell index s = shifted energy / (h nu)")
    a.legend(fontsize=9)
ax[0].set_ylabel("States in shell")
ax[1].set_ylabel("States through shell")
save(fig, "trap", "Exact harmonic oscillator integer state counts; one internal state")

temps = np.geomspace(.02, 2, 100)
mus = np.array([root_mu(t) for t in temps])
pressures = np.array([integral(1.5, m, t) for m, t in zip(mus, temps)])
small = np.geomspace(.02, .1, 25)
small_mu = np.array([root_mu(t) for t in small])
errors = np.abs(small_mu - mu4(small))
bounds = np.array([mu_bound(t) for t in small])
assert np.all(errors <= bounds)
fig, ax = plt.subplots(1, 3, figsize=(13, 4))
ax[0].semilogx(temps, mus, color=BLUE, label="Exact integral root")
sel = temps <= .3
ax[0].semilogx(temps[sel], mu4(temps[sel]), "--", color=GOLD, label="Fourth order")
ax[0].set(xlabel="T / TF", ylabel="mu / EF")
ax[1].loglog(temps, pressures, color=BLUE, label="Exact pressure")
ax[1].loglog(temps, temps, "--", color=GOLD, label="Classical P = n kBT")
ax[1].axhline(.4, color=RED, ls=":", label="Zero T: 2/5")
ax[1].set(xlabel="T / TF", ylabel="P / (n EF)")
ax[2].loglog(small, errors, color=BLUE, label="Absolute mu error")
ax[2].loglog(small, bounds, "--", color=GOLD, label="Proved bound22.22")
ax[2].set(xlabel="T / TF (bound regime)", ylabel="Error in mu / EF")
for a in ax:
    a.legend(fontsize=8)
save(fig, "eos", "Quadrature and unique number-equation roots; fixed density; theta .02..2")


def fs_series(s, z, eta):
    return sum((-eta) ** (ell - 1) * z ** ell / ell ** s for ell in range(1, 100))


def virial_bound(x, eta):
    a, b, c, d = 2 ** -1.5, 3 ** -1.5, 2 ** -2.5, 3 ** -2.5
    d0 = 1 - 1 / (3 * np.sqrt(2))
    z0 = x + eta * a * x * x + (2 * a * a - b) * x ** 3
    rn = abs(z0 - eta * a * z0 * z0 + b * z0 ** 3 - x)
    rn += 4 / (3 * 4 ** 1.5) * z0 ** 4
    qz0 = z0 - eta * c * z0 * z0 + d * z0 ** 3
    polynomial = 1 + eta * c * x + (1 / 8 - 2 / 3 ** 2.5) * x * x
    return (abs(qz0 / x - polynomial)
            + (2 * rn / d0 + 4 / (3 * 4 ** 2.5) * (x / d0) ** 4) / x)


fig, ax = plt.subplots(1, 2, figsize=(10, 4))
xs = np.linspace(.005, .125, 100)
virial_checks = []
for eta, label, col in [(1, "Fermi", BLUE), (-1, "Bose", RED)]:
    zs = np.array([brentq(lambda z: fs_series(1.5, z, eta) - x,
                         0, .25, xtol=1e-14) for x in xs])
    ratios = np.array([fs_series(2.5, z, eta) / x for z, x in zip(zs, xs)])
    polynomials = 1 + eta * 2 ** -2.5 * xs + (1 / 8 - 2 / 3 ** 2.5) * xs ** 2
    err = np.abs(ratios - polynomials)
    bound = np.array([virial_bound(x, eta) for x in xs])
    assert np.all(err <= bound)
    ax[0].plot(xs, ratios, color=col, label=f"{label} exact")
    ax[0].plot(xs, polynomials, "--", color=GOLD, alpha=.7)
    ax[1].loglog(xs, err, color=col, label=f"{label} error")
    ax[1].loglog(xs, bound, "--", color=col, alpha=.7, label=f"{label} bound")
    virial_checks.append({"statistics": label, "max_z": float(max(zs)),
                          "max_error_to_bound": float(max(err / bound))})
ax[0].set(xlabel="Degeneracy x = n lambda cubed / g", ylabel="P / (n kBT)")
ax[1].set(xlabel="Degeneracy x", ylabel="Second-order virial error")
for a in ax:
    a.legend(fontsize=8)
save(fig, "virial", "Both statistics; x .005..1/8; series99-term tail below1e-60")

# Finite subset enumeration tests the trace and recurrence independently.
eps = np.array([0., .7, 1.4, 2.5, 3.1])
beta, z = .8, 2.3
canonical = [sum(np.exp(-beta * sum(eps[j] for j in comb))
                 for comb in itertools.combinations(range(len(eps)), n))
             for n in range(6)]
rec = [1.]
for n in range(1, 6):
    rec.append(sum((-1) ** (ell - 1) * sum(np.exp(-ell * beta * eps))
                   * rec[n - ell] for ell in range(1, n + 1)) / n)
trace = sum(canonical[n] * z ** n for n in range(6))
product = float(np.prod(1 + z * np.exp(-beta * eps)))
samples = []
for t in [.02, .05, .1, .5, 1., 2.]:
    mu = root_mu(t)
    number = 1.5 * integral(.5, mu, t)
    energy = 1.5 * integral(1.5, mu, t)
    samples.append({"theta": t, "mu_over_EF": mu,
                    "energy_over_nEF": energy,
                    "pressure_over_nEF": 2 * energy / 3,
                    "number_residual": abs(number - 1),
                    "mu4_error": abs(mu - mu4(t)),
                    "mu4_bound": mu_bound(t) if t <= .1 else None})
results["checks"] = {
    "finite_energies": eps.tolist(), "finite_beta": beta, "finite_z": z,
    "finite_trace_product_absolute_error": abs(trace - product),
    "canonical_recurrence_max_absolute_error": float(max(abs(np.array(rec) - canonical))),
    "root_samples": samples, "virial": virial_checks,
    "mu_bound_max_error_ratio": float(max(errors / bounds)),
    "second_virial_coefficient": 2 ** -2.5,
    "third_virial_coefficient": 1 / 8 - 2 / 3 ** 2.5,
    "sommerfeld_numerical_bounds": [],
}
for alpha in [.5, 1.5]:
    for t in [.02, .05, .1, .2, .5]:
        exact = integral(alpha, 1., t)
        approx = (1 / (alpha + 1) + np.pi ** 2 / 6 * alpha * t * t
                  + 7 * np.pi ** 4 / 360 * falling(alpha, 3) * t ** 4)
        bnd = sommerfeld_bound(alpha, t)
        assert abs(exact - approx) <= bnd
        results["checks"]["sommerfeld_numerical_bounds"].append({
            "alpha": alpha, "t": t, "absolute_error": abs(exact - approx),
            "bound": bnd})
assert abs(trace - product) < 1e-11
assert max(abs(np.array(rec) - canonical)) < 1e-12
OUT.write_text(json.dumps(results, indent=2), encoding="utf-8")
print(json.dumps(results["checks"], indent=2))
