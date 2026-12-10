"""Reproduce C37's exact algebra, Euler-top data, and two SVG figures.

Run from repository root: python book/code/ch37_checks.py
All mechanical quantities in the numerical example are nondimensional.
Analytic proofs in the chapter do not depend on these finite tests.
"""
import json
import itertools
import platform
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import scipy
from scipy.integrate import solve_ivp
from scipy.special import ellipj, ellipk
import sympy as s

ROOT = Path(__file__).resolve().parents[1]
x, y, z = s.symbols("x y z")
coords = (x, y, z)


def nb(f, g, h):
    return s.det(s.Matrix([[s.diff(v, q) for q in coords]
                          for v in (f, g, h)]))


def triple(a, b, c):
    return a*b*c+b*c*a+c*a*b-b*a*c-a*c*b-c*b*a


f, g, h = x*x*y+z, y*y*z+x, z*z*x+y
a, b = x*y+z*z, x*z+y*y
fi = s.expand(nb(a, b, nb(f, g, h))
              -nb(nb(a, b, f), g, h)
              -nb(f, nb(a, b, g), h)
              -nb(f, g, nb(a, b, h)))
assert fi == 0
E = {}
for i in range(3):
    for j in range(3):
        q = s.zeros(3)
        q[i, j] = 1
        E[i+1, j+1] = q
p1, p2 = E[1, 1], E[2, 2]
s12, s13, s23 = (E[1, 2]+E[2, 1], E[1, 3]+E[3, 1],
                 E[2, 3]+E[3, 2])
residual = (triple(p1, p2, triple(p1, s12, s13))
            -triple(triple(p1, p2, p1), s12, s13)
            -triple(p1, triple(p1, p2, s12), s13)
            -triple(p1, s12, triple(p1, p2, s13)))
assert residual == s23
assert triple(p1, s12, s13) == -E[2, 3]+E[3, 2]
assert triple(p1, p2, s12) == -E[1, 2]+E[2, 1]
assert triple(p1, triple(p1, p2, s12), s13) == -s23

unit_defect = triple(s.eye(3), p1, s12)
assert unit_defect == E[1, 2]-E[2, 1]
leibniz_defect = (triple(E[1, 2]*E[2, 3], p1, p2)
                  -triple(E[1, 2], p1, p2)*E[2, 3]
                  -E[1, 2]*triple(E[2, 3], p1, p2))
assert leibniz_defect == E[1, 3]
six = s.symbols("x1:7")


def nb6(f, g, h):
    return sum(s.det(s.Matrix([[s.diff(v, q) for q in block]
                              for v in (f, g, h)]))
               for block in (six[:3], six[3:]))


a6, b6 = six[0]*six[3], six[1]
f6, g6, h6 = six[2], six[4], six[5]
fi6 = (nb6(a6, b6, nb6(f6, g6, h6))
       -nb6(nb6(a6, b6, f6), g6, h6)
       -nb6(f6, nb6(a6, b6, g6), h6)
       -nb6(f6, g6, nb6(a6, b6, h6)))
assert fi6 == -1

# Noncommuting generic entries test the normalized Jordan associator.
ma = s.Matrix(3, 3, s.symbols("a0:9"))
mb = s.Matrix(3, 3, s.symbols("b0:9"))
mc = s.Matrix(3, 3, s.symbols("c0:9"))


def jordan(a, b):
    return (a*b+b*a)/2


def jassoc(a, b, c):
    return jordan(jordan(a, b), c)-jordan(a, jordan(b, c))


jder = jassoc(mb, mc, ma)-jassoc(mc, mb, ma)
jexpected = (ma*(mb*mc-mc*mb)-(mb*mc-mc*mb)*ma)/4
assert all(s.expand(v) == 0 for v in jder-jexpected)

# All six ordered products in Takhtajan's weighted-shift representation.
w, rho = s.symbols("w rho")
shift = (1, rho, rho*rho)
weight = (w+1+rho, w+rho, w)
six_products = []
shift_sum = 0
for perm in itertools.permutations(range(3)):
    inversions = sum(perm[i] > perm[j]
                     for i in range(3) for j in range(i+1, 3))
    coeff, displacement = 1, 0
    for i in reversed(perm):
        coeff *= weight[i].subs(w, w+displacement)
        displacement += shift[i]
    coeff = s.rem(s.expand(coeff), rho*rho+rho+1, rho)
    six_products.append({"order": "".join(str(i+1) for i in perm),
                         "sign": (-1)**inversions,
                         "coefficient": str(coeff)})
    shift_sum += (-1)**inversions*coeff
