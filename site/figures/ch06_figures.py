"""C06 physical-model calculations, figures, and identified document crop."""
from pathlib import Path
import json
import platform

import fitz
from PIL import Image
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import mpmath as mp

ROOT = Path(__file__).resolve().parents[1]
H = 6.62607015e-34
E_CHARGE = 1.602176634e-19
C = 299792458.0
ME = 9.1093837139e-31
MP = 1.67262192595e-27
MA = 6.6446573450e-27
EPS0 = 8.8541878188e-12
HBAR = H / (2 * np.pi)
KAPPA = E_CHARGE ** 2 / (4 * np.pi * EPS0)
ALPHA = KAPPA / (HBAR * C)
A0 = HBAR ** 2 / (ME * KAPPA)
RY = ME * KAPPA ** 2 / (2 * HBAR ** 2)
MU_H = ME * MP / (ME + MP)
MU_HE = ME * MA / (ME + MA)


def ring_s(p):
    if p == 1:
        return 0.0
    return float(sum(1 / np.sin(np.pi * s / p) for s in range(1, p)) / 4)


def ring_modes(p):
    if p == 1:
        return [0.0]
    return [float(sum(np.sin(np.pi * ell * s / p) ** 2 /
                      np.sin(np.pi * s / p) ** 3
                      for s in range(1, p)) / 4) for ell in range(p)]


def energy(a, b, p=2, z=1):
    """Dimensionless energy E/Ry; a,b in infinite-mass Bohr lengths."""
    return p / a ** 2 + z ** 2 / b - 4 * p * z / np.sqrt(a * a + b * b) + 2 * p * ring_s(p) / a


def relaxed_radius(b, p=2, z=1):
    """Unique positive radial stationary root when 2z>S_p."""
    def target(a):
        return -1 + 2 * z * a ** 4 / (a * a + b * b) ** 1.5 - ring_s(p) * a
    lo, hi = 1e-10, max(1.0, 4 * b)
    while target(hi) <= 0:
        hi *= 2
    for _ in range(90):
        mid = (lo + hi) / 2
        if target(mid) > 0:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2


def molecule(p, z):
    u = 1 / np.sqrt((4 * p / z) ** (2 / 3) - 1)
    force = 2 * z / (1 + u * u) ** 1.5 - ring_s(p)
    aa = 1 / force
    bb = aa * u
    t5 = (1 + u * u) ** 2.5
    haa = 2 * z * (1 + 4 * u * u) / t5 - ring_s(p)
    hab = -6 * z * u / t5
    hbb = 6 * z / t5
    det = haa * hbb - hab * hab
    assert abs(det - 6 * z * force / t5) < 1e-12
    zeta = 2 * z * (1 - 2 * u * u) / t5
    return {"p": p, "Z": z, "b_over_a": float(u), "F": float(force),
            "a_over_a0": float(aa), "b_over_a0": float(bb),
            "energy_over_Ry": float(-p * force ** 2),
            "zeta": float(zeta), "q_p": float(max(ring_modes(p))),
            "minimum_vertical_curvature_coefficient": float(zeta - max(ring_modes(p))),
            "Haa_dimensionless": float(haa), "Hab_dimensionless": float(hab),
            "Hbb_dimensionless": float(hbb), "Hessian_det_dimensionless": float(det),
            "relaxed_curvature_coefficient": float(p * det / haa)}


ring_rows = [{"p": p, "S_p": ring_s(p), "q_p": max(ring_modes(p)),
              "neutral_vertical_strictly_positive": bool(p > max(ring_modes(p)))}
             for p in range(1, 17)]
mol = molecule(2, 1)
a_eq = mol["a_over_a0"] * A0
b_eq = mol["b_over_a0"] * A0
keff = KAPPA / a_eq ** 3 * mol["relaxed_curvature_coefficient"]
vib_hz = np.sqrt(keff / (2 * MP)) / (2 * np.pi)
lines = []
for name, z, mu, upper, lower in [
    ("H 3to2", 1, MU_H, 3, 2), ("H 4to2", 1, MU_H, 4, 2),
    ("H 5to2", 1, MU_H, 5, 2), ("H 2to1", 1, MU_H, 2, 1),
    ("He+ 6to4", 2, MU_HE, 6, 4), ("He+ 4to3", 2, MU_HE, 4, 3)]:
    delta = mu / ME * RY * z * z * (1 / lower ** 2 - 1 / upper ** 2)
    lines.append({"name": name, "upper": upper, "lower": lower,
                  "photon_eV_ignoring_external_recoil": float(delta / E_CHARGE),
                  "vacuum_wavelength_nm": float(H * C / delta * 1e9)})
