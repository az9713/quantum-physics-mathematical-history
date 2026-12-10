from pathlib import Path
import json
import math
import platform

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import scipy
from scipy.integrate import quad

ROOT = Path(__file__).resolve().parents[1]
H = 6.62607015e-34
K = 1.380649e-23
C = 299792458.0
E_CHARGE = 1.602176634e-19
plt.rcParams.update({
    "figure.facecolor": "#11161c", "axes.facecolor": "#11161c",
    "axes.edgecolor": "#b0bdcb", "text.color": "#e8edf3",
    "axes.labelcolor": "#e8edf3", "xtick.color": "#b0bdcb",
    "ytick.color": "#b0bdcb", "font.family": "DejaVu Serif",
    "font.size": 12, "svg.fonttype": "none",
})


def f(n):
    return (1 + n) * np.log1p(n) - n * np.log(n)


def save(fig, name):
    fig.savefig(ROOT / "figures" / name, bbox_inches="tight")
    plt.close(fig)


r = np.geomspace(0.1, 10, 501)
n0 = 0.02
exact_change = (r * f(n0 / r) - f(n0)) / n0
fig, ax = plt.subplots(figsize=(10, 5))
ax.plot(np.log(r), np.log(r), color="#dec48e", lw=2.4,
        label="Wien: ΔS / (kᵦ E/hν) = ln r")
ax.plot(np.log(r), exact_change, color="#a9d8ef", lw=2,
        linestyle="--", label="Planck entropy: n₀ = 0.02")
ax.set(xlabel="ln r,  r = V/V₀", ylabel="ΔS / (kᵦ E/hν)")
ax.grid(alpha=.2)
ax.legend(loc="upper left", facecolor="#1a232d", labelcolor="#e8edf3")
save(fig, "ch02-entropy.svg")

fig, axes = plt.subplots(1, 2, figsize=(11, 4.8))
for n, color in [(1, "#a9d8ef"), (3, "#dec48e"), (8, "#e6a7bd")]:
    p = np.linspace(.001, 1, 400)
    axes[0].plot(p, p ** n, lw=2, color=color, label=f"n = {n}")
axes[0].set(xlabel="Subvolume fraction p = V/V₀",
            ylabel="Probability that all n points lie in V")
axes[0].legend(facecolor="#1a232d", labelcolor="#e8edf3")
n = 8
p = .25
j = np.arange(n + 1)
probs = [math.comb(n, int(i)) * p ** i * (1-p) ** (n-i) for i in j]
assert abs(sum(probs) - 1) < 1e-14
axes[1].bar(j, probs, color="#a9d8ef")
axes[1].set(xlabel="j points in subvolume", ylabel="Probability",
            title="n = 8, p = 1/4", xticks=j)
for ax in axes:
    ax.grid(axis="y", alpha=.2)
fig.tight_layout()
save(fig, "ch02-probability.svg")

nu = np.linspace(4e14, 1.5e15, 500)
fig, axes = plt.subplots(1, 2, figsize=(11, 4.8))
for phi_ev, color in [(2, "#dec48e"), (3, "#a9d8ef")]:
    stop = H * nu / E_CHARGE - phi_ev
    axes[0].plot(nu[stop >= 0] / 1e14, stop[stop >= 0], lw=2,
                 color=color, label=f"Φ = {phi_ev:g} eV")
axes[0].set(xlabel="Frequency ν (10¹⁴ Hz)",
            ylabel="Ideal stopping voltage Vₛ (V)", ylim=(0, 4.3))
axes[0].legend(facecolor="#1a232d", labelcolor="#e8edf3")
u = np.linspace(0, 2.5, 400)
for scale, color in [(1, "#dec48e"), (2, "#a9d8ef")]:
    axes[1].plot(u, scale * np.maximum(1-u/2, 0), lw=2,
                 color=color, label=f"Rate factor {scale}")
axes[1].set(xlabel="Retarding voltage U (V)",
            ylabel="Current / reference saturation current",
            title="Illustrative uniform axial energy, 0–2 eV")
