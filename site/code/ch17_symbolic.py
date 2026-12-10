"""Author algebra checks on arbitrary symbolic test waves, not proof review."""
from pathlib import Path
import json
import sympy as s

x, hbar, ell = s.symbols("x hbar ell", real=True, nonzero=True)
f = s.Function("f")(x)


def momentum(g, n=1):
    return (-s.I*hbar)**n * s.diff(g, x, n)


def cubic_a(g):
    return x*x*momentum(g) - s.I*hbar*x*g


def cubic_b(g):
    return x*momentum(g, 2) - s.I*hbar*momentum(g)


normal = x*x*momentum(f, 2) - 2*s.I*hbar*x*momentum(f)
first = (x**3*momentum(f, 3) - momentum(x**3*f, 3))/(9*s.I*hbar)
second = (cubic_a(cubic_b(f)) - cubic_b(cubic_a(f)))/(3*s.I*hbar)
checks = {
    "first_quartic_residual": s.simplify(first-normal+2*hbar*hbar*f/3),
    "second_quartic_residual": s.simplify(second-normal+hbar*hbar*f/3),
    "difference_residual": s.simplify(first-second+hbar*hbar*f/3),
}
scale = s.cosh(x/ell)
coordinate = ell*s.sinh(x/ell)


def new_momentum(g):
    return -s.I*hbar*(s.diff(g, x)/scale
                       - s.diff(scale, x)*g/(2*scale**2))


checks["nonlinear_canonical_residual"] = s.simplify(
    coordinate*new_momentum(f)-new_momentum(coordinate*f)-s.I*hbar*f)
epsilon = -s.I*hbar
source_vprime = -epsilon*s.diff(scale, x)/(2*scale)
source_inverse = momentum(f/scale)-source_vprime*f/scale
source_printed_plus = momentum(f/scale)+source_vprime*f/scale
checks["jordan_source_inverse_residual"] = s.simplify(
    source_inverse-new_momentum(f))
checks["jordan_starting_equation_residual"] = s.simplify(
    new_momentum(scale*f)+source_vprime*f-momentum(f))
checks["jordan_printed_plus_discrepancy_check"] = s.simplify(
    source_printed_plus-new_momentum(f)+epsilon*s.diff(scale, x)*f/scale**2)
y = s.symbols("y", real=True)
a = s.Function("a")(y)
u = s.Function("u")(y)


def kinetic_first_order(g):
    return a*s.diff(g, y)+s.diff(a, y)*g/2


expanded_square = (a*a*s.diff(u, y, 2)
                   + 2*a*s.diff(a, y)*s.diff(u, y)
                   + (a*s.diff(a, y, 2)/2+s.diff(a, y)**2/4)*u)
checks["general_kinetic_square_residual"] = s.simplify(
    kinetic_first_order(kinetic_first_order(u))-expanded_square)
sinh_a = s.sqrt(1+y*y/ell**2)
checks["sinh_kinetic_scalar_residual"] = s.simplify(
    sinh_a*s.diff(sinh_a, y, 2)/2+s.diff(sinh_a, y)**2/4
    -(2*ell**2+y*y)/(4*ell**2*(ell**2+y*y)))
assert all(value == 0 for value in checks.values())
result = {"sympy": s.__version__,
          "status": "Supplementary symbolic algebra; analytic proofs in chapter",
          "checks": {key: str(value) for key, value in checks.items()}}
out = Path(__file__).resolve().parents[1]/"code"/"ch17-symbolic-results.json"
out.write_text(json.dumps(result, indent=2), encoding="utf-8")
print(json.dumps(result, indent=2))
