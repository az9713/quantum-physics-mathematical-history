"""Exact hydrogen/Stark author checks. Dimensionless a=energy unit=hbar=mu=1."""
from pathlib import Path
from collections import defaultdict
from functools import lru_cache
from math import gcd, lcm
import json
import platform
import sympy as s

ROOT = Path(__file__).resolve().parents[1]
t = s.symbols('t', positive=True)


def states(n):
    return [(n, i, n - abs(m) - 1 - i, m)
            for m in range(-n + 1, n)
            for i in range(n - abs(m))]


def norm2(v):
    n, i, j, m = v
    z = abs(m)
    return s.factorial(i) * s.factorial(j) / (
        s.pi * n**4 * s.factorial(i + z) * s.factorial(j + z))


@lru_cache(None)
def integral(n, i, z, nn, ii, zz, power):
    poly = s.Poly(s.assoc_laguerre(i, z, t / n)
                  * s.assoc_laguerre(ii, zz, t / nn), t)
    rate = s.Rational(1, 2 * n) + s.Rational(1, 2 * nn)
    return s.factor(sum(c * s.factorial(k[0] + power)
                        / rate**(k[0] + power + 1)
                        for k, c in poly.terms()))


def dipole2(v, w, q):
    n, i, j, m = v
    nn, ii, jj, mm = w
    z, zz = abs(m), abs(mm)
    if mm != m + q:
        return s.S.Zero
    coeff = norm2(v) * norm2(w) / (n**(2 * z) * nn**(2 * zz))
    if q == 0:
        a = integral(n, i, z, nn, ii, zz, z + 2)
        b = integral(n, j, z, nn, jj, zz, z)
        c = integral(n, i, z, nn, ii, zz, z)
        d = integral(n, j, z, nn, jj, zz, z + 2)
        return s.factor(coeff * (s.pi * (a * b - c * d) / 4)**2)
    power = (z + zz + 1) // 2
    a = integral(n, i, z, nn, ii, zz, power + 1)
    b = integral(n, j, z, nn, jj, zz, power)
    c = integral(n, i, z, nn, ii, zz, power)
    d = integral(n, j, z, nn, jj, zz, power + 1)
    return s.factor(coeff * s.pi**2 * (a * b + c * d)**2 / 8)


