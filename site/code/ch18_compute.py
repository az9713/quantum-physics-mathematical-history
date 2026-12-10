"""C18 exact-model numerical checks and quantitative figures.

Dimensionless checks use hbar=s=m=1 unless explicitly indicated.
Analytic proofs are in the chapter. Quadratures support those proofs.
Run from any working directory: python book/code/ch18_compute.py.
"""
import hashlib
import json
import platform
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import scipy
from scipy.integrate import quad

ROOT = Path(__file__).resolve().parents[1]
FIG = ROOT / "figures"
RESULT = {"units": "dimensionless: hbar=1, initial s=1",
          "environment": {"python": platform.python_version(),
                          "numpy": np.__version__, "scipy": scipy.__version__,
                          "matplotlib": matplotlib.__version__},
          "quadrature": {"epsabs": 2e-11, "epsrel": 2e-11},
          "gaussians": [], "checks": []}


def integral(f, lo=-np.inf, hi=np.inf):
    return quad(f, lo, hi, epsabs=2e-11, epsrel=2e-11, limit=500)[0]


def psi(x, r):
    return (2 * np.pi)**(-0.25) * np.exp(-(1 - 1j * r) * x*x / 4)


def transform(p, r):
    return (2 / np.pi)**0.25 / np.sqrt(1 - 1j*r) * np.exp(
        -p*p / (1 - 1j*r))


for r in [0., 2., -2.]:
    n = integral(lambda x: abs(psi(x, r))**2)
    x2 = integral(lambda x: x*x * abs(psi(x, r))**2)
    p2 = integral(lambda p: p*p * abs(transform(p, r))**2)
    cov = integral(lambda x: np.real(
        np.conj(x * psi(x, r)) * (r + 1j) * x / 2 * psi(x, r)))
    errs = []
    for p in [-2., -.5, 0., 1., 2.]:
        re = integral(lambda x: np.real(
            np.exp(-1j*p*x) * psi(x, r))) / np.sqrt(2*np.pi)
        im = integral(lambda x: np.imag(
            np.exp(-1j*p*x) * psi(x, r))) / np.sqrt(2*np.pi)
        errs.append(abs(re + 1j*im - transform(p, r)))
    assert abs(n - 1) < 1e-10
    assert abs(x2 - 1) < 1e-10
    assert abs(p2 - (1+r*r)/4) < 1e-10
    assert abs(cov - r/2) < 1e-10
    assert max(errs) < 1e-10
    RESULT["gaussians"].append({"r": r, "norm": n, "x_variance": x2,
                                "p_variance": p2, "covariance": cov,
                                "determinant": x2*p2-cov*cov,
                                "max_fourier_quadrature_error": max(errs)})

# Closed-form substitutions for the translated-pointer Gaussian example.
# These arithmetic checks are not independent bivariate quadratures.
s, d, g, rp = 1.3, .7, 1.8, -.6
eps2 = d*d/(g*g)
eta2 = g*g*(1+rp*rp)/(4*d*d)
ndcov = -rp/2
v = 1/(1/(s*s)+g*g/(d*d))
assert abs(eps2*eta2-ndcov*ndcov-.25) < 1e-13
RESULT["pointer_example"] = {"s": s, "d": d, "g": g,
                              "probe_chirp": rp, "epsilon_squared": eps2,
                              "eta_squared": eta2,
                              "noise_change_covariance": ndcov,
                              "noise_change_determinant": eps2*eta2-ndcov**2,
                              "unchirped_conditional_variance": v}

# Swap: initial centered unchirped Gaussians with equal unit widths.
RESULT["swap_example"] = {"epsilon": 0., "eta_squared": .5,
                           "noise_disturbance_product": 0.,
                           "cross_term_lhs": np.sqrt(.5),
                           "rhs": .5}
assert RESULT["swap_example"]["cross_term_lhs"] >= .5
RESULT["free_focus"] = {"r": -2., "tau": 2/5,
                        "variance_ratio": (1-2*(2/5))**2+(2/5)**2}
assert abs(RESULT["free_focus"]["variance_ratio"]-.2) < 1e-14

# A hard one-dimensional optical aperture. u=K*x, K=1; exact truncated
# second moment grows as (R-sin(2R)/2)/pi. This is not a finite-rms detector.
RESULT["hard_aperture"] = []
for rmax in [10., 30., 100.]:
    num = integral(lambda u: np.sin(u)**2/np.pi, -rmax, rmax)
    exact = (rmax - np.sin(2*rmax)/2)/np.pi
    assert abs(num-exact) < 2e-10
    RESULT["hard_aperture"].append({"R": rmax,
                                    "truncated_second_moment": num,
                                    "exact": exact})

