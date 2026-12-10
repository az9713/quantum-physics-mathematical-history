"""Reproduce C26 synthetic molecular models; no empirical surface is fitted."""
from pathlib import Path
import hashlib
import json
import math
import platform
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import scipy
from scipy import constants as sc
from scipy.integrate import quad
from scipy.special import eval_hermite
import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
FIG = ROOT / "figures"
OUT = ROOT / "code/ch26-results.json"
plt.rcParams.update({
    "figure.facecolor": "#101827", "axes.facecolor": "#101827",
    "axes.edgecolor": "#aab8cc", "axes.labelcolor": "#ecf2fa",
    "text.color": "#ecf2fa", "xtick.color": "#c7d3e3",
    "ytick.color": "#c7d3e3", "grid.color": "#334155",
    "font.family": "DejaVu Sans", "font.size": 11,
    "svg.fonttype": "none", "path.simplify": False, "savefig.facecolor": "#101827",
})
COLORS = ["#69d4ed", "#f4b469"]
H = sc.h
HBAR = sc.hbar
EV = sc.e
U = sc.physical_constants["atomic mass constant"][0]
ME = sc.m_e
ANG = 1e-10
report = {
    "environment": {"python": sys.version, "platform": platform.platform(),
                    "numpy": np.__version__, "scipy": scipy.__version__,
                    "matplotlib": matplotlib.__version__,
                    "sympy": sp.__version__},
    "precision": "float64; exact SymPy integer polynomial check",
    "tolerances": {"norm": 2e-12, "matrix_inequality_eV": 2e-12,
                   "quadrature_abs": 2e-12, "quadrature_rel": 2e-12},
    "constants": {"h_Js": H, "hbar_Js": HBAR, "e_C": EV,
                  "atomic_mass_kg": U, "electron_mass_kg": ME,
                  "source": "scipy.constants CODATA; h and e are exact SI"},
    "assumptions": ["synthetic scalar nonrelativistic models",
                    "no measured molecular potential surfaces",
                    "fixed finite nuclear grid for band theorem",
                    "whole-line oscillator for overlap integrals",
                    "all figures reproducible from this file"],
}


def save(fig, name):
    fig.savefig(FIG / name, format="svg")
    plt.close(fig)


def style(ax):
    ax.grid(axis="y", alpha=0.7)
    ax.spines[["top", "right"]].set_visible(False)
    ax.set_axisbelow(True)


# Harmonic and rigid-rotor scalings.
stiffness = 500.0  # N/m
r0 = ANG
scales = []
fig, axes = plt.subplots(1, 2, figsize=(10.2, 4.7), layout="constrained")
for i, multiple in enumerate([1.0, 2.0]):
    mass = multiple * U
    omega = math.sqrt(stiffness / mass)
    ell = math.sqrt(HBAR / (mass * omega))
    vib = HBAR * omega / EV
    rot = HBAR**2 / (2 * mass * r0**2) / EV
    scales.append({"mass_u": multiple, "omega_rad_s": omega,
                   "vibrational_gap_eV": vib, "rotor_B_eV": rot,
                   "oscillator_length_A": ell / ANG,
                   "ell_over_R0": ell / r0,
                   "ground_x_rms_A": ell / (ANG * math.sqrt(2)),
                   "negative_radius_probability": 0.5 * math.erfc(r0 / ell),
                   "negative_radius_bound":
                   math.exp(-(r0 / ell)**2) * ell / (2*r0*math.sqrt(math.pi))})
    for v in range(4):
        y = vib * (v + 0.5)
        axes[0].plot([i - .22, i + .22], [y, y],
                     color=COLORS[i], lw=2.2)
        axes[0].text(i + .25, y, f"v={v}", va="center", fontsize=9)
    for j in range(5):
        y = 1000 * rot * j * (j + 1)
        axes[1].plot([i - .22, i + .22], [y, y],
                     color=COLORS[i], lw=2.2)
        axes[1].text(i + .25, y, f"j={j}", va="center", fontsize=9)
for ax in axes:
    ax.set_xlim(-.4, 1.7)
    ax.set_xticks([0, 1], ["1 u", "2 u"])
    ax.set_xlabel("Nuclear reduced mass")
    style(ax)
