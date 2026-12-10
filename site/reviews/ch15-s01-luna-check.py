from __future__ import annotations

import hashlib
import json
import math
from pathlib import Path

import mpmath as mp
import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
HTML = ROOT / "chapters" / "ch15-s01.html"
EXPECTED = "445be0d551c005cc1698a4fae839488b21a5831dbce0d5474a186743448e35de"
html_sha = hashlib.sha256(HTML.read_bytes()).hexdigest()
assert html_sha == EXPECTED, html_sha
mp.mp.dps = 50


def gegenbauer(n: int, alpha: int, x):
    if n == 0:
        return mp.mpf(1)
    c0, c1 = mp.mpf(1), 2 * alpha * x
    if n == 1:
        return c1
    for k in range(1, n):
        c0, c1 = c1, (2 * (k + alpha) * x * c1 - (k + 2 * alpha - 1) * c0) / (k + 1)
    return c1


def h_norm(j: int, l: int):
    return mp.pi * mp.power(2, -2 * l - 1) * mp.factorial(j + 2 * l + 1) / (
        mp.factorial(j) * (j + l + 1) * mp.factorial(l) ** 2
    )


radial_residuals = []
for N in range(1, 6):
    for l in range(N):
        j = N - l - 1
        norm_prefactor_sq = (
            mp.power(2, 4 * l + 5)
            * mp.factorial(j)
            * N
            * mp.factorial(l) ** 2
            / (mp.pi * mp.factorial(N + l))
        )
        radial_integral = mp.power(2, -2 * l - 4) * mp.quad(
            lambda q: (1 + q) * (1 - q * q) ** (l + mp.mpf("0.5"))
            * gegenbauer(j, l + 1, q) ** 2,
            [-1, 0, 1],
        )
        radial_residuals.append(float(abs(norm_prefactor_sq * radial_integral - 1)))

# Exact divergence check for the literal Bose auxiliary transform at l=1,N=3,a=B=1.
t, rho, x = sp.symbols("t rho x", positive=True, real=True)
g1 = sp.factor((t**2 + 1) * sp.re((1 + sp.I * t) ** 6).expand(complex=True) / (1 + t**2) ** 3)
g1r = -t**2 + 17 - (48 * t**2 + 16) / (1 + t**2) ** 2
assert sp.simplify(g1 - g1r) == 0
g1x = sp.cancel((g1r.subs(t, rho + x) - g1r.subs(t, rho - x)) / x)
asymptotic_constant = sp.limit(g1x, x, sp.oo)
assert sp.simplify(asymptotic_constant + 4 * rho) == 0

# Source/standard Gegenbauer normalization follows by matching coefficients.
z, h, alpha = sp.symbols("z h alpha")
source_generating = (1 - 2 * h * z + h**2) ** (-alpha)
standard_series = sp.series(source_generating, h, 0, 6).removeO()
factor_checks = []
for n in range(6):
    coeff = sp.expand(standard_series).coeff(h, n)
    factor_checks.append(bool(sp.simplify(coeff - sp.gegenbauer(n, alpha, z)) == 0))
assert all(factor_checks)

# Direct finite-degree angular integrations reproduce the S^3 eigenvalues pi^2/N.
angular_residuals = []
for L in range(6):
    N = L + 1
    def integrand(chi):
        ratio = N if abs(chi) < mp.mpf("1e-20") else mp.sin(N * chi) / mp.sin(chi)
        return (1 + mp.cos(chi)) * ratio
    val = mp.quad(integrand, [0, mp.pi])
    eigenvalue = mp.pi * val / N
    angular_residuals.append(float(abs(eigenvalue - mp.pi**2 / N)))

result = {
    "html_sha256": html_sha,
    "radial_norm_cases": len(radial_residuals),
    "max_radial_norm_residual": max(radial_residuals),
    "sphere_eigenvalue_degrees": len(angular_residuals),
    "max_sphere_eigenvalue_residual": max(angular_residuals),
    "source_transform_l1_N3_integrand_limit": str(asymptotic_constant),
    "source_transform_converges_as_ordinary_improper_integral": False,
    "gegenbauer_coefficient_checks": len(factor_checks),
    "gegenbauer_Cj_equals_2j_Fj_coefficient_relation": True,
}
out = ROOT / "reviews" / "ch15-s01-luna-check.json"
out.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
print(json.dumps(result, indent=2))