plt.rcParams.update({"figure.facecolor": "#101722", "axes.facecolor": "#101722",
                     "text.color": "#e8edf5", "axes.labelcolor": "#e8edf5",
                     "xtick.color": "#c2cddd", "ytick.color": "#c2cddd",
                     "axes.edgecolor": "#63758b", "font.family": "DejaVu Serif",
                     "font.size": 11, "svg.fonttype": "none",
                     "svg.hashsalt": "ch18-exact-figures",
                     "savefig.facecolor": "#101722"})
colors = ["#80caff", "#ffca85", "#cdacff"]
fig, ax = plt.subplots(1, 3, figsize=(13.5, 4.15), layout="constrained")
x = np.linspace(-4.5, 4.5, 1000)
p = np.linspace(-4.5, 4.5, 1000)
tau = np.linspace(0., .9, 500)
ax[0].plot(x, abs(psi(x, 0))**2, color=colors[0], lw=2.6)
ax[0].text(-4.1, .35, "All three chirps", fontsize=11)
for r, color in zip([0., 2., -2.], colors):
    ax[1].plot(p, abs(transform(p, r))**2, color=color, lw=2.1,
               linestyle="--" if r == -2 else "-", label=f"r = {r:g}")
    ax[2].plot(tau, (1+r*tau)**2+tau*tau, color=color, lw=2.1,
               label=f"r = {r:g}")
ax[2].plot([.4], [.2], "o", color=colors[2])
ax[2].annotate("focus (0.4, 0.2)", (.4, .2), xytext=(.32, 1.6),
               arrowprops={"arrowstyle": "->", "color": colors[2]},
               color=colors[2], fontsize=10)
for a, xlabel, ylabel, title in zip(
        ax, ["ξ = (x − a)/s", "κ = s(p − b)/ℏ", "τ = ℏt/(2ms²)"],
        ["s |ψ(x)|²", "(ℏ/s) |ψ̃(p)|²", "ΔX(t)²/s²"],
        ["Same position density", "Different momentum widths", "Free covariance evolution"]):
    a.set(xlabel=xlabel, ylabel=ylabel, title=title)
    a.grid(alpha=.18)
    a.set_ylim(bottom=0)
ax[1].legend(frameon=False, fontsize=10)
ax[2].legend(frameon=False, fontsize=10)
fig.savefig(FIG / "ch18-gaussians.svg", metadata={"Date": None})
fig.savefig(FIG / "ch18-gaussians.png", dpi=150)
plt.close(fig)

fig, ax = plt.subplots(1, 2, figsize=(11, 4.4), layout="constrained")
z = np.linspace(-12., 12., 1800)
density = np.sinc(z/np.pi)**2 / np.pi
ax[0].plot(z, density, color=colors[0], lw=2)
ax[0].axvline(np.pi, color=colors[1], linestyle=":", lw=1.4)
ax[0].axvline(-np.pi, color=colors[1], linestyle=":", lw=1.4)
ax[0].annotate("first zero: |u| = π", (np.pi, 0), xytext=(3.8, .13),
               arrowprops={"arrowstyle": "->", "color": colors[1]},
               color=colors[1], fontsize=10)
ax[0].set(xlabel="u = Kx", ylabel="|ψ(x)|²/K", title="Hard-aperture point-spread density",
           ylim=(0, .35))
rgrid = np.linspace(0, 100, 1400)
moment = (rgrid - np.sin(2*rgrid)/2)/np.pi
ax[1].plot(rgrid, moment, color=colors[2], lw=2)
ax[1].plot(rgrid, rgrid/np.pi, color=colors[1], linestyle="--", label="R/π")
ax[1].set(xlabel="R = K × half-width of integration window",
           ylabel="∫[−R,R] u² sinc²(u) du / π",
           title="Second moment has no finite limit", ylim=(0, 34))
ax[1].legend(frameon=False)
for a in ax:
    a.grid(alpha=.18)
fig.savefig(FIG / "ch18-aperture.svg", metadata={"Date": None})
fig.savefig(FIG / "ch18-aperture.png", dpi=150)
plt.close(fig)

RESULT["checks"] = ["normalized Gaussians and moment quadratures",
                     "Fourier complex quadrature at five momenta per chirp",
                     "pointer covariance determinant",
                     "swap cross-term inequality",
                     "hard-aperture truncated moment quadrature"]
RESULT["figures"] = []
for name in ["ch18-gaussians.svg", "ch18-aperture.svg"]:
    raw = (FIG/name).read_bytes()
    RESULT["figures"].append({"file": f"figures/{name}", "sha256": hashlib.sha256(raw).hexdigest(),
                               "type": "calculated exact-model curves, not empirical data"})
(ROOT/"code/ch18-results.json").write_text(json.dumps(RESULT, indent=2), encoding="utf8")
print(json.dumps(RESULT, indent=2))