shift_sum = s.rem(s.expand(shift_sum), rho*rho+rho+1, rho)
assert shift_sum == -2*rho-1


def qm(a, b):
    a0, a1, a2, a3 = a
    b0, b1, b2, b3 = b
    return s.Matrix([a0*b0-a1*b1-a2*b2-a3*b3,
                     a0*b1+a1*b0+a2*b3-a3*b2,
                     a0*b2-a1*b3+a2*b0+a3*b1,
                     a0*b3+a1*b2-a2*b1+a3*b0])


def qc(a):
    return s.Matrix([a[0], -a[1], -a[2], -a[3]])


def om(a, b):
    p, q, r, v = a[:4, 0], a[4:, 0], b[:4, 0], b[4:, 0]
    return s.Matrix.vstack(qm(p, r)-qm(qc(v), q),
                           qm(v, p)+qm(q, qc(r)))


def oa(a, b, c):
    return om(om(a, b), c)-om(a, om(b, c))


def od(a, b, c):
    return (om(a, om(b, c))-om(b, om(a, c))
            +om(om(c, b), a)-om(om(c, a), b)
            +om(om(b, c), a)-om(b, om(c, a)))


oe = [s.eye(8)[:, i] for i in range(8)]
assert oa(oe[1], oe[2], oe[4]) == 2*oe[7]
assert oa(oe[1], oe[2], oe[5]) == -2*oe[6]
oct_defect = (oa(oe[1], oe[2], om(oe[4], oe[5]))
              -om(oa(oe[1], oe[2], oe[4]), oe[5])
              -om(oe[4], oa(oe[1], oe[2], oe[5])))
assert oct_defect == 4*oe[2]
assert od(oe[1], oe[2], oe[1]) == 4*oe[2]
assert od(oe[1], oe[2], oe[2]) == -4*oe[1]
for a in oe:
    for b in oe:
        # Exhaustive basis support for the separately proved fixed derivation.
        assert (od(oe[1], oe[2], om(a, b))
                == om(od(oe[1], oe[2], a), b)
                +om(a, od(oe[1], oe[2], b)))

# Independent checks: polynomial determinant vs vector field; an adaptive
# Runge-Kutta solution vs Jacobi elliptic functions and the invariant surfaces.
av = np.array([1., .5, 1./3.])
ell2, eps = 1., .4
A = np.sqrt((eps-av[2]*ell2)/(av[0]-av[2]))
B = np.sqrt((eps-av[2]*ell2)/(av[1]-av[2]))
D = np.sqrt((av[0]*ell2-eps)/(av[0]-av[2]))
m = ((av[0]-av[1])*(eps-av[2]*ell2)
     /((av[1]-av[2])*(av[0]*ell2-eps)))
omega = np.sqrt((av[1]-av[2])*(av[0]*ell2-eps))
period = 4*ellipk(m)/omega
t = np.linspace(0, 2*period, 1601)
sn, cn, dn, _ = ellipj(omega*t, m)
exact = np.array([A*cn, B*sn, D*dn])


def rhs(_, L):
    return np.cross(L, av*L)


sol = solve_ivp(rhs, (0, t[-1]), [A, 0, D], t_eval=t,
                method="DOP853", rtol=2e-12, atol=2e-14)
