"""Independent numerical/symbolic checks for Bohr C06-S01.

This checks the displayed modern formulas, not finite-polygon dynamics or
global uniqueness of the nonlinear stationary configuration.
"""
import json
from pathlib import Path
import mpmath as mp
import sympy as sp

mp.mp.dps = 60

# Independent integral representation of R and the displayed elliptic formula.
def r_direct(alpha):
    rho = mp.tan(alpha) ** 2
    return mp.quad(lambda t: rho**3 / (1 + rho**2 - 2*rho*mp.cos(t))**mp.mpf("1.5"),
                   [0, mp.pi]) / mp.pi

def r_elliptic(alpha):
    k = mp.sin(2*alpha)
    return 2*mp.sin(alpha)**6*mp.ellipe(k*k)/(mp.pi*mp.cos(2*alpha)**2)

angles = [20, 30, 40, 50, 70]
elliptic_errors = {str(a): str(abs(r_direct(mp.radians(a))-r_elliptic(mp.radians(a))))
                   for a in angles}
assert max(mp.mpf(v) for v in elliptic_errors.values()) < mp.mpf("1e-55")

# Verify the centroid quadratic's ordered-pair normalization by direct matrix
# expansion for three distinct radii and positive ring occupancies.
Z, n = 4, [2, 3, 1]
a = [mp.mpf("0.7"), mp.mpf("1.4"), mp.mpf("2.2")]
I = [[mp.mpf("0") for _ in a] for _ in a]
for i in range(3):
    for j in range(3):
        if i != j:
            I[i][j] = mp.quad(lambda t: (a[i]**2+a[j]**2-2*a[i]*a[j]*mp.cos(t))**mp.mpf("-1.5"),
                               [0, mp.pi]) / mp.pi
H = mp.matrix(3)
for i in range(3):
    H[i,i] = Z*n[i]/a[i]**3 - sum(n[i]*n[j]*I[i][j] for j in range(3) if j != i)
    for j in range(3):
        if i != j:
            H[i,j] = n[i]*n[j]*I[i][j]
z = mp.matrix([mp.mpf("0.2"), mp.mpf("-0.3"), mp.mpf("0.8")])
q_matrix = (z.T*H*z)[0]/2
q_pairs = Z*sum(n[i]*z[i]**2/a[i]**3 for i in range(3))/2
q_pairs -= sum(n[i]*n[j]*I[i][j]*(z[i]-z[j])**2/2
               for i in range(3) for j in range(i+1,3))
assert abs(q_matrix-q_pairs) < mp.mpf("1e-55")

# Differentiate the arbitrary-charge energy and compare its full symbolic
# Hessian with the formula in (6S.8a); also verify common-translation nullity.
aa, zz, b1, b2, z1, z2, nn, ss = sp.symbols("a z b1 b2 Z1 Z2 n S", positive=True)
U = nn/(2*aa**2) + nn*ss/aa + z1*z2/(b1+b2) - nn*(z1/sp.sqrt(aa**2+(zz+b1)**2)+z2/sp.sqrt(aa**2+(zz-b2)**2))
vars_ = (aa, zz, b1, b2)
Hsym = sp.hessian(U, vars_)
T1 = sp.Matrix([[1,0,0,0],[0,1,1,0]])
T2 = sp.Matrix([[1,0,0,0],[0,1,0,-1]])
y1 = sp.Matrix([aa, zz+b1]); y2 = sp.Matrix([aa, zz-b2])
ea = sp.Matrix([1,0,0,0]); vv = sp.Matrix([0,0,1,1])
Hformula = (3*nn/aa**4+2*nn*ss/aa**3)*(ea*ea.T) + 2*z1*z2/(b1+b2)**3*(vv*vv.T)
for Zi, Ti, yi in ((z1,T1,y1),(z2,T2,y2)):
    d2 = (yi.T*yi)[0]
    Hformula += nn*Zi*Ti.T*(sp.eye(2)/d2**sp.Rational(3,2)-3*yi*yi.T/d2**sp.Rational(5,2))*Ti
assert all(sp.simplify(Hsym[i,j]-Hformula[i,j]) == 0 for i in range(4) for j in range(4))
translation = sp.Matrix([0,1,-1,1])
assert all(sp.simplify(v) == 0 for v in Hsym*translation)

# Stationary asymmetric e,2e/n=3 example residual and independent Schur check.
u1 = mp.mpf("1.44610477775929332905183495250363938659666601")
u2 = mp.mpf("0.136789188162439087114858778517310498557609896")
f1 = 3*u1/(1+u1*u1)**mp.mpf("1.5") - 2/(u1+u2)**2
f2 = 3*u2/(1+u2*u2)**mp.mpf("1.5") - 1/(u1+u2)**2
F = 1/(1+u1*u1)**mp.mpf("1.5") + 2/(1+u2*u2)**mp.mpf("1.5") - 1/mp.sqrt(3)
assert max(abs(f1),abs(f2)) < mp.mpf("1e-40")
assert abs(F-mp.mpf("1.55179544372571178240925277589968038228389588")) < mp.mpf("1e-40")

# Problem 2 lithium two-ring matrix from the stated chapter radii.
ar1, ar2 = mp.mpf("0.36153547"), mp.mpf("1.18189768")
q = ar1/ar2
alpha = mp.atan(mp.sqrt(q))
R12 = r_direct(alpha)
R21 = r_direct(mp.atan(1/mp.sqrt(q)))
G1 = 3-R12
G2 = 3-2*R21
I12 = R12/ar1**3
C = 2*I12
A = 6/ar1**3
B = 3/ar2**3
trace = A+B-2*C
disc = mp.sqrt((A-B)**2+4*C**2)
li_eigs = [(trace-disc)/2,(trace+disc)/2]
assert G1 > mp.mpf("0.25") and G2 > 0 and min(li_eigs) > 0

# Problem 3 numerical frozen/relaxed curvature relation, using the explicit
# electronic Hessian printed in the candidate.
hee = mp.matrix([[mp.mpf("22.78417748"),mp.mpf("5.88933541")],
                 [mp.mpf("5.88933541"),mp.mpf("18.48098379")]])
relaxed_z = hee[1,1]-hee[0,1]**2/hee[0,0]
assert abs(relaxed_z-mp.mpf("16.9587")) < mp.mpf("1e-3")

result = {
    "elliptic_vs_direct_R_absolute_errors": elliptic_errors,
    "centroid_ordered_sum_vs_matrix_abs_error": str(abs(q_matrix-q_pairs)),
    "symbolic_Hessian_formula_equal": True,
    "translation_null_vector_exact": True,
    "asymmetric_stationarity_residuals": [str(f1), str(f2)],
    "F": str(F),
    "lithium_R12_R21_G1_G2": [str(x) for x in (R12,R21,G1,G2)],
    "lithium_collective_eigenvalues": [str(x) for x in li_eigs],
    "problem3_relaxed_height_curvature": str(relaxed_z),
    "scope": "Independent formula checks; no exact finite-polygon or global-root claim."
}
out = Path(__file__).with_name("ch06-s01-luna-independent.json")
out.write_text(json.dumps(result, indent=2), encoding="utf-8")
print(json.dumps(result, indent=2))
