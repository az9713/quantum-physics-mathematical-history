"""Reproducible, model-only figures for Chapter 50.

No plotted data are claimed as digitized experimental observations.  The one
experimental point in Fig. 3 is the number printed by Wu and Shaknov on p.136.
"""
from __future__ import annotations

import csv
import hashlib
import json
import math
import platform
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parent
I = 5.0
X = np.linspace(0.0, 6.0, 301)
M = np.arange(-I, I + 1.0, 1.0)


def spin_polarization(x: float, spin: float = I) -> float:
    """Return <m>/I from the exact finite spin-I Gibbs trace."""
    if spin <= 0:
        raise ValueError("spin must be positive")
    if abs(x) < 1.0e-7:
        return (spin + 1.0) * x / 3.0
    m = np.arange(-spin, spin + 1.0, 1.0)
    weights = np.exp(x * m - abs(x) * spin)
    return float(np.dot(m, weights) / (spin * np.sum(weights)))


def compton_mu(theta: np.ndarray, epsilon: float = 1.0) -> np.ndarray:
    """Linear-polarization analyzing power for one Compton scatter."""
    c = np.cos(theta)
    s2 = 1.0 - c * c
    ratio = 1.0 + epsilon * (1.0 - c)  # E/E'
    denominator = ratio + 1.0 / ratio - s2
    return s2 / denominator


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    plt.rcParams.update({"font.size": 10, "axes.grid": True, "grid.alpha": 0.22})

    # Figure 1: a finite-spin statistical model, not a fit to the Co-60 run.
    p = np.array([spin_polarization(float(x)) for x in X])
    p_curie = (I + 1.0) * X / 3.0
    with (ROOT / "ch50-spin-polarization.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["x=g_muN_B_over_kT", "P=<Iz>/(I*hbar)", "small_x_linear_limit"])
        w.writerows(zip(X, p, p_curie))
    fig, ax = plt.subplots(figsize=(7.2, 4.2), constrained_layout=True)
    ax.plot(X, p, lw=2.2, label=r"exact finite-$I$ trace, $I=5$")
    ax.plot(X, p_curie, "--", lw=1.5, label=r"Curie limit $(I+1)x/3$")
    ax.set(xlabel=r"$x=g_I\mu_N B/(k_B T)$", ylabel=r"$P=\langle I_z\rangle/(I\hbar)$",
           title="Thermal orientation of a spin-5 ensemble")
    ax.set_ylim(-0.03, 1.04)
    ax.legend(frameon=False)
    f1 = ROOT / "ch50-figure-spin.svg"
    fig.savefig(f1, format="svg")
    plt.close(fig)

    # Figure 2: a normalized allowed angular model; the source paper's plotted
    # measurement is instead rate versus time during warm-up and spin reversal.
    c = np.linspace(-1.0, 1.0, 401)
    amplitude = 0.40  # source's rough |alpha| at v/c about 0.6; illustrative model
    fig, ax = plt.subplots(figsize=(7.2, 4.2), constrained_layout=True)
    ax.plot(c, 1.0 - amplitude * c, lw=2.2, label=r"spin $+\hat z$: $1-0.40\cos\theta$")
    ax.plot(c, 1.0 + amplitude * c, lw=2.2, label=r"spin $-\hat z$: $1+0.40\cos\theta$")
    ax.axhline(1.0, color="black", lw=0.9)
    ax.set(xlabel=r"$cos\theta=\hat z\cdot\hat p_e$ (fixed laboratory axis)", ylabel=r"$W/W_0$",
           title="Parity-odd angular term: an illustrative response model")
    ax.legend(frameon=False)
    f2 = ROOT / "ch50-figure-beta-model.svg"
    fig.savefig(f2, format="svg")
    plt.close(fig)

    # Figure 3: exact geometric prediction from the two-analyzer KN model,
    # together with the single ratio printed in the 1950 letter.
    theta = np.linspace(math.radians(2), math.radians(178), 501)
    mu = compton_mu(theta, epsilon=1.0)  # 511-keV photons, epsilon=E/m_e c^2
    ratio = (1.0 + mu * mu) / (1.0 - mu * mu)
    theta82 = math.radians(82.0)
    mu82 = float(compton_mu(np.array([theta82]), epsilon=1.0)[0])
    model82 = (1.0 + mu82**2) / (1.0 - mu82**2)
    with (ROOT / "ch50-wushaknov-model.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["theta_deg", "epsilon_E_over_mec2", "analyzing_power_mu", "R_perp_over_parallel"])
        w.writerows(zip(np.degrees(theta), np.ones_like(theta), mu, ratio))
    fig, ax = plt.subplots(figsize=(7.2, 4.2), constrained_layout=True)
    ax.plot(np.degrees(theta), ratio, lw=2.2, label="two Compton analyzers; tree-level KN model")
    ax.errorbar([82], [2.04], yerr=[0.08], fmt="o", capsize=4,
                label='Wu–Shaknov best run: 2.04 ± 0.08 (their “probable mean error”)')
    ax.plot([82], [2.00], marker="s", ms=6, linestyle="none",
            label="their apparatus-specific calculated ratio: 2.00 (reported, not independently re-integrated)")
    ax.plot([82], [model82], marker="x", ms=9, mew=2,
            label=f"model at 82°: {model82:.3f}")
    ax.set(xlabel=r"each photon scattering angle $\theta$ (degrees)",
           ylabel=r"coincidence ratio $C_{\perp}/C_{\parallel}$",
           title="Polarization correlation and Compton analyzing power")
    ax.set_xlim(0, 180)
    ax.set_ylim(0.85, min(10, float(np.nanmax(ratio[5:-5])) * 1.02))
    ax.legend(frameon=False, fontsize=8)
    f3 = ROOT / "ch50-figure-annihilation.svg"
    fig.savefig(f3, format="svg")
    plt.close(fig)

    outputs = [f1, f2, f3, ROOT / "ch50-spin-polarization.csv", ROOT / "ch50-wushaknov-model.csv"]
    manifest = {
        "chapter": "C50",
        "script": Path(__file__).name,
        "python": platform.python_version(),
        "numpy": np.__version__,
        "matplotlib": matplotlib.__version__,
        "inputs": {
            "spin_I": I,
            "spin_x_range": [float(X[0]), float(X[-1])],
            "spin_points": len(X),
            "beta_angular_model_amplitude": amplitude,
            "beta_angular_amplitude_note": "illustrative normalized model, not point-by-point digitized experimental data",
            "annihilation_photon_energy_keV": 510.99895,
            "epsilon_E_over_mec2": 1.0,
            "scatter_angle_grid_deg": [float(np.degrees(theta[0])), float(np.degrees(theta[-1]))],
            "wu_shaknov_reported_ratio": 2.04,
            "wu_shaknov_reported_error": 0.08,
            "wu_shaknov_error_label": "authors' probable mean error; not reinterpreted as a standard error",
            "wu_shaknov_mean_scatter_angle_deg": 82.0
        },
        "computed": {"model_ratio_at_82_deg": model82, "analyzing_power_at_82_deg": mu82},
        "output_sha256": {p.name: sha256(p) for p in outputs},
        "checks": {
            "spin_polarization_monotone_nonnegative": bool(np.all(np.diff(p) >= -1e-12) and np.all(p >= -1e-12)),
            "spin_polarization_bounded_by_one": bool(np.all(p <= 1.0 + 1e-12)),
            "beta_model_positive": bool(np.min(1.0 - amplitude) > 0),
            "compton_analyzing_power_bounded": bool(np.all(np.abs(mu) < 1.0)),
            "analyzing_power_finite_nonnegative_and_below_one": bool(np.all(np.isfinite(mu)) and np.all(mu >= 0) and np.all(mu < 1)),
            "ratio_finite_and_at_least_one": bool(np.all(np.isfinite(ratio)) and np.all(ratio >= 1)),
            "point_scatterer_model_at_82_matches_recomputed_value": bool(abs(model82 - 2.835309) < 1e-5),
            "source_reported_finite_geometry_ratio_is_distinct": bool(abs(2.00 - model82) > 0.8)
        }
    }
    (ROOT / "ch50-figure-manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(manifest, indent=2))


if __name__ == "__main__":
    main()
