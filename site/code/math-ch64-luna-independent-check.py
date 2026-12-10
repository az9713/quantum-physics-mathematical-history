"""Independent numerical/algebraic checks for C64's bounded model formulas."""
import json
import mpmath as mp
import sympy as sp

mp.mp.dps = 60
betas = [mp.mpf("0.1"), mp.mpf("1"), mp.mpf("10"), mp.mpf("100")]
rows = []
for beta in betas:
    I0 = mp.quad(lambda th: mp.e ** (beta * mp.cos(th)), [-mp.pi, 0, mp.pi]) / (2 * mp.pi)
    I1 = mp.quad(lambda th: mp.e ** (beta * mp.cos(th)) * mp.cos(th), [-mp.pi, 0, mp.pi]) / (2 * mp.pi)
    # Imaginary part of the defining Fourier integral is odd and integrates to zero.
    ratio = I1 / I0
    scaled = beta * (1 - ratio)
    rows.append({"beta": str(beta), "I1_over_I0": mp.nstr(ratio, 18),
                 "beta_times_one_minus_ratio": mp.nstr(scaled, 18)})

# Generic SU(N) disk coefficient from beta/(2N) per face and N^{-A}
# color contractions; evaluate the chapter's N=3 specialization.
N, A, beta_sym = sp.symbols("N A beta", positive=True, integer=True)
coefficient = sp.simplify((beta_sym / (2 * N))**A * N**(-A))
assert sp.simplify(coefficient.subs(N, 3) - (beta_sym / 18)**A) == 0

# Two-state avoided crossing: eigenvalue gap at Es=Em is 2|v|.
Es, Em, v = sp.symbols("Es Em v", real=True)
H = sp.Matrix([[Es, v], [v, Em]])
disc = sp.factor((sp.trace(H))**2 - 4 * H.det())
assert sp.simplify(disc - ((Es - Em)**2 + 4 * v**2)) == 0
assert sp.simplify((sp.sqrt(disc)).subs(Es, Em) - 2 * sp.Abs(v)) == 0

out = {
    "independent_checks": [
        "Bessel coefficient ratios integrated directly from the defining angular integral",
        "beta*(1-I1/I0) approaches 1/2 in the weak-spacing continuum scaling",
        "SU(3) disk color/action coefficient reduces to (beta/18)^A",
        "two-state crossing gap is 2|v|"
    ],
    "bessel_quadrature": rows,
    "scope": "numerical/algebraic checks only; not a 4D uniform area law or continuum Yang-Mills construction"
}
print(json.dumps(out, indent=2))
