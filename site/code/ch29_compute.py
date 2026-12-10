"""Reproduce C29 finite algebra checks and quantitative scientific figures.

Units: hbar=1, wave speed=1; J=1 for the chain; beta*hbar=1 for
the string plot. Floating checks use IEEE binary64; no random inputs.
Numerical quadrature checks support, and do not replace, the HTML proofs.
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
from scipy.integrate import simpson
from scipy.sparse import csr_matrix, eye, kron

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "figures"
checks = []


def check(name, residual, tolerance=1e-12):
    value = float(residual)
    assert value <= tolerance, (name, value, tolerance)
    checks.append({"name": name, "residual": value,
                   "tolerance": tolerance, "passed": True})


def tensor(items):
    result = np.array([[1.0 + 0j]])
    for item in items:
        result = np.kron(result, item)
    return result


def local(op, site, length):
    return tensor([op if k == site else np.eye(2) for k in range(length)])


b = np.array([[0, 1], [0, 0]], dtype=complex)
z = np.diag([1.0, -1.0])
for length in range(2, 7):
    ident = np.eye(2**length)
    bs = [local(b, j, length) for j in range(length)]
    zs = [local(z, j, length) for j in range(length)]
    cs = []
    parity = ident.copy()
    for j in range(length):
        cs.append(parity @ bs[j])
        parity = parity @ zs[j]
    for j in range(length):
        check(f"L{length}: local number {j}", np.max(np.abs(
            cs[j].conj().T @ cs[j] - bs[j].conj().T @ bs[j])))
        for k in range(length):
            check(f"L{length}: CAR aa {j},{k}", np.max(np.abs(
                cs[j] @ cs[k] + cs[k] @ cs[j])))
            check(f"L{length}: CAR aadag {j},{k}", np.max(np.abs(
                cs[j] @ cs[k].conj().T + cs[k].conj().T @ cs[j]
                - (ident if j == k else 0))))
    for j in range(length - 1):
        check(f"L{length}: interior bond {j}", np.max(np.abs(
            cs[j].conj().T @ cs[j + 1]
            - bs[j].conj().T @ bs[j + 1])))
    check(f"L{length}: boundary parity", np.max(np.abs(
        bs[-1].conj().T @ bs[0] + parity @ cs[-1].conj().T @ cs[0])))

# A finite occupation truncation supports an exact low-occupation core check.
cut = 24
ann = np.diag(np.sqrt(np.arange(1, cut)), 1)
check("boson CCR on protected core", np.max(np.abs(
    (ann @ ann.T - ann.T @ ann - np.eye(cut))[:, :cut - 1])))

# Compare the exact finite-mode local energy with its full normal-order form.
cut = 22
small_a = csr_matrix(np.diag(np.sqrt(np.arange(1, cut)), 1))
small_i = eye(cut, format="csr")
ops = [kron(small_a, small_i), kron(small_i, small_a)]
string_length, interval = 7.0, 2.3
omega = np.pi * np.array([1., 2.]) / string_length
diff = omega[:, None] - omega[None, :]
summ = omega[:, None] + omega[None, :]
D = interval * np.sinc(interval * diff / np.pi)
S = np.sin(interval * summ) / summ
A = np.sqrt(omega[:, None] * omega[None, :]) * D / string_length
B = np.sqrt(omega[:, None] * omega[None, :]) * S / string_length
q = [(op + op.T) / np.sqrt(string_length * w)
     for op, w in zip(ops, omega)]
qd = [-1j * np.sqrt(w / string_length) * (op - op.T)
      for op, w in zip(ops, omega)]
direct = csr_matrix((cut**2, cut**2), dtype=complex)
normal = (interval / (2 * string_length) * sum(omega)
          * eye(cut**2, format="csr", dtype=complex))
for j in range(2):
    for k in range(2):
        direct += 0.25 * (qd[j] @ qd[k] * (D[j, k] - S[j, k])
                         + omega[j] * omega[k] * q[j] @ q[k]
                         * (D[j, k] + S[j, k]))
        normal += (A[j, k] * ops[j].T @ ops[k]
                   + 0.5 * B[j, k]
                   * (ops[j] @ ops[k] + ops[j].T @ ops[k].T))
protected = np.array([j * cut + k for j in range(cut - 2)
                      for k in range(cut - 2)])
delta = (direct - normal)[:, protected].toarray()
check("local string energy normal ordering on core", np.max(np.abs(delta)))
rs = np.array([0.1, 0.2])
prob = np.kron((1 - rs[0]) * rs[0]**np.arange(cut),
               (1 - rs[1]) * rs[1]**np.arange(cut))
prob /= prob.sum()
mean = np.dot(prob, direct.diagonal()).real
second = np.dot(prob, (direct @ direct).diagonal()).real
nbar = rs / (1 - rs)
formula_mean = interval / string_length * np.sum(omega * (nbar + .5))
formula_var = np.sum(A**2 * nbar[:, None] * (1 + nbar[None, :]))
formula_var += .5 * np.sum(B**2 * (
    (1 + nbar[:, None]) * (1 + nbar[None, :])
    + nbar[:, None] * nbar[None, :]))
check("thermal string mean with controlled geometric cutoff",
      abs(mean - formula_mean), 1e-10)
check("thermal string variance with controlled geometric cutoff",
      abs(second - mean**2 - formula_var), 1e-10)


def continuum_variance(a, points):
    """Simpson quadrature on the fixed band [1,3], hbar=beta=1."""
    ws = np.linspace(1., 3., points)
    n = 1 / np.expm1(ws)
    rows = np.empty(points)
    vacuum_rows = np.empty(points)
    for j, w in enumerate(ws):
        d = a * np.sinc(a * (w - ws) / np.pi)
        s = np.sin(a * (w + ws)) / (w + ws)
        kernel = w * ws * (
            n[j] * (1 + n) * d**2
            + .5 * ((1 + n[j]) * (1 + n) + n[j] * n) * s**2)
        rows[j] = simpson(kernel, x=ws)
        vacuum_rows[j] = simpson(.5 * w * ws * s**2, x=ws)
    return (float(simpson(rows, x=ws) / np.pi**2),
            float(simpson(vacuum_rows, x=ws) / np.pi**2))


ws = np.linspace(1., 3., 4001)
ns = 1 / np.expm1(ws)
bulk = float(simpson(ws**2 * ns * (1 + ns), x=ws) / np.pi)
intervals = [1., 2., 4., 8., 16., 32., 64.]
continuum = []
for a in intervals:
    low = continuum_variance(a, 801)
    high = continuum_variance(a, 1601)
    check(f"continuum quadrature a={a}", abs(low[0] - high[0]), 3e-6)
    continuum.append({"a": a, "variance": high[0],
                      "variance_per_length": high[0] / a,
                      "vacuum_boundary_variance": high[1],
                      "quadrature_difference": abs(low[0] - high[0])})
assert abs(continuum[-1]["variance_per_length"] / bulk - 1) < .03

plt.rcParams.update({"font.family": "DejaVu Serif", "font.size": 11,
                     "text.color": "#e7edf6", "axes.labelcolor": "#e7edf6",
                     "xtick.color": "#c7d0df", "ytick.color": "#c7d0df",
                     "axes.edgecolor": "#7b879b", "svg.fonttype": "none"})
fig, axes = plt.subplots(1, 2, figsize=(10, 3.7), facecolor="#111a2a")
for ax in axes:
    ax.set_facecolor("#111a2a")
    ax.grid(alpha=.18)
w = np.linspace(1, 3, 1201)
a = 8.
axes[0].plot(w, np.sinc(a * (w - 2) / np.pi)**2,
             color="#82c7ff", label="Difference kernel D²/a²")
axes[0].plot(w, (np.sin(a * (w + 2)) / (a * (w + 2)))**2,
             color="#f4b56a", label="Sum kernel S²/a²")
axes[0].set(xlabel="Angular frequency ω (speed-one units)",
            ylabel="Normalized squared kernel", xlim=(1, 3), ylim=(0, 1.08))
axes[0].legend(loc="lower center", bbox_to_anchor=(.5, 1.01),
               fontsize=9, facecolor="#18243a", labelcolor="#e7edf6")
axes[1].semilogx(intervals,
                 [v["variance_per_length"] for v in continuum],
                 "o-", color="#82c7ff", label="Full regulated variance / a")
axes[1].axhline(bulk, color="#f4b56a", linestyle="--",
                label="Proved bulk limit")
axes[1].set(xlabel="Interval length a (speed-one units)",
            ylabel="Variance per length (ℏ = 1)", xlim=(.8, 80))
axes[1].legend(loc="lower right", fontsize=9, facecolor="#18243a",
               labelcolor="#e7edf6")
fig.tight_layout(pad=1.5)
fig.savefig(OUT / "ch29-kernels.svg", facecolor=fig.get_facecolor())
fig.savefig(OUT / "ch29-kernels.png", dpi=150, facecolor=fig.get_facecolor())
plt.close(fig)

# Quantitative parity-resolved ring figure: every state in the physical sector.
length = 6
fig, ax = plt.subplots(figsize=(8, 3.8), facecolor="#111a2a")
ax.set_facecolor("#111a2a")
ring_data = {}
ring_bs = [local(b, j, length) for j in range(length)]
spin_ring = np.zeros((2**length, 2**length), dtype=complex)
for j in range(length):
    hop = ring_bs[j].conj().T @ ring_bs[(j + 1) % length]
    spin_ring -= hop + hop.conj().T
for col, p in enumerate([1, -1]):
    qs = 2 * np.pi * (np.arange(length) + (0.5 if p == 1 else 0)) / length
    energies = -2 * np.cos(qs)
    nvalues, evals = [], []
    for mask in range(2**length):
        bits = np.array([(mask >> j) & 1 for j in range(length)])
        number = int(bits.sum())
        if (-1)**number == p:
            nvalues.append(number)
            evals.append(float(energies @ bits))
    ring_data[str(p)] = {"momenta": qs.tolist(), "one_particle": energies.tolist(),
                         "many_particle_count": len(evals)}
    indices = [state for state in range(2**length)
               if (-1)**state.bit_count() == p]
    exact_evals = np.linalg.eigvalsh(spin_ring[np.ix_(indices, indices)])
    check(f"spin ring p={p} spectrum against fermion sum",
          np.max(np.abs(exact_evals - np.sort(evals))), 2e-12)
    ax.scatter(np.array(nvalues) + (-.09 if p == 1 else .09), evals,
               marker="_", s=350, linewidth=2,
               color="#82c7ff" if p == 1 else "#f4b56a",
               label="Even: antiperiodic" if p == 1 else "Odd: periodic")
    check(f"parity sector p={p} state count", abs(len(evals) - 2**(length - 1)))
ax.set(xlabel="Total particle number N", ylabel="Energy / J (μ = 0)",
       xticks=range(length + 1), xlim=(-.5, 6.5), ylim=(-4.5, 4.5))
ax.grid(alpha=.18)
ax.legend(loc="upper right", facecolor="#18243a", labelcolor="#e7edf6")
fig.tight_layout(pad=1.5)
fig.savefig(OUT / "ch29-ring.svg", facecolor=fig.get_facecolor())
fig.savefig(OUT / "ch29-ring.png", dpi=150, facecolor=fig.get_facecolor())
plt.close(fig)

# Independent joint-diagonal states test the covariance correction, rather
# than assuming occupation diagonality implies a tensor product.
joint_cases = {"correlated00_11": [((0, 0), .5), ((1, 1), .5)],
               "fixed_total20_02": [((2, 0), .5), ((0, 2), .5)]}
for label, states in joint_cases.items():
    joint_prob = np.zeros(cut**2)
    for occupation, weight in states:
        joint_prob[occupation[0] * cut + occupation[1]] = weight
    means = sum(weight * np.array(n) for n, weight in states)
    cov = sum(weight * np.outer(np.array(n) - means, np.array(n) - means)
              for n, weight in states)
    predicted = sum(A[j, j] * A[k, k] * cov[j, k]
                    for j in range(2) for k in range(2))
    for n, weight in states:
        for j in range(2):
            predicted += weight * B[j, j]**2 / 4 * (
                (n[j] + 1) * (n[j] + 2) + n[j] * (n[j] - 1))
            for k in range(2):
                if j != k:
                    predicted += weight * (A[j, k]**2 * n[j] * (1 + n[k])
                        + .5 * B[j, k]**2 * (
                            (1 + n[j]) * (1 + n[k]) + n[j] * n[k]))
    observed_mean = np.dot(joint_prob, direct.diagonal()).real
    observed_var = np.dot(joint_prob, (direct @ direct).diagonal()).real - observed_mean**2
    check(label + " full joint-diagonal variance", abs(observed_var - predicted))
    joint_factor = sum(w * (2*n[0]+1)*(2*n[1]+1) for n, w in states)
    check(label + " joint square factor is five", abs(joint_factor - 5))

# Both parity Fourier bases are complete, including degenerate eigenvalues.
for length in range(3, 10):
    for theta in [0., .5]:
        momenta = 2*np.pi*(np.arange(length)+theta)/length
        fourier = np.exp(1j*np.outer(np.arange(1, length+1), momenta))/np.sqrt(length)
        check(f"ring Fourier orthonormal L{length} theta{theta}",
              np.max(abs(fourier.conj().T @ fourier - np.eye(length))), 5e-14)

# Two-fermion printed normalization versus the modern isometry.
wedge = np.array([1., -1.])/np.sqrt(2)
check("modern two-fermion occupation coefficient", abs(np.sqrt(2)*wedge[0]-1))
check("printed division gives norm squared one quarter",
      abs(abs(wedge[0]/np.sqrt(2))**2-.25))

# Exact finite sine-window count, with no extra factor for ordered pairs.
length = 3
fermions = []
parity = np.eye(2**length)
for j in range(length):
    fermions.append(parity @ local(b, j, length))
    parity = parity @ local(z, j, length)
freq = np.pi*np.arange(1, length+1)/7
dd = 2.3*np.sinc(2.3*(freq[:, None]-freq[None, :])/np.pi)
ss = np.sin(2.3*(freq[:, None]+freq[None, :]))/(freq[:, None]+freq[None, :])
window = (dd-ss)/7
count_op = sum(window[j, k]*fermions[j].conj().T @ fermions[k]
               for j in range(length) for k in range(length))
fm = np.array([.2, .4, .7])
fp = np.array([1.])
for m in fm:
    fp = np.kron(fp, [1-m, m])
count_mean = np.dot(fp, np.diag(count_op)).real
count_var = np.dot(fp, np.diag(count_op @ count_op)).real-count_mean**2
check("fermion sine-window single ordered sum", abs(
    count_var-np.sum(abs(window)**2*fm[:, None]*(1-fm[None, :]))))
for j in range(length):
    nj = fermions[j].conj().T @ fermions[j]
    check(f"same-mode fermion n(1-n) zero j{j}", np.max(abs(nj@(np.eye(2**length)-nj))))

# Dyson odd-order norm remainder at fixed block, detuning and time.
from scipy.linalg import expm
for detuning, coupling, time in [(0., .03, 2.), (1., .03, 2*np.pi),
                                  (5., .04, .7)]:
    block = np.array([[-detuning/2, coupling], [coupling, detuning/2]])
    amplitude = (expm(1j*np.diag([-detuning/2, detuning/2])*time)
                 @ expm(-1j*block*time))[1, 0]
    first = (-1j*coupling*time if detuning == 0 else
             coupling*(1-np.exp(1j*detuning*time))/detuning)
    bound = np.sinh(abs(coupling*time))-abs(coupling*time)
    check(f"Dyson odd remainder Delta{detuning}",
          max(0, abs(amplitude-first)-bound), 2e-14)
check("resonant exact node vs leading pi squared", abs(np.sin(np.pi)**2))

result = {"environment": {"python": platform.python_version(),
                           "numpy": np.__version__, "scipy": scipy.__version__,
                           "matplotlib": matplotlib.__version__},
          "units": "hbar=1; speed=1; J=1; beta*hbar=1 for continuum",
          "checks": checks, "check_count": len(checks),
          "string_finite": {"l": string_length, "a": interval,
                            "matrix_mean": mean, "formula_mean": formula_mean,
                            "matrix_variance": second - mean**2,
                            "formula_variance": formula_var,
                            "occupation_cutoff": cut,
                            "geometric_tail_bound": float(sum(rs**cut))},
          "continuum_band": [1, 3], "bulk_variance_per_length": bulk,
          "continuum": continuum, "ring_L6": ring_data,
          "figures": {name: hashlib.sha256((OUT / name).read_bytes()).hexdigest()
                      for name in ["ch29-kernels.svg", "ch29-ring.svg"]}}
(ROOT / "code" / "ch29-results.json").write_text(
    json.dumps(result, indent=2), encoding="utf-8")
print(json.dumps({"checks": len(checks), "all_passed": True,
                  "bulk_variance_per_length": bulk,
                  "last_variance_per_length": continuum[-1]["variance_per_length"],
                  "thermal_variance_residual": abs(second - mean**2 - formula_var)},
                 indent=2))