axes[0].set_ylabel("Energy above surface minimum (eV)")
axes[0].set_title("Harmonic vibration", loc="left")
axes[0].set_ylim(-.02, 1.4)
axes[1].set_ylabel("Rotational energy (meV)")
axes[1].set_title("Rigid rotation; enlarged scale", loc="left")
axes[1].set_ylim(-2, 48)
save(fig, "ch26-scales.svg")
report["scales"] = scales
assert abs(scales[1]["vibrational_gap_eV"] /
           scales[0]["vibrational_gap_eV"] - 1/math.sqrt(2)) < 1e-14
assert abs(scales[1]["rotor_B_eV"] /
           scales[0]["rotor_B_eV"] - .5) < 1e-14

# Normalization and Franck--Condon factors.
fig, ax = plt.subplots(figsize=(9.4, 4.5), layout="constrained")
fc = []
v_indices = np.arange(13)
for i, s in enumerate([.2, 2.0]):
    weights = np.array([math.exp(-s)*s**v/math.factorial(v)
                        for v in range(13)])
    ax.bar(v_indices + (i-.5)*.37, weights, width=.35,
           color=COLORS[i], label=f"S = {s:g}")
    overlaps = []
    shift = math.sqrt(2*s)  # ell=1, dimensionless coordinate
    for v in range(8):
        def integrand(x):
            return (eval_hermite(v, x-shift) *
                    math.exp(-((x-shift)**2+x*x)/2) /
                    math.sqrt(math.pi * 2**v * math.factorial(v)))
        integral, error = quad(integrand, -np.inf, np.inf,
                               epsabs=2e-12, epsrel=2e-12)
        exact = math.exp(-s/2)*(-math.sqrt(s))**v/math.sqrt(math.factorial(v))
        assert abs(integral-exact) < 2e-12
        overlaps.append({"v": v, "integral": integral,
                         "analytic": exact, "quad_error": error})
    fc.append({"S": s, "displayed_weights_v0_to_12": weights.tolist(),
               "omitted_tail_above_12": math.fsum(math.exp(-s)*s**v/math.factorial(v)
                                                  for v in range(13, 101)),
               "sum_first_five": float(weights[:5].sum()),
               "overlap_checks": overlaps})
ax.set(xlabel="Final vibrational index v", ylabel="Overlap probability",
       xlim=(-.65, 12.65), ylim=(0, .9))
ax.set_xticks(np.arange(13))
ax.legend(facecolor="#172237", edgecolor="#56657a", labelcolor="#ecf2fa")
style(ax)
save(fig, "ch26-franck-condon.svg")
report["franck_condon"] = fc

# Avoided crossing in explicit eV, angstrom units.
x = np.linspace(-1, 1, 1601)
fig, axes = plt.subplots(1, 2, figsize=(10.4, 4.6), layout="constrained")
crossings = []
for i, delta in enumerate([.2, .05]):
    alpha = 1.0  # eV/angstrom
    rho = np.sqrt((alpha*x)**2 + delta**2)
    coupling = alpha*delta/(2*rho**2)
    theta = np.arctan2(delta, alpha*x)
    plus = np.stack([np.cos(theta/2), np.sin(theta/2)], axis=1)
    minus = np.stack([-np.sin(theta/2), np.cos(theta/2)], axis=1)
    hm = np.zeros((len(x), 2, 2))
    hm[:, 0, 0] = alpha*x
    hm[:, 1, 1] = -alpha*x
    hm[:, 0, 1] = hm[:, 1, 0] = delta
    res = np.einsum("nij,nj->ni", hm, minus) + rho[:, None]*minus
    norm_error = float(np.max(np.abs(np.sum(minus**2, axis=1)-1)))
    residual = float(np.max(np.abs(res)))
    assert norm_error < 2e-12 and residual < 2e-12
    geo_peak = HBAR**2/(8*U) * (alpha/ANG/delta)**2 / EV
    crossings.append({"delta_eV": delta, "min_gap_eV": 2*delta,
                      "coupling_peak_inverse_A": alpha/(2*delta),
                      "geometric_peak_eV_at_one_u": geo_peak,
                      "norm_error": norm_error, "eigen_residual_eV": residual})
    label = f"delta = {delta:.2f} eV"
    axes[0].plot(x, rho, color=COLORS[i], label=label, lw=1.8)
    axes[0].plot(x, -rho, color=COLORS[i], lw=1.8)
    axes[1].plot(x, coupling, color=COLORS[i], label=label, lw=1.8)