def integer_ratios(vals):
    denom = lcm(*(int(v.q) for v in vals))
    nums = [int(v * denom) for v in vals]
    common = gcd(*nums)
    return [v // common for v in nums]


result = {'model': 'a=hbar=mu=1; E_n=-1/(2n^2)',
          'environment': {'python': platform.python_version(),
                          'sympy': s.__version__}, 'balmer': {}}
for n in range(3, 7):
    groups = defaultdict(lambda: s.S.Zero)
    rows = []
    for v in states(n):
        for w in states(2):
            for q in [-1, 0, 1]:
                strength = dipole2(v, w, q)
                if strength == 0:
                    continue
                shift = n * (v[1] - v[2]) - 2 * (w[1] - w[2])
                pol = 'pi' if q == 0 else 'sigma'
                groups[(pol, abs(shift))] += strength
                rows.append({'upper': v, 'lower': w, 'q': q,
                             'shift': shift, 'strength': str(strength)})
    keys = sorted(groups)
    ratios = integer_ratios([groups[k] for k in keys])
    result['balmer'][str(n)] = {
        'grouped': [{'polarization': k[0], 'absolute_shift': k[1],
                     'summed_strength': str(groups[k]), 'ratio': r}
                    for k, r in zip(keys, ratios)], 'resolved': rows}
    pi = sum(v for (p, k), v in groups.items() if p == 'pi')
    sigma = sum(v for (p, k), v in groups.items() if p == 'sigma')
    assert s.simplify(sigma - 2 * pi) == 0
    result['balmer'][str(n)]['sigma_over_pi_all_polarizations'] = '2'

rho = s.symbols('rho', positive=True)
radial = []
for n in range(1, 6):
    for ell in range(n):
        p, beta = n - ell - 1, 2 * ell + 1
        lag = s.assoc_laguerre(p, beta, rho)
        residual = s.expand(rho * s.diff(lag, rho, 2)
                            + (beta + 1 - rho) * s.diff(lag, rho)
                            + p * lag)
        assert residual == 0
        value = s.integrate(s.exp(-rho) * rho**(beta + 1) * lag**2,
                            (rho, 0, s.oo))
        expected = 2 * n * s.factorial(n + ell) / s.factorial(p)
        assert value == expected
        radial.append({'n': n, 'ell': ell, 'normalization_integral': str(value)})
result['radial'] = radial
radius = s.symbols('radius', positive=True)
r10 = 2 * s.exp(-radius)
r20 = (2 - radius) * s.exp(-radius / 2) / (2 * s.sqrt(2))
r21 = radius * s.exp(-radius / 2) / (2 * s.sqrt(6))
z2 = s.integrate(radius**3 * r20 * r21, (radius, 0, s.oo)) / s.sqrt(3)
lyman = s.integrate(radius**3 * r10 * r21, (radius, 0, s.oo))**2 / 3
assert z2 == -3 and lyman == s.Rational(32768, 59049)
result['n2_z_matrix_2s_2p0'] = str(z2)
result['lyman_2p0_1s_dipole_squared'] = str(lyman)

# Literal theoretical rows, original German Part III pp. 468-469.
# A triple is (i,j,abs(m)+1); a dash in the original is not a state.
source_rows = {
    3: [('pi', '111', '011', 729), ('pi', '102', '002', 2304),
        ('pi', '201', '101', 1681), ('pi', '201', '011', 1),
        ('sigma', '003', '002', 4608), ('sigma', '111', '002', 882),
        ('sigma', '102', '101', 1936), ('sigma', '102', '011', 16),
        ('sigma', '201', '002', 18)],
    4: [('pi', '112', '002', 0), ('pi', '211', '101', 9),
        ('pi', '211', '011', 81), ('pi', '202', '002', 384),
        ('pi', '301', '101', 361), ('pi', '301', '011', 1),
        ('sigma', '112', '011', 72), ('sigma', '103', '002', 384),
        ('sigma', '211', '002', 72), ('sigma', '202', '101', 294),
        ('sigma', '202', '011', 6), ('sigma', '301', '002', 8)],
    5: [('pi', '221', '011', 15625), ('pi', '212', '002', 19200),
        ('pi', '311', '101', 1521), ('pi', '311', '011', 16641),
        ('pi', '302', '002', 115200), ('pi', '401', '101', 131769),
        ('pi', '401', '011', 729), ('sigma', '113', '002', 115200),
        ('sigma', '221', '002', 26450), ('sigma', '212', '101', 46128),
        ('sigma', '212', '011', 5808), ('sigma', '203', '002', 76800),
        ('sigma', '311', '002', 11250), ('sigma', '302', '101', 88232),
        ('sigma', '302', '011', 2592), ('sigma', '401', '002', 4050)],
    6: [('pi', '222', '002', 0), ('pi', '321', '101', 8),
        ('pi', '321', '011', 32), ('pi', '312', '002', 72),
        ('pi', '411', '101', 18), ('pi', '411', '011', 18),
        ('pi', '402', '002', 180), ('pi', '501', '101', 242),
        ('pi', '501', '011', 2), ('sigma', '222', '011', 36),
        ('sigma', '213', '002', 162), ('sigma', '321', '002', 36),
        ('sigma', '312', '101', 98), ('sigma', '312', '011', 2),
        ('sigma', '303', '002', 90), ('sigma', '411', '002', 9),
        ('sigma', '402', '101', 125), ('sigma', '402', '011', 5),
        ('sigma', '501', '002', 9)]}


def decode(n, text):
    i, j, old_m = map(int, text)
    return n, i, j, old_m - 1


source_verified = []
for n, rows in source_rows.items():
    ratios = []
    amplitudes = []
    for pol, upper, lower, expected in rows:
        v, w = decode(n, upper), decode(2, lower)
        degeneracy = 2 if pol == 'pi' and v[3] != 0 else 1
        amplitudes.append(degeneracy * dipole2(v, w, w[3] - v[3]))
    scale = next(a / row[3] for a, row in zip(amplitudes, rows) if row[3])
    for a, row in zip(amplitudes, rows):
        computed = s.simplify(a / scale)
        if computed != row[3]:
            assert (n, row[1], row[2], row[3], computed) == (
                5, '302', '101', 88232, 83232), (n, row, computed)
        pol, upper, lower, expected = row
        v, w = decode(n, upper), decode(2, lower)
        shift = abs(n * (v[1] - v[2]) - 2 * (w[1] - w[2]))
        ratios.append({'polarization': pol, 'upper_original': upper,
                       'lower_original': lower, 'absolute_shift': shift,
                       'original_theory': expected, 'recomputed': str(a / scale)})
    source_verified.extend(ratios)
    result['balmer'][str(n)]['original_rows'] = ratios
    total = sum(s.sympify(r['summed_strength'])
                for r in result['balmer'][str(n)]['grouped'])
    frequency = s.Rational(1, 8) - s.Rational(1, 2 * n**2)
    pauli_j = (64 * s.Rational(n - 2)**(2 * n - 3) * (3 * n**2 - 4)
               * (5 * n**2 - 4) / (n * s.Rational(n + 2)**(2 * n + 3)))
    assert s.simplify(8 * total * frequency**4 - pauli_j) == 0
    result['balmer'][str(n)]['pauli_total_J'] = str(pauli_j)
    result['balmer'][str(n)]['source_p476_normalization_J_over_3'] = str(pauli_j / 3)
print('Original theoretical rows recomputed:', len(source_verified),
      '; 55 literal matches and one documented source discrepancy')
(ROOT / 'research/ch15-computation-results.json').write_text(
    json.dumps(result, indent=2), encoding='utf-8')
for n, data in result['balmer'].items():
    print('n =', n, [(r['polarization'], r['absolute_shift'], r['ratio'])
                      for r in data['grouped']])
print('Radial polynomial residuals and exact norms:', len(radial), 'passed')
print('Isotropic sigma/pi sums: all four Balmer lines passed')
