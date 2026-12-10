"""Reproducible C03 model computations; no historical observations are fitted."""
from pathlib import Path
import json
import platform

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import mpmath as mp

ROOT = Path(__file__).resolve().parents[1]
mp.mp.dps = 50
KB = 1.380649e-23  # exact SI definition, J/K
NA = 6.02214076e23  # exact SI definition, 1/mol
TEMP = 300.0  # assigned model value, K
ETA = 1.0e-3  # assigned Newtonian-fluid viscosity, Pa s
RADIUS = 0.5e-6  # assigned no-slip sphere radius, m
diffusion = KB * TEMP / (6 * np.pi * ETA * RADIUS)


def einstein_fraction(x):
    """C_E/(3 N k_B), positive x; stable large-x expression."""
    return x * x * np.exp(-x) / (-np.expm1(-x)) ** 2


def debye_integrand(z):
    if not z:
        return mp.mpf(0)
    return z ** 4 * mp.exp(-z) / (-mp.expm1(-z)) ** 2


def debye_fraction(ratio):
    return float(3 * mp.mpf(ratio) ** 3 *
                 mp.quad(debye_integrand, [0, 1 / mp.mpf(ratio)]))


rows = []
for ratio in [0.1, 0.2, 0.5, 1.0, 2.0, 5.0]:
    rows.append({"T_over_theta": ratio,
                 "einstein_C_over_3NkB": float(einstein_fraction(1 / ratio)),
                 "debye_C_over_3NkB": debye_fraction(ratio)})
moment_checks = {}
for time in [0.25, 1.0, 4.0]:
    gaussian = lambda z: mp.exp(-z * z / (4 * time)) / mp.sqrt(4 * mp.pi * time)
    norm = mp.quad(gaussian, [-mp.inf, mp.inf])
    second = mp.quad(lambda z: z * z * gaussian(z), [-mp.inf, mp.inf])
    fourth = mp.quad(lambda z: z ** 4 * gaussian(z), [-mp.inf, mp.inf])
    assert abs(norm - 1) < mp.mpf("1e-45")
    assert abs(second - 2 * time) < mp.mpf("1e-45")
    assert abs(fourth - 12 * time ** 2) < mp.mpf("1e-44")
    moment_checks[str(time)] = {"normalization": float(norm),
                                "second_moment": float(second),
                                "fourth_moment": float(fourth)}
integral = mp.quad(debye_integrand, [0, 1, 10, mp.inf])
series_check = 24 * mp.zeta(4)
assert abs(integral - series_check) < mp.mpf("1e-45")
for r in [0.1, 0.5, 1, 5]:
    x = mp.mpf(1) / r
    energy = lambda temp: 1 / mp.expm1(1 / temp)
    derived = mp.diff(energy, mp.mpf(r))
    exact = x * x * mp.exp(-x) / (-mp.expm1(-x)) ** 2
    assert abs(derived - exact) < mp.mpf("1e-45")
results = {
    "environment": {"python": platform.python_version(),
                    "numpy": np.__version__, "matplotlib": matplotlib.__version__,
                    "mpmath": mp.__version__, "quadrature_decimal_digits": 50},
    "constants": {"kB_J_per_K_exact_SI": KB, "NA_per_mol_exact_SI": NA},
    "assigned_model_inputs": {"T_K": TEMP, "eta_Pa_s": ETA,
                              "sphere_radius_m": RADIUS},
    "sphere_results": {"D_m2_per_s": float(diffusion),
                       "D_um2_per_s": float(diffusion * 1e12),
                       "rms_x_at_1s_um": float(np.sqrt(2 * diffusion) * 1e6),
                       "rms_3d_at_1s_um": float(np.sqrt(6 * diffusion) * 1e6),
                       "rms_x_at_60s_um": float(np.sqrt(120 * diffusion) * 1e6),
                       "inverted_NA_per_mol": float((KB * NA) * TEMP /
                                                   (6 * np.pi * ETA * RADIUS * diffusion)),
                       "relative_sampling_sd_K200": float(np.sqrt(2 / 200))},
    "heat_capacity_rows": rows,
    "debye_low_T_integral": str(integral),
    "debye_low_T_fraction_coefficient": str(3 * integral),
    "gaussian_quadrature_checks_D1": moment_checks,
    "checks": {"gaussian_absolute_tolerance": "1e-44",
               "capacity_derivative_absolute_tolerance": "1e-45",
               "debye_integral_vs_24zeta4_absolute_tolerance": "1e-45"},
    "figure_domains": {"diffusion_x_um": [-8, 8], "diffusion_times_s": [0.25, 1, 4],
                       "diffusion_D_um2_per_s": 1,
                       "capacity_T_over_theta": [0.018, 5],
                       "capacity_models_use_equal_characteristic_temperatures": True},
}
(ROOT / "code" / "ch03-results.json").write_text(
    json.dumps(results, indent=2) + "\n", encoding="utf-8")