checks = {}
for p in range(2, 17):
    weights = np.array([0.0] + [1 / np.sin(np.pi * s / p) ** 3 for s in range(1, p)])
    lap = np.array([[-weights[(k-j) % p] if k != j else sum(weights)
                     for k in range(p)] for j in range(p)])
    for ell, q in enumerate(ring_modes(p)):
        vec = np.exp(2j * np.pi * ell * np.arange(p) / p) / np.sqrt(p)
        assert np.max(np.abs(lap @ vec - 8 * q * vec)) < 3e-10
checks["circulant_eigenmode_max_residual_tolerance"] = "3e-10 forp2..16"
assert abs(relaxed_radius(mol["b_over_a0"]) - mol["a_over_a0"]) < 1e-12
checks["molecular_radius_stationarity_absolute_tolerance_a0"] = "1e-12"
checks["Hessian_determinant_identity_absolute_tolerance"] = "1e-12"
mp.mp.dps = 35


def lithium_force_ratio(q):
    integral = mp.quad(lambda th: 1 / mp.sqrt(1 + q*q - 2*q*mp.cos(th)),
                       [0, mp.pi]) / mp.pi
    derivative = mp.quad(lambda th: (mp.cos(th) - q) /
                         (1 + q*q - 2*q*mp.cos(th)) ** mp.mpf("1.5"),
                         [0, mp.pi]) / mp.pi
    inner = mp.mpf(3) - mp.mpf(1) / 4 + q*q*derivative
    outer = 3 - 2*(integral + q*derivative)
    return inner, outer


qlo, qhi = mp.mpf("0.15"), mp.mpf("0.5")
for _ in range(90):
    qmid = (qlo + qhi) / 2
    f1, f2 = lithium_force_ratio(qmid)
    if qmid - f2/f1 > 0:
        qhi = qmid
    else:
        qlo = qmid
q_li = (qlo + qhi) / 2
li_f1, li_f2 = lithium_force_ratio(q_li)
li_binding = 2*li_f1**2 + li_f2**2
assert abs(q_li - li_f2/li_f1) < mp.mpf("1e-26")
lithium = {"model": "Z3 innerp2 outerp1 uniformly averaged concentric rings",
           "ratio_a_inner_over_a_outer": float(q_li),
           "F_inner": float(li_f1), "F_outer": float(li_f2),
           "a_inner_over_a0": float(1/li_f1), "a_outer_over_a0": float(1/li_f2),
           "binding_over_Ry": float(li_binding),
           "ionization_after_core_relaxation_eV": float((li_binding - mp.mpf(121)/8) * RY / E_CHARGE),
           "frequency_inner_over_outer": float((li_f1/li_f2)**2),
           "quadrature_dps": 35, "selfconsistency_absolute_tolerance": "1e-26",
           "scope": "A radial selfconsistent solution, not a full stability proof or actualLi groundstate"}
