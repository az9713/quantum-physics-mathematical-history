"""Author repair checks by finite matrix commutators and symbolic moments.

These supplement the manuscript proofs; finite sampling is not a universal proof
and this script is not an independent review. Units: hbar=a=1 in matrix checks.
"""
from pathlib import Path
import hashlib
import json
import platform
import sympy as s

ROOT = Path(__file__).resolve().parents[1]


def angular(j):
    weights = [j-k for k in range(int(2*j)+1)]
    z = s.diag(*weights)
    up = s.zeros(len(weights))
    for col, m in enumerate(weights):
        if m < j:
            up[col-1, col] = s.sqrt((j-m)*(j+m+1))
    return weights, z, up, up.T


def amplitudes(j, final, q, m):
    if abs(m+q) > final:
        return s.S.Zero
    if final == j-1:
        return {0: s.sqrt(j*j-m*m),
                1: -s.sqrt((j-m)*(j-m-1)/2),
                -1: -s.sqrt((j+m)*(j+m-1)/2)}[q]
    if final == j:
        return {0: m, 1: -s.sqrt((j-m)*(j+m+1)/2),
                -1: s.sqrt((j+m)*(j-m+1)/2)}[q]
    return {0: s.sqrt((j+1)**2-m*m),
            1: s.sqrt((j+m+1)*(j+m+2)/2),
            -1: s.sqrt((j-m+1)*(j-m+2)/2)}[q]


blocks = 0
relations = 0
for twice_j in range(11):
    j = s.Rational(twice_j, 2)
    mi, zi, ui, di = angular(j)
    for final in [j-1, j, j+1]:
        if final < 0 or final == j == 0:
            continue
        mf, zf, uf, df = angular(final)
        components = {}
        for q in [-1, 0, 1]:
            t = s.zeros(len(mf), len(mi))
            for col, m in enumerate(mi):
                if m+q in mf:
                    t[mf.index(m+q), col] = amplitudes(j, final, q, m)
            components[q] = t
        absent = s.zeros(len(mf), len(mi))
        for q, t in components.items():
            residuals = [zf*t-t*zi-q*t,
                         uf*t-t*ui-s.sqrt((1-q)*(2+q))*components.get(q+1, absent),
                         df*t-t*di-s.sqrt((1+q)*(2-q))*components.get(q-1, absent)]
            assert all(all(s.simplify(x) == 0 for x in r) for r in residuals)
            relations += len(residuals)
        blocks += 1

n, z, b = s.symbols('n z b', positive=True)
moment_records = []
for ell, order in [(0, 3), (1, 2), (2, 1)]:
    p, beta = n-ell-1, 2*ell+1
    q = p+beta+1
    h = q/z-p/(z-b)
    derivatives = [s.S.One]
    for k in range(order):
        derivatives.append(s.factor(h*derivatives[-1]-s.diff(derivatives[-1], z)))
    chosen = (2*derivatives[1]-derivatives[2] if ell == 1
              else derivatives[order])
    value = s.factor(chosen.subs({b: 2/n, z: (n+2)/(2*n)}))
    expected = {0: 64*n**4/(n*n-4)**2,
                1: 16*n*n/(n*n-4), 2: 4*n*n/(n*n-4)}[ell]
    assert s.simplify(value-expected) == 0
    moment_records.append({'ell': ell, 'moment_factor': str(value),
                           'symbolic_residual': '0', 'domain': 'n>2'})
h_lyman = ((n+2)/z-(n-2)/(z-b)).subs({b: 2/n, z: (n+1)/n})
assert s.simplify(h_lyman-2*n*n/(n*n-1)) == 0

source = (ROOT/'chapters/ch15.html').read_bytes()
report = {'author_only': True, 'independent_acceptance': 'Not claimed',
          'python': platform.python_version(), 'sympy': s.__version__,
          'manuscript_sha256': hashlib.sha256(source).hexdigest(),
          'vector_blocks_j_zero_through_five_in_half_steps': blocks,
          'exact_commutator_relations': relations,
          'moments': moment_records, 'lyman_moment_residual': '0'}
(ROOT/'research/ch15-repair-checks.json').write_text(
    json.dumps(report, indent=2), encoding='utf-8')
print(json.dumps(report, indent=2))
