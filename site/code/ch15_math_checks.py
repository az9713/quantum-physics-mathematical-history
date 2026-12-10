"""Independent author checks: direct radial integrals and differential jets.

These finite checks supplement the analytic proofs; they are not formal proofs
and are not the required different-model independent review.
"""
from pathlib import Path
import json
import platform
import sympy as s

ROOT = Path(__file__).resolve().parents[1]
r = s.symbols('r', positive=True)


def radial(n, ell):
    rho = 2 * r / n
    return ((s.Rational(2, n))**s.Rational(3, 2)
            * s.sqrt(s.factorial(n - ell - 1)
                     / (2 * n * s.factorial(n + ell)))
            * s.exp(-r / n) * rho**ell
            * s.assoc_laguerre(n - ell - 1, 2 * ell + 1, rho))


checks = []
for n in range(3, 9):
    u = s.Rational(n - 2)**(2 * n - 7) / s.Rational(n + 2)**(2 * n + 7)
    expected = [s.Rational(2**15, 3) * n**9 * (n*n - 4) * u,
                2**17 * n**7 * (n*n - 1) * (n*n - 4) * u,
                s.Rational(2**19, 3) * n**9 * (n*n - 1) * u]
    for (ell, low_ell), target in zip([(0, 1), (1, 0), (2, 1)], expected):
        actual = s.integrate(r**3 * radial(n, ell) * radial(2, low_ell),
                             (r, 0, s.oo))**2
        assert s.simplify(actual - target) == 0
        checks.append({'n': n, 'ell': ell, 'low_ell': low_ell,
                       'direct_integral_squared': str(s.factor(actual))})
for n in range(2, 9):
    actual = s.integrate(r**3 * radial(n, 1) * radial(1, 0),
                         (r, 0, s.oo))**2
    expected = (256 * n**7 * s.Rational(n - 1)**(2*n - 5)
                / s.Rational(n + 1)**(2*n + 5))
    assert s.simplify(actual - expected) == 0

x, y, z = xyz = s.symbols('x y z', real=True)
rr = s.sqrt(x*x + y*y + z*z)
test = x*x*y**3*z + x*z*z + 2*y + 1


def lap(f):
    return sum(s.diff(f, xx, 2) for xx in xyz)


def b(i, f):
    return -(xyz[i] * lap(f)
             - sum(xyz[k] * s.diff(f, xyz[k], xyz[i]) for k in range(3))
             - s.diff(f, xyz[i]))


def a(i, f):
    return b(i, f) - xyz[i] * f / rr


def h(f):
    return -lap(f) / 2 - f / rr


def angular(i, f):
    j, k = (i + 1) % 3, (i + 2) % 3
    return -s.I * (xyz[j] * s.diff(f, xyz[k])
                   - xyz[k] * s.diff(f, xyz[j]))


points = [{x: 3, y: 4, z: 12}, {x: 2, y: 3, z: 6}]
expressions = {
    'H_Ax': h(a(0, test)) - a(0, h(test)),
    'Ax_Ay': a(0, a(1, test)) - a(1, a(0, test))
             + 2 * s.I * h(angular(2, test)),
    'A_square': sum(a(i, a(i, test)) for i in range(3)) - test
                - 2 * h(sum(angular(i, angular(i, test))
                            for i in range(3)) + test),
    'L_dot_A': sum(angular(i, a(i, test)) for i in range(3))}
jets = []
for name, expression in expressions.items():
    residuals = [s.simplify(expression.subs(point)) for point in points]
    assert residuals == [0, 0], (name, residuals)
    jets.append({'identity': name, 'exact_residuals': [str(v) for v in residuals]})

output = {'python': platform.python_version(), 'sympy': s.__version__,
          'units': 'hbar=mu=kappa=a=1',
          'radial_closed_form_checks': checks,
          'lyman_norm_checks': list(range(2, 9)),
          'differential_test_function': str(test),
          'points': [[3, 4, 12], [2, 3, 6]],
          'differential_jets': jets,
          'status': 'Author calculation only; analytic proof and independent review separate'}
(ROOT / 'research/ch15-math-checks.json').write_text(
    json.dumps(output, indent=2), encoding='utf-8')
print('Direct radial closed-form integrals:', len(checks), 'passed')
print('Lyman radial sums: n=2 through 8 passed')
print('Ordered differential identities at exact off-origin jets:', jets)