result = {
    "environment": {"python": platform.python_version(), "numpy": np.__version__,
                    "matplotlib": matplotlib.__version__, "precision": "binary64"},
    "constants_SI": {"h_exact_J_s": H, "e_exact_C": E_CHARGE, "c_exact_m_s": C,
                     "electron_mass_kg_CODATA2022_central": ME,
                     "proton_mass_kg_CODATA2022_central": MP,
                     "alpha_mass_kg_CODATA2022_central": MA,
                     "epsilon0_F_m_CODATA2022_central": EPS0},
    "constant_source": "https://physics.nist.gov/cuu/Constants/Table/allascii.txt",
    "single_electron": {"a0_m": float(A0), "Ry_eV": float(RY / E_CHARGE),
                        "alpha": float(ALPHA), "H_mu_over_m": float(MU_H / ME),
                        "H_ground_binding_eV": float(MU_H / ME * RY / E_CHARGE),
                        "H_relative_ground_radius_m": float(ME / MU_H * A0),
                        "H_ground_revolution_Hz": float(2 * MU_H / ME * RY / H),
                        "formal_Larmor_time_at_a0_s": float(ME ** 2 * C ** 3 * A0 ** 3 / (4 * KAPPA ** 2)),
                        "He_vs_H_coefficient_ratio": float(4 * MU_HE / MU_H),
                        "He_even_member_vs_H_wavenumber_fraction_shift": float(MU_HE / MU_H - 1),
                        "helium_ring_first_ionization_eV": float(17 / 8 * RY / E_CHARGE),
                        "negative_H_ring_affinity_eV": float(RY / (8 * E_CHARGE))},
    "spectral_predictions": lines, "ring_thresholds": ring_rows,
    "molecule_models": [molecule(p, 1) for p in [1, 2, 3, 4]],
    "H2_model": {**mol, "ring_radius_m": float(a_eq),
                 "internuclear_separation_m": float(2 * b_eq),
                 "bond_energy_relative_to_two_H_eV": float((-mol["energy_over_Ry"] - 2) * RY / E_CHARGE),
                 "adiabatic_symmetric_stretch_Hz": float(vib_hz)},
    "correspondence_adjacent_ratios": {str(n): n * (2 * n - 1) / (2 * (n-1) ** 2)
                                      for n in [2, 5, 10, 50, 100]},
    "lithium_averaged_ring_example": lithium,
    "checks": checks,
    "limitations": ["Physical constantscentralvaluesusedwithoutcorrelationpropagation",
                    "All numerical spectralvalues are modelpredictionsinvacuum",
                    "Moleculeenergycurve is a common-ring constrainedbranch, notatomdissociationpath"]}