assert sol.success
error = np.max(np.abs(sol.y-exact))
inv_c = np.max(np.abs(np.sum(exact*exact, axis=0)-ell2))
inv_e = np.max(np.abs(np.sum(av[:, None]*exact*exact, axis=0)-eps))
assert error < 1e-9
assert inv_c < 1e-13 and inv_e < 1e-13
out = {
    "environment": {"python": platform.python_version(),
                    "numpy": np.__version__, "scipy": scipy.__version__,
                    "sympy": s.__version__, "matplotlib": matplotlib.__version__},
    "units": "nondimensional", "a": av.tolist(), "ell_squared": ell2,
    "epsilon": eps, "A": A, "B": B, "D": D, "k_squared": m,
    "omega": omega, "period": period,
    "max_DOP853_vs_elliptic_error": float(error),
    "max_sphere_residual": float(inv_c),
    "max_energy_residual": float(inv_e),
    "polynomial_FI_residual": str(fi),
    "operator_FI_residual": str(residual),
    "operator_unit_bracket": str(unit_defect),
    "operator_Leibniz_residual": str(leibniz_defect),
    "six_dimensional_FI_residual": str(fi6),
    "Jordan_associator_matrix_identity": "D(B,C;A)=[A,[B,C]]/4",
    "Takhtajan_six_ordered_products": six_products,
    "Takhtajan_shift_triple_constant_recomputed": str(shift_sum),
    "octonion_associator_Leibniz_residual": str(oct_defect),
    "octonion_fixed_D_derivation_basis_products_tested": 64,
    "operator_inputs": ["E11", "E22", "E11", "E12+E21", "E13+E31"],
    "tolerances": {"DOP853_rtol": 2e-12, "DOP853_atol": 2e-14,
                   "elliptic_comparison_gate": 1e-9},
    "samples": len(t), "time_interval": [0, float(t[-1])],
    "figure_projection": "orthographic",
    "figure_axis_limits_common": [-1.2, 1.2],
    "figure_axis_box_aspect": [1, 1, 1],
}
(ROOT/"research/ch37-checks.json").write_text(json.dumps(out, indent=2))
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11,
                     "svg.fonttype": "none", "axes.facecolor": "#11161c",
                     "figure.facecolor": "#11161c", "text.color": "#e8edf3",
                     "axes.labelcolor": "#e8edf3", "xtick.color": "#b0bdcb",
                     "ytick.color": "#b0bdcb", "axes.edgecolor": "#657b8d"})
fig = plt.figure(figsize=(10, 6.2))
ax = fig.add_subplot(111, projection="3d")
ax.set_proj_type("ortho")
ax.computed_zorder = False
u, v = np.meshgrid(np.linspace(0, 2*np.pi, 31),
                   np.linspace(0, np.pi, 17))
sphere = [np.sin(v)*np.cos(u), np.sin(v)*np.sin(u), np.cos(v)]
ellipsoid = [np.sqrt(eps/av[i])*sphere[i] for i in range(3)]
ax.plot_wireframe(*sphere, color="#69879b", linewidth=.5, alpha=.25)
ax.plot_wireframe(*ellipsoid, color="#dec48e", linewidth=.5, alpha=.28)
one = t <= period
ax.plot(*exact[:, one], color="#88dcff", linewidth=2.8)
ax.plot(*(-exact[:, one]), color="#edb18b", linewidth=2.3)
for k in (70, 220):
    q = exact[:, k]
    vel = rhs(0, q)
    ax.quiver(*q, *(vel*1.2), color="#ffe086", linewidth=2.0,
              arrow_length_ratio=.6, zorder=20)
ax.set(xlabel="$L_1$", ylabel="$L_2$", zlabel="$L_3$",
       title="Computed sphere–ellipsoid intersection: two periodic components")
ax.set_box_aspect((1, 1, 1))
for set_lim, set_ticks in ((ax.set_xlim, ax.set_xticks),
                          (ax.set_ylim, ax.set_yticks),
                          (ax.set_zlim, ax.set_zticks)):
    set_lim(-1.2, 1.2)
    set_ticks(np.linspace(-1, 1, 5))
ax.view_init(elev=22, azim=40)
for pane in (ax.xaxis.pane, ax.yaxis.pane, ax.zaxis.pane):
    pane.set_facecolor("#11161c")
    pane.set_edgecolor("#354451")
fig.tight_layout()
fig.savefig(ROOT/"figures/ch37-euler-intersection.svg")
fig.savefig(ROOT/"research/ch37-euler-intersection.png", dpi=150)
plt.close(fig)
fig, axes = plt.subplots(2, 1, figsize=(10, 6.2), sharex=True)
for k, color in enumerate(("#88dcff", "#dec48e", "#edb18b")):
    axes[0].plot(t/period, exact[k], color=color, label=f"$L_{k+1}$")
    axes[1].plot(t/period, sol.y[k]-exact[k], color=color)
axes[0].set(ylabel="Angular-momentum component", title="Euler top: exact elliptic solution")
axes[0].legend(facecolor="#1a232d", labelcolor="#e8edf3", ncol=3)
axes[1].set(xlabel="Time / predicted period", ylabel="ODE minus exact solution")
for ax in axes:
    ax.grid(color="#354451", alpha=.5)
fig.tight_layout()
fig.savefig(ROOT/"figures/ch37-euler-time.svg")
fig.savefig(ROOT/"research/ch37-euler-time.png", dpi=150)
print(json.dumps(out, indent=2))
