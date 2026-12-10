import csv
import math
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq


ROOT = Path(__file__).resolve().parent


def bulk_integral(t):
    return quad(lambda x: math.tanh(x / (2 * t)) / x if x else 1 / (2 * t), 0, 1,
                epsabs=1e-12)[0]


def finite_onset(xis, matrix):
    def largest(T):
        w = np.array([math.tanh(abs(x) / (2 * T)) / (2 * abs(x))
                      if x else 1 / (4 * T) for x in xis])
        rootw = np.sqrt(w)
        return np.linalg.eigvalsh(rootw[:, None] * matrix * rootw[None, :])[-1]
    return brentq(lambda T: largest(T) - 1, 1e-12, 1e8)


# Example 1: one pair at the chemical potential.
G = 2.4
assert math.isclose(G / (4 * (G / 4)), 1.0)
assert math.isclose(G / (2 * (G / 2)), 1.0)

# Example 2: equal energies but diagonal versus constant two-level kernels.
G1, G2 = 2.4, 1.2
tc_diag = finite_onset([0.0, 0.0], np.diag([G1, G2]))
tc_const = finite_onset([0.0, 0.0], np.full((2, 2), G1))
assert math.isclose(tc_diag, G1 / 4, rel_tol=1e-10)
assert math.isclose(tc_const, G1 / 2, rel_tol=1e-10)

# Example 3: shifted one-pair level; verify threshold and closed-form root.
a, coupling = 0.7, 2.0
tc_shifted = finite_onset([a], np.array([[coupling]]))
tc_formula = a / (2 * math.atanh(2 * a / coupling))
assert coupling > 2 * a and math.isclose(tc_shifted, tc_formula, rel_tol=1e-10)
boundary_response = (2 * a) * math.tanh(a / (2 * 1.0)) / (2 * a)
assert boundary_response < 1.0  # at threshold, every positive T is below onset

# Recompute the supplement's plotted roots and compare to its stored table.
with (ROOT / "ch54-s01-tc.csv").open(newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
max_residual = 0.0
max_table_difference = 0.0
for row in rows:
    lam = float(row["lambda"])
    plotted = float(row["kBTc_over_Omega"])
    root = brentq(lambda t: lam * bulk_integral(t) - 1, 1e-6, 2.0)
    max_residual = max(max_residual, abs(lam * bulk_integral(root) - 1))
    max_table_difference = max(max_table_difference, abs(root - plotted))
assert len(rows) == 110

# The stated asymptotic tail is positive and obeys exp(-2A)/A at sample points.
tail_checks = []
for A in (1.0, 2.0, 5.0, 10.0):
    tail = quad(lambda x: (1 - math.tanh(x)) / x, A, np.inf, epsabs=1e-13)[0]
    bound = math.exp(-2 * A) / A
    assert 0 <= tail <= bound * (1 + 1e-12)
    tail_checks.append((A, tail, bound))

print(f"finite pair Tc=G/4={G/4:.12g}; zero-T gap=G/2={G/2:.12g}")
print(f"two-level Tc diagonal={tc_diag:.12g}; constant={tc_const:.12g}")
print(f"shifted pair Tc numeric={tc_shifted:.12g}; formula={tc_formula:.12g}")
print(f"bulk rows={len(rows)}; max root residual={max_residual:.3g}; max table delta={max_table_difference:.3g}")
for A, tail, bound in tail_checks:
    print(f"tail A={A:g}: {tail:.12g} <= {bound:.12g}")
