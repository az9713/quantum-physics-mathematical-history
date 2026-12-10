"""Short-time FPU alpha-chain diagnostics for Chapter 40.

Run with Python 3.11+, NumPy, and Matplotlib:
    python book/code/ch40-fpu-demo.py

This is a modern orthonormal fixed-end calculation, not a replay of LA-1940.
It integrates a 31-mass alpha chain with velocity Verlet and an independent
RK4 short-window comparison. Output files are chapter-prefixed.
"""
from __future__ import annotations

import json
import math
import platform
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


ROOT = Path(__file__).resolve().parents[1]
OUT_FIG = ROOT / "figures" / "ch40-mode-transfer.svg"
OUT_PNG = ROOT / "figures" / "ch40-mode-transfer.png"
OUT_JSON = ROOT / "research" / "ch40-fpu-demo-output.json"

N = 31
L = N + 1
MASS = 1.0
KAPPA = 1.0
ALPHA = 0.25
AMPLITUDE = 3.0
DT = 0.025
T_END = 200.0
SAMPLE_EVERY = 20

j = np.arange(1, N + 1, dtype=float)
k = np.arange(1, N + 1, dtype=float)
SINE = np.sqrt(2.0 / L) * np.sin(np.pi * np.outer(j, k) / L)
OMEGA = 2.0 * np.sqrt(KAPPA / MASS) * np.sin(np.pi * k / (2.0 * L))


def force(q: np.ndarray) -> np.ndarray:
    full = np.concatenate(([0.0], q, [0.0]))
    r = np.diff(full)
    stress = KAPPA * r + ALPHA * r * r
    return stress[1:] - stress[:-1]


def hamiltonian(q: np.ndarray, p: np.ndarray) -> float:
    r = np.diff(np.concatenate(([0.0], q, [0.0])))
    return float(np.dot(p, p) / (2.0 * MASS)
                 + np.sum(0.5 * KAPPA * r * r + (ALPHA / 3.0) * r**3))


def rhs(y: np.ndarray) -> np.ndarray:
    q, p = y[:N], y[N:]
    return np.concatenate((p / MASS, force(q)))


def rk4_step(y: np.ndarray, dt: float) -> np.ndarray:
    a = rhs(y)
    b = rhs(y + 0.5 * dt * a)
    c = rhs(y + 0.5 * dt * b)
    d = rhs(y + dt * c)
    return y + dt * (a + 2 * b + 2 * c + d) / 6.0


def verlet_step(q: np.ndarray, p: np.ndarray, dt: float) -> tuple[np.ndarray, np.ndarray]:
    p_half = p + 0.5 * dt * force(q)
    q_new = q + dt * p_half / MASS
    p_new = p_half + 0.5 * dt * force(q_new)
    return q_new, p_new


def modal_fractions(q: np.ndarray, p: np.ndarray) -> np.ndarray:
    Q = SINE.T @ q
    P = SINE.T @ p
    ek = 0.5 * (P * P / MASS + MASS * OMEGA * OMEGA * Q * Q)
    return ek / np.sum(ek)


def coupling_formula_check() -> float:
    """Compare the closed cubic coefficient with its finite defining sum."""
    bond_index = np.arange(L, dtype=float)
    mode_index = np.arange(1, N + 1, dtype=float)
    D = np.sqrt(2.0 / L) * (
        np.sin(np.pi * np.outer(bond_index + 1.0, mode_index) / L)
        - np.sin(np.pi * np.outer(bond_index, mode_index) / L)
    )
    direct = np.einsum("jk,jl,jm->klm", D, D, D, optimize=True)
    theta = np.pi * mode_index / (2.0 * L)

    def boundary_term(value: int) -> float:
        if value == 0:
            return 1.0
        if abs(value) == 2 * L:
            return -1.0
        return 0.0

    closed = np.zeros_like(direct)
    for i, ki in enumerate(range(1, N + 1)):
        for jdx, ell in enumerate(range(1, N + 1)):
            for mdx, mi in enumerate(range(1, N + 1)):
                bracket = (boundary_term(ki + ell + mi)
                           + boundary_term(ki + ell - mi)
                           + boundary_term(ki - ell + mi)
                           + boundary_term(-ki + ell + mi))
                closed[i, jdx, mdx] = (4.0 * np.sqrt(2.0) / np.sqrt(L)
                                       * np.sin(theta[i]) * np.sin(theta[jdx])
                                       * np.sin(theta[mdx]) * bracket)
    return float(np.max(np.abs(direct - closed)))


def initial_state() -> tuple[np.ndarray, np.ndarray]:
    # q_j = A sin(pi*j/L) corresponds to Q_1 = A sqrt(L/2).
    q = AMPLITUDE * np.sin(np.pi * j / L)
    return q, np.zeros(N, dtype=float)


def short_rk4_convergence(q0: np.ndarray, p0: np.ndarray) -> dict[str, float]:
    y0 = np.concatenate((q0, p0))
    end = 1.0
    states = []
    for step in (0.1, 0.05, 0.025):
        y = y0.copy()
        count = round(end / step)
        for _ in range(count):
            y = rk4_step(y, step)
        states.append(y)
    return {
        "rk4_dt_0.1_vs_0.05_state_norm": float(np.linalg.norm(states[0] - states[1])),
        "rk4_dt_0.05_vs_0.025_state_norm": float(np.linalg.norm(states[1] - states[2])),
        "rk4_refinement_ratio": float(np.linalg.norm(states[0] - states[1])
                                      / np.linalg.norm(states[1] - states[2])),
    }


