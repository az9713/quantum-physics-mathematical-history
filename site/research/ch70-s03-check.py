"""Numerical/exact arithmetic cross-checks for the displayed C70-S03 proof."""
from __future__ import annotations

import json
from pathlib import Path
import mpmath as mp

mp.mp.dps = 60
OUT = Path(__file__).with_name("ch70-s03-check.json")
N = 90

def th3(t):
    return mp.fsum(mp.e**(mp.pi*1j*t*n*n) for n in range(-N, N+1))

def th4(t):
    return mp.fsum((-1)**n * mp.e**(mp.pi*1j*t*n*n) for n in range(-N, N+1))

def th2(t):
    return mp.fsum(mp.e**(mp.pi*1j*t*(n+mp.mpf("0.5"))**2) for n in range(-N, N+1))

def eta(t):
    q = mp.e**(2*mp.pi*1j*t)
    # Write q^(1/24) on the defining analytic branch exp(pi*i*tau/12).
    return mp.e**(mp.pi*1j*t/12) * mp.nprod(lambda k: 1-q**k, [1, mp.inf])

def close(a, b, tol=mp.mpf("1e-42")):
    return abs(a-b) <= tol * max(1, abs(a), abs(b))

samples = [mp.mpc("0.31", "0.83"), mp.mpc("-0.27", "1.17"), mp.mpc("0.11", "1.6")]
checks = []
for t in samples:
    a, b, c = th3(t), th4(t), th2(t)
    jacobi = close(a**4-b**4, c**4)
    # Poisson S transformations; principal square-root branch is analytic in H.
    root = mp.sqrt(-1j*t)
    s_checks = [
        close(th3(-1/t), root*a),
        close(th2(-1/t), root*b),
        close(th4(-1/t), root*c),
        close(eta(-1/t), root*eta(t)),
    ]
    # Direct T transformations.
    t_checks = [
        close(th3(t+1), th4(t)),
        close(th4(t+1), th3(t)),
        close(th2(t+1), mp.e**(mp.pi*1j/4)*th2(t)),
        close(eta(t+1), mp.e**(mp.pi*1j/12)*eta(t)),
    ]
    checks.append({"tau": [str(mp.re(t)), str(mp.im(t))], "jacobi": jacobi,
                   "S_theta_eta": s_checks, "T_theta_eta": t_checks})
    assert jacobi and all(s_checks) and all(t_checks), checks[-1]

# Character phase and modular-invariant factor arithmetic, exact rational exponents.
assert close(mp.e**(-4*mp.pi*1j/3) * mp.e**(-2*mp.pi*1j/3), 1)

# Massless level equation: N_L + p^2/2 = 1; p^2/2 is a nonnegative integer.
massless_cases = [(0, 1), (1, 0)]  # (p^2/2, N_L)
assert all(p2half + nl == 1 for p2half, nl in massless_cases)
assert 16 + 480 == 496
assert 35 + 28 + 1 == 64
assert 64 + 496*8 == 4032
assert 56 + 8 + 496*8 == 4032

result = {
    "purpose": "Numerical checks supplement the analytic derivations in ch70-s03.html and proof-notes.md.",
    "precision_decimal_digits": mp.mp.dps,
    "theta_sum_cutoff": N,
    "samples": checks,
    "exact_count_checks": {
        "massless_pairs_p2half_NL": massless_cases,
        "internal_currents": 16+480,
        "gravity_sector": 35+28+1,
        "boson_polarizations": 64+496*8,
        "fermion_polarizations": 56+8+496*8,
    },
    "caveat": "Finite numerical theta sums and integer counts are checks, not proofs of modular identities or the lattice theorem."
}
OUT.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
print(json.dumps(result, indent=2))