plt.rcParams.update({"figure.facecolor": "#101820", "axes.facecolor": "#101820",
                     "text.color": "#e7edf4", "axes.labelcolor": "#e7edf4",
                     "xtick.color": "#c7d4df", "ytick.color": "#c7d4df",
                     "axes.edgecolor": "#7c91a5", "font.size": 12,
                     "svg.fonttype": "none", "savefig.facecolor": "#101820"})
fig, axes = plt.subplots(1, 2, figsize=(11.4, 4.3), constrained_layout=True)
colors = ["#68c9e8", "#ffca70", "#a9d18e"]
grid = np.linspace(-8, 8, 1601)
for t, color in zip([0.25, 1.0, 4.0], colors):
    curve = np.exp(-grid ** 2 / (4 * t)) / np.sqrt(4 * np.pi * t)
    axes[0].plot(grid, curve, color=color, label=f"t = {t:g} s", lw=2)
    u = np.linspace(-4, 4, 801)
    scaled_x = u * np.sqrt(2 * t)
    collapsed = np.sqrt(2 * t) * np.exp(-scaled_x ** 2 / (4 * t)) / np.sqrt(4 * np.pi * t)
    axes[1].plot(u, collapsed, color=color, lw=2,
                 linestyle=["-", "--", ":"][[0.25, 1.0, 4.0].index(t)],
                 label=f"t = {t:g} s")
axes[0].set(xlabel="coordinate displacement x (µm)", ylabel="density G (µm⁻¹)",
            xlim=(-8, 8), ylim=(0, 0.62), title="Width grows as √t")
axes[1].set(xlabel="scaled displacement u = x / √(2Dt)",
            ylabel="density with respect to du", xlim=(-4, 4), ylim=(0, 0.44),
            title="Probability-preserving rescaling")
for ax in axes:
    ax.grid(alpha=0.18)
    ax.legend(frameon=False, fontsize=10)
fig.savefig(ROOT / "figures" / "ch03-diffusion.svg")
fig.savefig(ROOT / "research" / "ch03-diffusion-preview.png", dpi=150)
plt.close(fig)

ratios = np.geomspace(0.018, 5, 240)
ce = einstein_fraction(1 / ratios)
cd = np.array([debye_fraction(r) for r in ratios])
fig, axes = plt.subplots(1, 2, figsize=(11.4, 4.4), constrained_layout=True)
for ax in axes:
    ax.plot(ratios, ce, color=colors[0], label="one-frequency Einstein model", lw=2)
    ax.plot(ratios, cd, color=colors[1], label="acoustic cutoff model", lw=2)
    ax.set(xlabel="T / characteristic temperature", ylabel="Cᵥ / (3Nkᵦ)")
    ax.grid(alpha=0.18)
axes[0].set(xlim=(0, 3), ylim=(0, 1.05), title="Both approach the classical value")
axes[0].axhline(1, color="#a6b7c7", ls="--", lw=1)
axes[0].legend(frameon=False, fontsize=9, loc="lower right")
axes[1].loglog(ratios, float(3 * integral) * ratios ** 3, color=colors[2], ls=":",
               label="acoustic low-T asymptote", lw=1.8)
axes[1].set(xlim=(0.018, 0.3), ylim=(1e-20, 1), title="Gap versus arbitrarily low frequencies")
axes[1].legend(frameon=False, fontsize=9, loc="lower right")
fig.savefig(ROOT / "figures" / "ch03-capacity.svg")
fig.savefig(ROOT / "research" / "ch03-capacity-preview.png", dpi=150)
plt.close(fig)
print(json.dumps(results, indent=2))
