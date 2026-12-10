#!/usr/bin/env python3
"""Reproduce the dimensionless BI point-charge checks and figure.

Units: Heaviside-Lorentz, c=1. Parameters: dimensionless x=r/r0.
No external data. Numerical quadrature is only a check of the analytic beta-integral proof.
"""
from __future__ import annotations

import json
from pathlib import Path

import mpmath as mp
import numpy as np
import matplotlib.pyplot as plt

OUT = Path(__file__).resolve().parent
mp.mp.dps = 60


def shell(x: float) -> float:
    """Dimensionless shell-energy integrand sqrt(1+x^4)-x^2."""
    # Rationalized form avoids loss of significance for large x.
    return 1.0 / (np.sqrt(1.0 + x**4) + x**2)


i_num = mp.quad(lambda x: 1 / (mp.sqrt(1 + x**4) + x**2), [0, 1, mp.inf])
i_exact = mp.gamma(mp.mpf(1) / 4) ** 2 / (6 * mp.sqrt(mp.pi))
j_exact = mp.gamma(mp.mpf(1) / 4) ** 2 / (4 * mp.sqrt(mp.pi))
assert abs(i_num - i_exact) < mp.mpf("1e-55")
assert abs(i_exact - mp.mpf(2) * j_exact / 3) < mp.mpf("1e-58")

# Small-r/large-r field and shell limits, evaluated at finite test points.
for x in (mp.mpf("1e-4"), mp.mpf("0.1"), mp.mpf(1), mp.mpf(10), mp.mpf(100)):
    field = 1 / mp.sqrt(1 + x**4)
    shell_exact = mp.sqrt(1 + x**4) - x**2
    shell_rat = 1 / (mp.sqrt(1 + x**4) + x**2)
    assert abs(shell_exact - shell_rat) < mp.mpf("1e-55")
    assert field <= 1
    assert shell_exact > 0

# Independent characteristic matrix checks: the two nonzero eigenvalues coincide
# with cos(phi)^2+s sin(phi)^2; the zero mode is removed by n·epsilon E=0.
characteristic_checks = 0
for e0 in (0.0, 0.3, 0.8, 0.99):
    s = 1.0 - e0 * e0
    eps = np.diag([s**-0.5, s**-0.5, s**-1.5])
    muinv = np.diag([s**-0.5, s**-0.5, s**0.5])
    for phi in (0.0, 0.3, np.pi / 2):
        n = np.array([np.sin(phi), 0.0, np.cos(phi)])
        cross = np.array([[0.0, -n[2], n[1]],
                          [n[2], 0.0, -n[0]],
                          [-n[1], n[0], 0.0]])
        mat = -np.linalg.solve(eps, cross @ muinv @ cross)
        vals = np.linalg.eigvals(mat).real
        target = np.cos(phi)**2 + s * np.sin(phi)**2
        nonzero = sorted(v for v in vals if v > 1e-10)
        assert len(nonzero) == 2
        assert max(abs(v - target) for v in nonzero) < 2e-12
        assert min(abs(v) for v in vals) < 2e-12
        characteristic_checks += 1

# Plot through x=30 so the r^-2 shell tail is visible. Both curves are derived
# directly from the stated model; no observed data are used.
x = np.linspace(0, 30, 3001)
f = 1.0 / np.sqrt(1.0 + x**4)
g = 1.0 / (np.sqrt(1.0 + x**4) + x**2)
fig, ax = plt.subplots(1, 2, figsize=(11.5, 4.25), constrained_layout=True)
fig.patch.set_facecolor("#101720")
for a in ax:
    a.set_facecolor("#101720")
    a.tick_params(colors="#dce5ee")
    for spine in a.spines.values():
        spine.set_color("#667587")
    a.grid(True, color="#44505f", alpha=0.45, linewidth=0.7)
ax[0].plot(x, f, color="#54d6c8", linewidth=2.6)
ax[0].axhline(1, color="#ffc76b", linestyle="--", linewidth=1.2)
ax[0].set(xlim=(0, 10), ylim=(0, 1.08), xlabel=r"$x=r/r_0$",
          ylabel=r"$E_r/b$",
          title="Bounded electric field")
