"""Reproduce the C61 tree-amplitude cancellation and stated checks.

Model: scalar sector of a fully broken SU(2) doublet, in units hbar=c=1.
The figure plots the coefficient A(s) of delta_ab delta_cd, divided by
m_h^2/v^2. The s-channel pole is intentionally omitted from the plot; a
tree propagator at the pole is not a finite-width prediction.
"""
from __future__ import annotations

import json
import math
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
FIG = ROOT / "book" / "figures" / "ch61-scalar-cancellation"
DATA = ROOT / "book" / "research" / "ch61-scattering-data.json"

v_gev = 246.22
mh_cms_2012_gev = 125.3
lam = mh_cms_2012_gev**2 / (2 * v_gev**2)
a0_max = 3 * mh_cms_2012_gev**2 / (16 * math.pi * v_gev**2)
bound_ratio = math.sqrt(8 * math.pi / 3)
bound_gev = bound_ratio * v_gev
p_local_5_0 = 0.5 * math.erfc(5.0 / math.sqrt(2.0))
p_local_5_9 = 0.5 * math.erfc(5.9 / math.sqrt(2.0))

left = np.linspace(0.04, 0.85, 160)
right = np.linspace(1.15, 8.0, 280)
x = np.concatenate((left, right))
x_plot = np.concatenate((left, [np.nan], right))
contact = x_plot
higgs = -x_plot**2 / (x_plot - 1.0)
total = contact + higgs

def norm_amp(z: float) -> float:
    return -z / (z - 1.0)

checks = {
    "at_x_0_5": {"contact": 0.5, "higgs": 0.5, "total": norm_amp(0.5)},
    "at_x_2": {"contact": 2.0, "higgs": -4.0, "total": norm_amp(2.0)},
    "at_x_8": {"contact": 8.0, "higgs": -64.0 / 7.0, "total": norm_amp(8.0)},
    "high_energy_limit_total": -1.0,
    "high_energy_leading_contact_plus_higgs": 0.0,
    "quartic_coupling_for_cms_2012_mass": lam,
    "largest_tree_partial_wave_for_cms_2012_mass": a0_max,
    "tree_partial_wave_criterion": 0.5,
    "coupled_channel_mass_bound_over_v": bound_ratio,
    "illustrative_mass_bound_GeV_at_v_246_22": bound_gev,
    "one_sided_gaussian_tail_z5_0": p_local_5_0,
    "one_sided_gaussian_tail_z5_9": p_local_5_9,
}

DATA.parent.mkdir(parents=True, exist_ok=True)
FIG.parent.mkdir(parents=True, exist_ok=True)
with DATA.open("w", encoding="utf-8") as f:
    json.dump({
        "model": "tree-level scalar sector, fully broken SU(2) doublet",
        "units": "hbar=c=1; masses in GeV where specified",
        "source_inputs": {
            "v_gev": v_gev,
            "v_note": "illustrative electroweak scale input, rounded",
            "mh_cms_2012_gev": mh_cms_2012_gev,
            "mh_note": "CMS 2012 journal-layout abstract central mass, not a current world average",
        },
        "plotted_quantity": "A(s)/(m_h^2/v^2)",
        "x": "s/m_h^2; plotted on [0.04,0.85] and [1.15,8], excluding tree pole x=1",
        "curves": {
            "contact": "x",
            "Higgs_exchange": "-x^2/(x-1)",
            "sum": "-x/(x-1)",
        },
        "checks": checks,
        "samples": [{"x": float(a), "contact": float(a),
                     "Higgs_exchange": float(-a**2 / (a - 1.0)),
                     "sum": float(norm_amp(float(a)))} for a in x[::40]],
        "precision": "IEEE-754 binary64; analytical expressions evaluated directly",
        "environment": {"python": "3.x", "numpy": np.__version__, "matplotlib": plt.matplotlib.__version__},
    }, f, indent=2)

plt.rcParams.update({"font.family": "DejaVu Serif", "font.size": 11})
fig, ax = plt.subplots(figsize=(9.2, 5.5), constrained_layout=True)
ax.plot(x_plot, contact, color="#3b82f6", lw=2, label=r"derivative contact $s/v^2$")
ax.plot(x_plot, higgs, color="#e8793e", lw=2, label=r"Higgs exchange $-s^2/[v^2(s-m_h^2)]$")
ax.plot(x_plot, total, color="#b91c5c", lw=2.6, label=r"sum $-m_h^2s/[v^2(s-m_h^2)]$")
ax.axhline(-1, color="#6b7280", lw=1, ls="--", label=r"normalized high-energy limit $-1$")
ax.axvline(1, color="#777777", lw=1, ls=":")
ax.text(0.98, 0.97, r"tree pole $s=m_h^2$ (omitted)", transform=ax.get_xaxis_transform(),
        ha="right", va="top", fontsize=9, color="#555555")
ax.axvspan(0.85, 1.15, color="#9ca3af", alpha=0.15)
ax.set(xlabel=r"dimensionless invariant energy $x=s/m_h^2$",
       ylabel=r"amplitude coefficient divided by $m_h^2/v^2$",
       title="Higgs exchange cancels the high-energy growth")
ax.set_xlim(0, 8)
ax.set_ylim(-12, 10)
ax.grid(alpha=.2)
ax.legend(loc="lower right", frameon=True, fontsize=9)
fig.savefig(FIG.with_suffix(".svg"), metadata={"Title": "C61 scalar amplitude cancellation"})
fig.savefig(FIG.with_suffix(".png"), dpi=180)
print(json.dumps(checks, indent=2))
print(f"figure_svg={FIG.with_suffix('.svg')}")
print(f"figure_png={FIG.with_suffix('.png')}")
print(f"data={DATA}")