(ROOT / "code" / "ch06-results.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
plt.rcParams.update({"figure.facecolor": "#101820", "axes.facecolor": "#101820",
                     "text.color": "#e7edf4", "axes.labelcolor": "#e7edf4",
                     "xtick.color": "#c7d4df", "ytick.color": "#c7d4df",
                     "axes.edgecolor": "#7c91a5", "font.size": 12,
                     "svg.fonttype": "none", "savefig.facecolor": "#101820"})
colors = ["#68c9e8", "#ffca70", "#a9d18e", "#d6a8e8"]
fig, axes = plt.subplots(1, 2, figsize=(11.6, 4.6), constrained_layout=True)
binding = MU_H / ME * RY / E_CHARGE
for n in range(1, 8):
    en = -binding / n ** 2
    axes[0].plot([0, 1], [en, en], color=colors[0], lw=1.8)
    if n <= 4:
        axes[0].text(1.02, en, f"n={n}", fontsize=10, va="center")
axes[0].text(1.02, 0.35, "n≥5", fontsize=10, va="center")
axes[0].plot([0, 1.2], [0, 0], ls="--", color="#afbdcc", lw=1)
for idx, upper in enumerate([3, 4, 5]):
    xpos = 0.2 + idx * 0.28
    ei, ef = -binding / upper ** 2, -binding / 4
    axes[0].annotate("", xy=(xpos, ef), xytext=(xpos, ei),
                     arrowprops={"arrowstyle": "->", "color": colors[idx+1], "lw": 2})
axes[0].set(ylim=(-14.2, 0.8), xlim=(-0.1, 1.5), ylabel="internal energy (eV)",
            title="Hydrogen model: selected Balmer gaps", xticks=[])
ns = np.arange(2, 201)
ratio = ns * (2 * ns - 1) / (2 * (ns - 1) ** 2)
axes[1].semilogx(ns, ratio, color=colors[1], lw=2)
axes[1].axhline(1, ls="--", color="#afbdcc", lw=1)
axes[1].set(xlabel="upper principal number n", ylabel="transition / orbital frequency",
            title="Neighboring transitions recover fₙ", ylim=(0.9, 3.15))
axes[1].grid(alpha=0.18)
fig.savefig(ROOT / "figures" / "ch06-levels.svg")
fig.savefig(ROOT / "research" / "ch06-levels-preview.png", dpi=150)
plt.close(fig)

fig, axes = plt.subplots(1, 2, figsize=(11.6, 4.6), constrained_layout=True)
for i, p in enumerate([2, 3, 6]):
    cx = i * 3.1
    phase = np.linspace(0, 2*np.pi, 361)
    axes[0].plot(cx + np.cos(phase), np.sin(phase), color="#697d90", lw=1)
    ang = np.arange(p) * 2*np.pi/p
    axes[0].scatter(cx + np.cos(ang), np.sin(ang), color=colors[i], s=42)
    axes[0].scatter([cx], [0], color="#efad75", s=60, marker="+")
    axes[0].text(cx, -1.55, f"p={p}", ha="center")
axes[0].set(aspect="equal", ylim=(-2, 1.5), xlim=(-1.4, 7.7),
            title="Regular polygons; viewed along the axis", xticks=[], yticks=[])
ps = np.arange(1, 17)
axes[1].plot(ps, [row["S_p"] for row in ring_rows], color=colors[0], label="radial threshold Sₚ", lw=2)
axes[1].plot(ps, [row["q_p"] for row in ring_rows], color=colors[1], label="perpendicular threshold qₚ", lw=2)
axes[1].plot(ps, ps, color=colors[2], ls="--", label="neutral choice Z=p", lw=1.8)
axes[1].set(xlabel="electrons on one ring p", ylabel="nuclear charge number threshold",
            title="Two different existence/stability tests", xlim=(1, 16))
axes[1].legend(frameon=False, fontsize=9)
axes[1].grid(alpha=0.18)
fig.savefig(ROOT / "figures" / "ch06-rings.svg")
fig.savefig(ROOT / "research" / "ch06-rings-preview.png", dpi=150)
plt.close(fig)

fig, axes = plt.subplots(1, 2, figsize=(11.6, 4.8), constrained_layout=True)
aa, bb = mol["a_over_a0"], mol["b_over_a0"]
axes[0].plot([-aa, aa], [0, 0], color="#7f91a3", ls="--")
axes[0].plot([0, 0], [-bb, bb], color="#7f91a3", ls=":")
for xx in [-aa, aa]:
    for zz in [-bb, bb]:
        axes[0].plot([xx, 0], [0, zz], color="#536d82", lw=1)
axes[0].scatter([-aa, aa], [0, 0], color=colors[0], s=85)
axes[0].scatter([0, 0], [-bb, bb], color=colors[1], s=120, marker="+")
axes[0].text(-aa-0.1, 0.12, "−e", ha="right")
axes[0].text(aa+0.1, 0.12, "−e")
axes[0].text(0.1, bb+0.12, "+e")
axes[0].text(0.1, -bb-0.2, "+e")
axes[0].text(aa/2, -0.2, "a", ha="center")
axes[0].text(0.08, bb/2, "b")
axes[0].set(xlabel="x / a₀", ylabel="z / a₀", aspect="equal",
            xlim=(-1.6, 1.6), ylim=(-1.2, 1.2), title="H₂ ring model: an axial section")
bs = np.linspace(0.12, 3, 350)
curve = np.array([energy(relaxed_radius(b), b) for b in bs])
axes[1].plot(2*bs, curve, color=colors[0], lw=2, label="min over common-ring radius a")
axes[1].axhline(-2, color=colors[2], ls="--", label="two separated H atoms", lw=1.5)
axes[1].scatter([2*bb], [mol["energy_over_Ry"]], color=colors[1], s=40, zorder=5)
axes[1].set(xlabel="nuclear separation 2b / a₀", ylabel="constrained energy / Ry",
            xlim=(0.24, 6), ylim=(-2.5, 1), title="A restricted energy minimum")
axes[1].legend(frameon=False, fontsize=9, loc="upper right")
axes[1].grid(alpha=0.18)
fig.savefig(ROOT / "figures" / "ch06-molecule.svg")
fig.savefig(ROOT / "research" / "ch06-molecule-preview.png", dpi=150)
plt.close(fig)

doc = fitz.open(ROOT / "sources" / "primary" / "bohr1913_part1_original.pdf")
pix = doc[0].get_pixmap(matrix=fitz.Matrix(2, 2))
full = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
crop = (842, 480, 1676, 1180)
full.crop(crop).save(ROOT / "figures" / "ch06-bohr1913-first-page-crop.png")
print(json.dumps(result, indent=2))
