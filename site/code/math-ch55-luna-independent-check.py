"""Independent symbolic checks for frozen C55 equations and worked examples."""
import sympy as s

# Two scalar charge vectors give the worked mass matrix in (55.5b).
t = s.symbols("t", real=True, nonnegative=True)
G = s.Matrix([[1, 1], [1, 1 + t**2]])
trace = s.trace(G)
det = G.det()
eigs = [(trace + s.sqrt(trace**2 - 4 * det)) / 2,
        (trace - s.sqrt(trace**2 - 4 * det)) / 2]
assert s.simplify(trace - (2 + t**2)) == 0
assert s.simplify(det - t**2) == 0
assert s.simplify(eigs[0] - (2 + t**2 + s.sqrt(4 + t**4)) / 2) == 0
assert s.simplify(eigs[1] - (2 + t**2 - s.sqrt(4 + t**4)) / 2) == 0

# The one-mode two-generator example in Problem 2.
G2 = s.Matrix([[1, 2], [2, 4]])
assert G2 * s.Matrix([2, -1]) == s.zeros(2, 1)
assert G2 * s.Matrix([1, 2]) == 5 * s.Matrix([1, 2])

# The Euclidean cutoff integral used in (55.9).
r, M, Lam = s.symbols("r M Lam", positive=True)
radial = s.integrate(r**3 / (r**2 + M**2)**2, (r, 0, Lam)) / (8 * s.pi**2)
closed = (s.log(1 + Lam**2 / M**2) - Lam**2 / (Lam**2 + M**2)) / (16 * s.pi**2)
assert s.simplify(radial - closed) == 0

# The sphere flux coefficient in the Euclidean surface-term example.
# Tr[S0 gamma_mu]=4 p_mu/(p^2+m^2); dS=Lambda^3 dOmega.
area = 2 * s.pi**2
angular = area / 4
flux = 4 * Lam**4 / (Lam**2 + M**2) * angular
assert s.simplify(flux - 2 * s.pi**2 * Lam**4 / (Lam**2 + M**2)) == 0

print("55.5b eigenvalues: exact characteristic-polynomial match")
print("Problem 2: null and massive eigenvectors verified")
print("55.9 radial cutoff integral: exact symbolic difference 0")
print("55.8 Euclidean boundary flux: coefficient 2*pi^2*Lambda^4/(Lambda^2+M^2)")
print("scope: algebraic checks; no self-consistent fermion gap or dynamical source loop")
