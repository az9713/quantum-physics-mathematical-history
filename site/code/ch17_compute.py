"""Quantitative C17 figures and author computations, all dimensionless.

Analytic proofs are in ch17.html. Checks supplement those proofs.
Run: python book/code/ch17_compute.py
"""
from pathlib import Path
import hashlib
import json
import platform
import sys
import numpy as np
import scipy
from scipy.integrate import quad
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "figures"
plt.rcParams.update({
    "svg.fonttype": "none", "font.size": 11,
    "figure.facecolor": "#101820", "axes.facecolor": "#101820",
    "text.color": "#e7eef4", "axes.labelcolor": "#e7eef4",
    "xtick.color": "#c5d2dd", "ytick.color": "#c5d2dd",
    "axes.edgecolor": "#8b9fad", "grid.color": "#425361",
    "savefig.facecolor": "#101820", "font.family": "DejaVu Sans",
})
theta = np.linspace(0, np.pi, 601)
fig, ax = plt.subplots(figsize=(8, 3.6), layout="constrained")
colors = ["#62d8cf", "#efc46e", "#ef8b98"]
for phase, name, color in zip(
        [0, np.pi / 2, np.pi], ["phase 0", "phase pi/2", "phase pi"],
        colors):
    values = (1 + np.sin(2 * theta) * np.cos(phase)) / 2
    ax.plot(theta / np.pi, values, label=name, color=color,
            linestyle="--" if phase == np.pi / 2 else "-")
ax.set(xlabel="basis angle / pi", ylabel="probability of first outcome",
       xlim=(0, 1), ylim=(-0.04, 1.04))
ax.grid(alpha=0.45)
legend = ax.legend(loc="lower center", bbox_to_anchor=(0.5, 1.01), ncol=3,
                   facecolor="#101820", labelcolor="#e7eef4", framealpha=0.9)
fig.canvas.draw()
legend_box = legend.get_window_extent()
axes_box = ax.get_window_extent()
assert legend_box.y0 >= axes_box.y1
legend_geometry = {"legend_bottom_px": float(legend_box.y0),
                   "axes_top_px": float(axes_box.y1),
                   "legend_outside_data": True}
fig.savefig(OUT / "ch17-interference.svg")
plt.close(fig)

modes = np.arange(13)
fig, ax = plt.subplots(figsize=(8, 3.6), layout="constrained")
for scale, color in zip([0.5, 1, 1.25], colors):
    ax.semilogy(modes, scale ** (2 * modes), marker="o", color=color,
                label=f"modulus s = {scale}")
ax.set(xlabel="oscillator label m", ylabel="squared norm after transform",
       xlim=(-0.2, 12.2))
ax.grid(alpha=0.45)
ax.legend(facecolor="#101820", labelcolor="#e7eef4", loc="center right")
fig.savefig(OUT / "ch17-ordered.svg")
plt.close(fig)

results = {
    "environment": {"python": sys.version, "platform": platform.platform(),
                    "numpy": np.__version__, "scipy": scipy.__version__,
                    "matplotlib": matplotlib.__version__},
    "units": "All computations dimensionless, hbar set to 1 in checks only",
    "precision": "IEEE binary64; quadrature epsabs=epsrel=1e-12",
    "seed": 1729,
    "checks": {"interference_legend_geometry": legend_geometry},
    "figures": {},
}
rng = np.random.default_rng(1729)
theta0 = np.pi / 4
rotation = np.array([[np.cos(theta0), np.sin(theta0)],
                     [-np.sin(theta0), np.cos(theta0)]])
results["checks"]["rotation_unitarity_residual"] = float(
    np.linalg.norm(rotation.conj().T @ rotation - np.eye(2)))
results["checks"]["coherent_00_probability"] = float(
    abs((rotation @ rotation)[0, 0]) ** 2)
results["checks"]["intermediate_measurement_00_probability"] = float(
    sum(abs(rotation[0, k] * rotation[k, 0]) ** 2 for k in range(2)))

z = rng.normal(size=5) + 1j * rng.normal(size=5)
z /= np.linalg.norm(z)
# Coordinates c,a,h1,h2,h3: exactly the decomposition in (17.19).
angle = 0.73
block = np.eye(5, dtype=complex)
block[:2, :2] = [[np.cos(angle), -np.sin(angle)],
                 [np.sin(angle), np.cos(angle)]]
results["checks"]["mixed_norm_error"] = float(
    abs(np.linalg.norm(block @ z) - np.linalg.norm(z)))
results["checks"]["mixed_inverse_residual"] = float(
    np.linalg.norm(block.conj().T @ block - np.eye(5)))

delta_tests = []
for eps in [0.1, 0.01, 0.001]:
    integral, error = quad(
        lambda u: np.exp(-u*u/4 - eps*u*u) / np.sqrt(4*np.pi),
        -np.inf, np.inf, epsabs=1e-12, epsrel=1e-12)
    target = 1 / np.sqrt(1 + 4 * eps)
    delta_tests.append({"epsilon": eps, "test": "exp(-x*x)",
                        "regularized_pairing": integral,
                        "analytic_pairing": target,
                        "absolute_residual": abs(integral-target),
                        "quadrature_error_estimate": error})
results["checks"]["delta_tests"] = delta_tests

# Finite clock/shift verifies a bounded exponentiated relation, never CCR.
dimension = 5
omega = np.exp(2j * np.pi / dimension)
clock = np.diag(omega ** np.arange(dimension))
shift = np.roll(np.eye(dimension), 1, axis=0)
fourier = omega ** (-np.outer(np.arange(dimension),
                              np.arange(dimension))) / np.sqrt(dimension)
results["checks"]["finite_fourier_unitarity"] = float(
    np.linalg.norm(fourier.conj().T @ fourier - np.eye(dimension)))
results["checks"]["clock_shift_residual"] = float(
    np.linalg.norm(clock @ shift - omega * shift @ clock))

assert results["checks"]["rotation_unitarity_residual"] < 1e-14
assert results["checks"]["mixed_inverse_residual"] < 1e-14
assert results["checks"]["finite_fourier_unitarity"] < 1e-13
assert all(x["absolute_residual"] < 1e-12 for x in delta_tests)
for name in ["ch17-interference.svg", "ch17-ordered.svg"]:
    path = OUT / name
    results["figures"][name] = {
        "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        "file_bytes": path.stat().st_size,
        "domain": "angle/pi in [0,1]" if "interference" in name else "m=0,...,12",
        "definition": "equation (17.1)" if "interference" in name
                      else "equation (17.32), squared norm",
        "construction": "Matplotlib vector plot; not empirical data",
        "visual_inspection": "Separate author inspection required",
    }
target = ROOT / "code" / "ch17-results.json"
target.write_text(json.dumps(results, indent=2), encoding="utf-8")
print(json.dumps(results["checks"], indent=2))