for ax in axes:
    ax.set_xlabel("Nuclear displacement x (Å)")
    ax.set_xlim(-1, 1)
    ax.legend(facecolor="#172237", edgecolor="#56657a",
              labelcolor="#ecf2fa", fontsize=9)
    style(ax)
axes[0].set_ylabel("Electronic energy (eV)")
axes[0].set_title("Two clamped electronic states", loc="left")
axes[1].set_ylabel("Magnitude of derivative coupling (Å⁻¹)")
axes[1].set_title("A shrinking gap sharpens the coupling", loc="left")
axes[1].set_ylim(-.2, 10.8)
save(fig, "ch26-crossing.svg")
report["avoided_crossings"] = crossings

# Finite molecular grid theorem: eigenvalue and leakage checks.
grid = np.linspace(-2, 2, 21)
step = grid[1]-grid[0]
delta = .2
spring = .01
mass0 = 10000*ME
t0 = HBAR**2/(2*mass0*(step*ANG)**2)/EV
kn = t0*(2*np.eye(21)-np.eye(21, k=1)-np.eye(21, k=-1))
kin = np.kron(kn, np.eye(2))
dmat = np.zeros((42, 42))
jlow = np.zeros((42, 21))
jhigh = np.zeros((42, 21))
for j, xx in enumerate(grid):
    rho = math.hypot(xx, delta)
    theta = math.atan2(delta, xx)
    dmat[2*j:2*j+2, 2*j:2*j+2] = np.array([
        [xx+rho+spring*xx**2/2, delta],
        [delta, -xx+rho+spring*xx**2/2]])
    jlow[2*j:2*j+2, j] = [-math.sin(theta/2), math.cos(theta/2)]
    jhigh[2*j:2*j+2, j] = [math.cos(theta/2), math.sin(theta/2)]
assert np.linalg.norm([email omitted](21)) < 2e-12
k_norm = np.linalg.norm(kn, 2)
band = []
for eta in [1., .5, .25, .125]:
    full = dmat+eta*kin
    amat = jlow.T@full@jlow
    cmat = jhigh.T@full@jhigh
    bmat = jhigh.T@full@jlow
    b_norm = np.linalg.norm(bmat, 2)
    gap = .4-.02-2*eta*k_norm
    assert gap > 0
    ew, evectors = np.linalg.eigh(full)
    alpha = np.linalg.eigvalsh(amat)
    errors = alpha-ew[:21]
    bound = 2*b_norm**2/gap
    assert errors.min() > -2e-12 and errors.max() < bound+2e-12
    assert ew[20] < .4-eta*k_norm
    assert ew[21] >= .4-eta*k_norm-2e-12
    p_norms = np.linalg.norm(jlow.T@evectors[:, :21], axis=0)
    q_norms = np.linalg.norm(jhigh.T@evectors[:, :21], axis=0)
    max_ratio = float(np.max(q_norms/p_norms))
    assert max_ratio < b_norm/gap+2e-12
    # A fixed normalized low-band initial wave, evolved for 10 fs.
    chi = np.exp(-grid**2/.3)
    chi /= np.linalg.norm(chi)
    tau = 1e-14/(HBAR/EV)  # t/hbar in inverse eV
    ae, av = np.linalg.eigh(amat)
    exact = evectors@(np.exp(-1j*tau*ew)*(evectors.T@(jlow@chi)))
    compressed = jlow@(av@(np.exp(-1j*tau*ae)*(av.T@chi)))
    dyn_error = np.linalg.norm(exact-compressed)
    assert dyn_error <= tau*b_norm+2e-12
    band.append({"eta": eta, "k_norm_eV": float(k_norm),
                 "Delta_lower_bound_eV": float(gap),
                 "b_norm_eV": float(b_norm),
                 "energy_error_bound_eV": float(bound),
                 "max_observed_energy_error_eV": float(errors.max()),
                 "max_observed_leakage_ratio": max_ratio,
                 "leakage_ratio_bound": float(b_norm/gap),
                 "time_s": 1e-14, "time_error": float(dyn_error),
                 "time_error_bound": float(tau*b_norm)})