axes[1].legend(facecolor="#1a232d", labelcolor="#e8edf3")
for ax in axes:
    ax.grid(alpha=.2)
fig.tight_layout()
save(fig, "ch02-photoelectric.svg")

entropy_rows = []
for ratio in [.1, .25, 1, 4, 10]:
    exact = float((ratio * f(n0 / ratio) - f(n0)) / n0)
    entropy_rows.append({"V_over_V0": ratio, "n": n0 / ratio,
                         "Wien_delta_per_kN": math.log(ratio),
                         "Planck_delta_per_kN": exact})
example_e = 8 * H * 6e14
photo_rows = []
for wavelength_nm in [700, 500, 300]:
    frequency = C / (wavelength_nm * 1e-9)
    energy_ev = H * frequency / E_CHARGE
    photo_rows.append({"wavelength_nm": wavelength_nm,
                       "frequency_Hz": frequency,
                       "energy_eV": energy_ev,
                       "Phi_eV": 2.0,
                       "stopping_voltage_V": max(energy_ev - 2, 0),
                       "emission_allowed": energy_ev >= 2})
quad3 = quad(lambda x: x ** 3 * math.exp(-x), 0, np.inf,
             epsabs=1e-12, epsrel=1e-12)[0]
quad2 = quad(lambda x: x ** 2 * math.exp(-x), 0, np.inf,
             epsabs=1e-12, epsrel=1e-12)[0]
assert abs(quad3 / quad2 - 3) < 1e-11
for n in np.geomspace(1e-5, 2, 101):
    correction = (1 + n) * math.log1p(n) - n
    assert n*n/(2*(1+n))-1e-14 <= correction <= n*n/2+1e-14
data = {
    "environment": {"python": platform.python_version(),
                    "numpy": np.__version__,
                    "matplotlib": matplotlib.__version__,
                    "scipy": scipy.__version__,
                    "platform": platform.platform()},
    "constants_SI_exact": {"h_J_s": H, "k_B_J_K": K,
                           "c_m_s": C, "e_C": E_CHARGE},
    "constant_source": "https://www.bipm.org/en/measurement-units/si-defining-constants",
    "precision": "IEEE754 binary64; quadrature epsabs=epsrel=1e-12; ratio check tolerance 1e-11",
    "entropy_figure": {"n0": n0, "V_over_V0_domain": [.1, 10],
                       "points": 501, "rows": entropy_rows},
    "compression_example": {"nu_Hz": 6e14, "E_J": example_e,
                            "n_quanta": 8, "p": .25,
                            "probability": .25**8,
                            "delta_S_over_k": 8*math.log(.25)},
    "binomial": {"n": 8, "p": .25, "probabilities": probs,
                 "mean": 8*.25, "variance": 8*.25*.75},
    "h_over_e_V_s": H / E_CHARGE,
    "Phi2eV_threshold_Hz": 2*E_CHARGE/H,
    "Phi2eV_threshold_wavelength_nm": H*C/(2*E_CHARGE)*1e9,
    "photoelectric_rows": photo_rows,
    "Einstein1905_zero_work_example": {"nu_Hz": 1.03e15,
                                       "modern_hnu_over_e_V": H*1.03e15/E_CHARGE},
    "historical_ionization_example": {"wavelength_m": 1.9e-7,
                                      "modern_hnu_eV": H*C/(1.9e-7*E_CHARGE)},
    "fluorescence_example": {"lambda_in_nm": 450, "lambda_out_nm": 550,
                             "input_eV": H*C/(450e-9*E_CHARGE),
                             "output_eV": H*C/(550e-9*E_CHARGE),
                             "remaining_eV": H*C/E_CHARGE*(1/450e-9-1/550e-9)},
    "Wien_integrals": {"I3": quad3, "I2": quad2,
                       "mean_energy_over_kT": quad3/quad2},
    "Millikan1916_h_J_s": 6.57e-34,
    "Millikan_relative_difference_from_modern": 6.57e-34/H-1,
}
(ROOT / "code" / "ch02-results.json").write_text(
    json.dumps(data, indent=2) + "\n", encoding="utf-8")
print(json.dumps(data, indent=2))