def short_verlet_refinement(q0: np.ndarray, p0: np.ndarray) -> dict[str, float]:
    """Compare halved Verlet steps with a short-window fine RK4 reference."""
    horizon = 1.0
    y_ref = np.concatenate((q0.copy(), p0.copy()))
    fine = 0.00125
    for _ in range(round(horizon / fine)):
        y_ref = rk4_step(y_ref, fine)
    errors: list[float] = []
    for step in (0.05, 0.025, 0.0125):
        q, p = q0.copy(), p0.copy()
        for _ in range(round(horizon / step)):
            q, p = verlet_step(q, p, step)
        errors.append(float(np.linalg.norm(np.concatenate((q, p)) - y_ref)))
    return {
        "short_horizon": horizon,
        "reference_rk4_step": fine,
        "verlet_steps": [0.05, 0.025, 0.0125],
        "state_errors_against_rk4": errors,
        "halving_error_ratios": [errors[0] / errors[1], errors[1] / errors[2]],
    }


def main() -> None:
    q, p = initial_state()
    energy0 = hamiltonian(q, p)
    if not np.max(np.abs(np.diff(np.concatenate(([0.0], q, [0.0]))))) < KAPPA / abs(ALPHA):
        raise RuntimeError("initial bond strains are outside the stated low-strain box")
    if not energy0 < KAPPA**3 / (6.0 * ALPHA**2):
        raise RuntimeError("initial state is not below the proven trapping barrier")

    count = round(T_END / DT)
    times: list[float] = []
    fractions: list[np.ndarray] = []
    rel_energy: list[float] = []
    max_bond = 0.0
    for step in range(count + 1):
        if step % SAMPLE_EVERY == 0:
            times.append(step * DT)
            fractions.append(modal_fractions(q, p))
            rel_energy.append((hamiltonian(q, p) - energy0) / energy0)
        max_bond = max(max_bond, float(np.max(np.abs(np.diff(np.concatenate(([0.0], q, [0.0])))))))
        if step < count:
            q, p = verlet_step(q, p, DT)

    q0, p0 = initial_state()
    qr, pr = q0.copy(), p0.copy()
    for _ in range(200):
        qr, pr = verlet_step(qr, pr, DT)
    pr = -pr
    for _ in range(200):
        qr, pr = verlet_step(qr, pr, DT)
    reversibility = float(np.linalg.norm(qr - q0) + np.linalg.norm(pr + p0))

    t = np.asarray(times)
    frac = np.asarray(fractions)
    colors = ["#ff9b54", "#63d8ff", "#ff6f91", "#b8f36b", "#d58aff", "#ffd34e", "#76f0c6", "#ff7380"]
    fig, ax = plt.subplots(figsize=(10.2, 5.6))
    fig.patch.set_facecolor("#101820")
    ax.set_facecolor("#101820")
    for idx in range(8):
        ax.plot(t, frac[:, idx], color=colors[idx], lw=1.8, label=f"mode {idx+1}")
    ax.set(xlim=(0, T_END), ylim=(0, 1.02), xlabel="time (model units)",
           ylabel="fraction of harmonic energy",
           title="Short-time modal transfer in a 31-mass FPU α chain")
    ax.grid(True, color="#62717b", alpha=0.35)
    ax.tick_params(colors="#e7edf2")
    ax.xaxis.label.set_color("#e7edf2")
    ax.yaxis.label.set_color("#e7edf2")
    ax.title.set_color("#f5f7f9")
    for side in ax.spines.values():
        side.set_color("#82909a")
    leg = ax.legend(ncol=4, frameon=False, loc="center right", fontsize=8,
                    bbox_to_anchor=(0.995, 0.56))
    for label in leg.get_texts():
        label.set_color("#e7edf2")
    fig.text(0.5, 0.06, "m = κ = 1, α = 0.25, qⱼ(0) = 3 sin(πj/32), pⱼ(0) = 0; "
             "velocity Verlet Δt = 0.025. Harmonic modal shares sum to one by definition.",
             ha="center", color="#c6d0d8", fontsize=8)
    fig.subplots_adjust(left=0.09, right=0.98, top=0.9, bottom=0.23)
    OUT_FIG.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT_FIG, facecolor=fig.get_facecolor())
    fig.savefig(OUT_PNG, facecolor=fig.get_facecolor(), dpi=160)
    plt.close(fig)

    result = {
        "model": {"N": N, "L": L, "mass": MASS, "kappa": KAPPA, "alpha": ALPHA,
                  "beta": 0.0, "initial_displacement": "q_j=3 sin(pi*j/32)",
                  "initial_momentum": 0.0, "dt": DT, "end_time": T_END,
                  "integrator": "velocity-Verlet", "samples": len(times)},
        "barrier_energy": KAPPA**3 / (6.0 * ALPHA**2),
        "initial_hamiltonian": energy0,
        "maximum_absolute_bond_strain": max_bond,
        "maximum_relative_hamiltonian_deviation": float(np.max(np.abs(rel_energy))),
        "velocity_verlet_200_step_reverse_state_norm": reversibility,
        "short_window_independent_RK4": short_rk4_convergence(*initial_state()),
        "short_window_verlet_halving_against_RK4": short_verlet_refinement(*initial_state()),
        "maximum_mode_1_fraction_on_sample_grid": float(np.max(frac[:, 0])),
        "minimum_mode_1_fraction_on_sample_grid": float(np.min(frac[:, 0])),
        "cubic_mode_coupling_direct_sum_vs_closed_formula_max_abs": coupling_formula_check(),
        "environment": {"python": platform.python_version(), "numpy": np.__version__,
                        "matplotlib": matplotlib.__version__},
        "interpretation": "short-time numerical diagnostic; not a long-time return certificate",
    }
    OUT_JSON.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