ax[0].xaxis.label.set_color("#dce5ee")
ax[0].yaxis.label.set_color("#dce5ee")
ax[0].title.set_color("#e9eff6")
ax[0].annotate(r"$E_r/b\to1$", xy=(0.1, f[10]), xytext=(2.2, .82),
               color="#e9eff6", arrowprops=dict(arrowstyle="->", color="#e9eff6"))
ax[1].plot(x, g, color="#f0a45d", linewidth=2.6)
ax[1].set(xlim=(0, 30), ylim=(0, 1.08), xlabel=r"$x=r/r_0$",
          ylabel=r"$x^2\mathcal{H}/b^2$",
          title="Integrable radial energy density")
ax[1].xaxis.label.set_color("#dce5ee")
ax[1].yaxis.label.set_color("#dce5ee")
ax[1].title.set_color("#e9eff6")
ax[1].annotate(r"$g(x)\sim(2x^2)^{-1}$", xy=(18, g[1800]), xytext=(9, .36),
               color="#e9eff6", arrowprops=dict(arrowstyle="->", color="#e9eff6"))
fig.suptitle("Born–Infeld point charge: bounded field, finite total field energy",
             color="#f3f6fa", fontsize=14, fontweight="bold")
fig.savefig(OUT / "ch72-point-charge.svg", facecolor=fig.get_facecolor())
fig.savefig(OUT / "ch72-point-charge.png", dpi=180, facecolor=fig.get_facecolor())
plt.close(fig)

# Stacked mobile variant retains readable labels at narrow viewport widths.
figm, axm = plt.subplots(2, 1, figsize=(7.0, 7.8), constrained_layout=True)
figm.patch.set_facecolor("#101720")
for a in axm:
    a.set_facecolor("#101720")
    a.tick_params(colors="#dce5ee")
    for spine in a.spines.values():
        spine.set_color("#667587")
    a.grid(True, color="#44505f", alpha=0.45, linewidth=0.7)
axm[0].plot(x, f, color="#54d6c8", linewidth=2.6)
axm[0].axhline(1, color="#ffc76b", linestyle="--", linewidth=1.2)
axm[0].set(xlim=(0, 10), ylim=(0, 1.08), xlabel=r"$x=r/r_0$",
           ylabel=r"$E_r/b$", title="Bounded electric field, q > 0")
axm[1].plot(x, g, color="#f0a45d", linewidth=2.6)
axm[1].set(xlim=(0, 30), ylim=(0, 1.08), xlabel=r"$x=r/r_0$",
           ylabel=r"$x^2\mathcal{H}/b^2$",
           title="Integrable radial energy density")
for a in axm:
    a.xaxis.label.set_color("#dce5ee")
    a.yaxis.label.set_color("#dce5ee")
    a.title.set_color("#e9eff6")
axm[0].annotate(r"$E_r/b\to1$", xy=(0.1, f[10]), xytext=(2.2, .82),
                color="#e9eff6", arrowprops=dict(arrowstyle="->", color="#e9eff6"))
axm[1].annotate(r"$g(x)\sim(2x^2)^{-1}$", xy=(18, g[1800]), xytext=(9, .36),
                color="#e9eff6", arrowprops=dict(arrowstyle="->", color="#e9eff6"))
figm.suptitle("Born–Infeld point charge: field and energy",
              color="#f3f6fa", fontsize=14, fontweight="bold")
figm.savefig(OUT / "ch72-point-charge-mobile.svg", facecolor=figm.get_facecolor())
figm.savefig(OUT / "ch72-point-charge-mobile.png", dpi=180,
             facecolor=figm.get_facecolor())
plt.close(figm)

result = {
    "model": "Heaviside-Lorentz Born-Infeld, c=1, point charge; x=r/r0",
    "inputs": {"precision_decimal_digits": mp.mp.dps, "field_scale_b": "symbolic positive",
               "charge_q": "symbolic nonzero"},
    "I_quadrature": mp.nstr(i_num, 50),
    "I_gamma": mp.nstr(i_exact, 50),
    "J_gamma": mp.nstr(j_exact, 50),
    "abs_difference": mp.nstr(abs(i_num - i_exact), 8),
    "characteristic_matrix_cases": characteristic_checks,
    "figure_domain": {"x_min": 0, "x_max": 30, "samples": len(x)},
    "analytic_status": "quadrature and finite matrix checks supplement the chapter derivations",
}
(OUT / "ch72-computation.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
print(json.dumps(result, indent=2))