report["grid"] = {"sites_A": grid.tolist(), "q": 2, "N": 21,
                  "reference_mass_electron_masses": 10000,
                  "K_spring_eV_per_A2": spring, "delta_eV": delta,
                  "boundary": "zero exterior values, second difference",
                  "kinetic_coefficient_eV": t0, "bands": band}

# Exact ring, normalization, periodicity and inverse-gap bounds.
a = 1.  # meV
b = 100.  # meV
ring = []
for kk in [.5, 1.5, 2.5, 5.5]:
    ll = math.hypot(b, a*kk)
    vector = np.array([-1j*a*kk/math.sqrt(2*ll*(ll+b)),
                       math.sqrt((ll+b)/(2*ll))])
    matrix = np.array([[b, 1j*a*kk], [-1j*a*kk, -b]])
    assert np.linalg.norm(matrix@vector+ll*vector) < 2e-12
    assert abs(np.vdot(vector, vector)-1) < 2e-12
    correction = (a*kk)**2/(ll+b)
    weight = (a*kk)**2/(2*ll*(ll+b))
    assert correction <= a*a*kk*kk/(2*b)
    assert weight <= a*a*kk*kk/(4*b*b)
    ring.append({"k": kk, "a_meV": a, "b_meV": b,
                 "energy_error_meV": correction,
                 "upper_component_probability": weight,
                 "energy_bound_meV": a*a*kk*kk/(2*b),
                 "leakage_probability_bound": a*a*kk*kk/(4*b*b)})
report["ring"] = ring
theta = np.linspace(0, 2*np.pi, 1201)
phi = np.stack([-np.sin(theta/2), np.cos(theta/2)], axis=1)
assert np.max(abs(np.sum(phi**2, axis=1)-1)) < 2e-12
assert np.linalg.norm(phi[-1]+phi[0]) < 2e-12
fig, ax = plt.subplots(figsize=(9.4, 4.4), layout="constrained")
ax.plot(theta/np.pi, phi[:, 0], color=COLORS[0],
        label="First electronic component", lw=2)
ax.plot(theta/np.pi, phi[:, 1], color=COLORS[1],
        label="Second electronic component", lw=2)
ax.set(xlabel="Nuclear angle θ / π", ylabel="Real electronic amplitude",
       xlim=(-.03, 2.03), ylim=(-1.15, 1.15))
ax.set_xticks([0, .5, 1, 1.5, 2])
ax.legend(loc="upper right", facecolor="#172237", edgecolor="#56657a",
          labelcolor="#ecf2fa")
style(ax)
save(fig, "ch26-phase.svg")

# Exact cubic polynomial simplification and source-frequency discrepancy.
vv = sp.symbols("v", integer=True, nonnegative=True)
cubic = (vv*(vv-1)*(vv-2)/3+9*vv**3-9*(vv+1)**3
         -(vv+1)*(vv+2)*(vv+3)/3)
assert sp.expand(cubic+30*vv**2+30*vv+11) == 0
report["symbolic"] = {
    "cubic_denominator_polynomial": str(sp.expand(cubic)),
    "original_printed_frequency_divided_by_recomputed": .5,
    "original_pages": [478, 483],
    "status": "literal discrepancy, no cause or erratum inferred"}
report["problem_26_5"] = {
    "Delta_eV": .91, "energy_bound_eV": 2*.003**2/.91,
    "component_ratio": .003/.91,
    "squared_component_ratio": (.003/.91)**2}
report["figures"] = []
for name in ["ch26-scales.svg", "ch26-franck-condon.svg",
             "ch26-crossing.svg", "ch26-phase.svg"]:
    path = FIG / name
    report["figures"].append({
        "file": str(path.relative_to(ROOT)),
        "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        "bytes": path.stat().st_size})
OUT.write_text(json.dumps(report, indent=2)+"\n", encoding="utf-8")
print(json.dumps({"scales": scales, "crossings": crossings, "ring": ring,
                  "grid": band, "problems": report["problem_26_5"]}, indent=2))
