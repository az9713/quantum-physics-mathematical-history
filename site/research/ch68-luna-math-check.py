import math
import numpy as np
from scipy.optimize import brentq

# Three-color exchange operator eigenvalues from the exchange decomposition.
assert abs(0.5 * (-1 - 1/3) + 2/3) < 1e-15
assert abs(0.5 * (1 - 1/3) - 1/3) < 1e-15

# Restricted CFL map X -> Delta (tr X I - X^T), in matrix-unit basis.
I = np.eye(3)
M = np.zeros((9, 9), dtype=float)
for a in range(3):
    for i in range(3):
        X = np.zeros((3, 3)); X[a, i] = 1
        Y = np.trace(X) * I - X.T
        M[:, 3*a+i] = Y.reshape(9)
svals = np.linalg.svd(M, compute_uv=False)
assert np.allclose(np.sort(svals), [1]*8+[2])

# Finite rank-one Cooper problem for xi=(eps,2eps): negative root iff G>4eps/3.
eps = 0.7
threshold = 4*eps/3
assert 1/(2*eps) + 1/(4*eps) == 3/(4*eps)
for G, should_bind in [(threshold*0.9, False), (threshold*1.1, True)]:
    f0 = G*(1/(2*eps)+1/(4*eps))
    assert (f0 > 1) == should_bind
    if should_bind:
        root = brentq(lambda E: G*(1/(2*eps-E)+1/(4*eps-E))-1, -100*eps, -1e-12)
        assert root < 0 and abs(G*(1/(2*eps-root)+1/(4*eps-root))-1) < 1e-12

# Exact continuum model identities and weak-coupling scaling.
for lam in (0.08, 0.25, 1.0):
    EB = 2/(math.exp(2/lam)-1)  # omega=1
    assert abs(lam*0.5*math.log((2+EB)/EB)-1) < 1e-12
    Delta = 1/math.sinh(1/lam)  # omega=1
    assert abs(lam*math.asinh(1/Delta)-1) < 1e-12

# Son's reduced leading-log BVP: first root and integral-equation reconstruction.
for g in (0.03, 0.1, 0.2):
    a = g*g/(18*math.pi**2)
    L = math.pi/(2*math.sqrt(a))
    assert abs(L - 3*math.pi**2/(math.sqrt(2)*g)) < 1e-12
    def delta(x): return math.sin(math.sqrt(a)*x)
    xs = np.linspace(0, L, 257)
    for x in xs:
        rhs = a*(x*(math.cos(math.sqrt(a)*x)-math.cos(math.sqrt(a)*L))/math.sqrt(a)
                 + (math.sin(math.sqrt(a)*x)-math.sqrt(a)*x*math.cos(math.sqrt(a)*x))/(a))
        assert abs(rhs-delta(x)) < 2e-12
print('PASS: rank-one threshold, SU(3) color eigenvalues, 1+8 singular values, exact toy-model gap identities, Son BVP/integral reconstruction')
print('CFL singular values:', ', '.join(f'{v:.1f}' for v in sorted(svals)))
print('Son exponent coefficient:', 3*math.pi**2/math.sqrt(2))
