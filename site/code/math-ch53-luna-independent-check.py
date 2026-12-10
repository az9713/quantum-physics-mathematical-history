"""Independent spot checks for the exact C53 candidate recorded in the JSON output."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import numpy as np
import sympy as sp


ROOT = Path(__file__).resolve().parents[2]
chapter = ROOT / "book" / "chapters" / "ch53.html"

# Goldstone Hessian and the O(n) generator that reaches every transverse direction.
n = 4
lam, v = sp.symbols("lambda v", positive=True, real=True)
phi = sp.symbols(f"phi0:{n}", real=True)
V = lam / 4 * (sum(x * x for x in phi) - v**2) ** 2
H = sp.hessian(V, phi).subs({phi[0]: v, **{phi[i]: 0 for i in range(1, n)}})
assert H == sp.diag(2 * lam * v**2, 0, 0, 0)

eta = sp.Matrix(sp.symbols("eta0:4", real=True))
u = sp.Matrix(sp.symbols("u0:4", real=True))
T = (u * eta.T - eta * u.T) / (eta.dot(eta))
assert all(sp.simplify(z) == 0 for z in T + T.T)
assert all(sp.simplify(z) == 0 for z in T * eta - (u - eta * eta.dot(u) / eta.dot(eta)))

# The source's massless-packet norm and the chapter's unit-normalized Gaussian family.
E, eps = sp.symbols("E epsilon", positive=True, real=True)
f = sp.exp(-E**2 / (2 * eps**2)) / (sp.sqrt(2 * sp.pi) * eps)
norm = sp.simplify(4 * sp.pi * sp.integrate(E * f**2, (E, 0, sp.oo)))
assert norm == 1
f_at_zero = sp.simplify(f.subs(E, 0))
assert f_at_zero == 1 / (sp.sqrt(2 * sp.pi) * eps)

# Direct one-spin-flip matrices on finite periodic chains.
J = 1.7
chain_checks = []
for N in (3, 4, 7, 12):
    H1 = np.eye(N) * J
    for n0 in range(N):
        H1[n0, (n0 + 1) % N] -= J / 2
        H1[n0, (n0 - 1) % N] -= J / 2
    got = np.linalg.eigvalsh(H1)
    expected = np.array([J * (1 - np.cos(2 * np.pi * m / N)) for m in range(N)])
    assert np.max(np.abs(got - np.sort(expected))) < 2e-12
    x = np.linspace(-np.pi, np.pi, 2001)
    residual = np.abs(1 - np.cos(x) - x**2 / 2)
    assert np.max(residual - np.abs(x)**4 / 24) < 1e-14
    chain_checks.append({"N": N, "max_eigenvalue_error": float(np.max(np.abs(got - np.sort(expected))))})

# Goldstone's one-real-field double-well fragment: critical points and curvatures.
mu2, g = sp.symbols("mu0_squared g", real=True)
q = sp.symbols("q", real=True)
V1 = mu2 * q**2 / 2 + g * q**4 / 24
assert sp.simplify(sp.diff(V1, q) - q * (mu2 + g * q**2 / 6)) == 0
qstar2 = -6 * mu2 / g
assert sp.simplify(sp.diff(V1, q, 2).subs(q**2, qstar2) + 2 * mu2) == 0

# Explicit O(2)-breaking source: derive the current divergence from both E-L equations.
eps_source, lam2, v2 = sp.symbols("epsilon lambda v", real=True)
phi1, phi2 = sp.symbols("phi1 phi2", real=True)
box1 = -lam2 * (phi1**2 + phi2**2 - v2**2) * phi1 + eps_source
box2 = -lam2 * (phi1**2 + phi2**2 - v2**2) * phi2
breaking_divergence = sp.factor(phi1 * box2 - phi2 * box1)
assert breaking_divergence == -eps_source * phi2

out = {
    "chapter_sha256": hashlib.sha256(chapter.read_bytes()).hexdigest(),
    "checks": {
        "O_n_classical_hessian": "diag(2 lambda v^2, 0, ..., 0)",
        "antisymmetric_generator": "T^T=-T; T eta is the projection of u orthogonal to eta",
        "massless_gaussian_norm": str(norm),
        "massless_gaussian_f0": str(f_at_zero),
        "finite_periodic_one_magnon_spectra": chain_checks,
        "all_real_x_quadratic_dispersion_remainder": "abs(1-cos(x)-x^2/2) <= abs(x)^4/24",
        "one_real_scalar_source_fragment": "critical equation and minimum curvature match",
        "explicit_breaking_current_divergence": str(breaking_divergence),
    },
    "scope": "independent algebraic/numerical spot checks; not a proof of the orbit-disintegration theorem or of the inaccessible 1961 paper",
}
print(json.dumps(out, indent=2))
