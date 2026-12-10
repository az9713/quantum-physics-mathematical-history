"""Executed checks for C26 review repairs; not independent acceptance."""
from pathlib import Path
import json
import math
import numpy as np
from scipy.integrate import quad
from scipy.special import eval_hermite

ROOT = Path(__file__).resolve().parents[1]
results = {}

# A bounded reduced dipole need not control the full absolute integral.
counter = []
for radius in [1.5, 2.0, 4.0, 10.0]:
    moment = quad(lambda y: abs(y*math.cos(math.pi*y)),
                  -1, 1, points=[-.5, .5], epsabs=1e-13)[0]
    absolute = radius**2*moment/math.sqrt(2)
    expected = math.sqrt(2)*radius**2/math.pi
    signed = quad(lambda y: y*math.cos(math.pi*y), -1, 1)[0]
    assert abs(absolute-expected) < 1e-12
    assert abs(signed) < 1e-14
    counter.append({"R": radius, "absolute_electronic_moment": absolute,
                    "signed_reduced_element": signed})
results["dipole_counterexample"] = counter
results["absolute_integral_truncations"] = [
    {"upper_R": upper, "integral": math.sqrt(2)/math.pi*(upper-1),
     "operator_squared_norm_truncated": (upper**3-1)/9}
    for upper in [2, 10, 100]]

# Signed displacement: the complex-generating proof has a |Delta| majorant.
overlaps = []
for displacement in [-2.0, -.2, .2, 2.0]:
    s = displacement**2/2
    for v in range(9):
        def integrand(x):
            return (eval_hermite(v, x-displacement) *
                    math.exp(-((x-displacement)**2+x*x)/2) /
                    math.sqrt(math.pi*2**v*math.factorial(v)))
        observed = quad(integrand, -np.inf, np.inf,
                        epsabs=2e-12, epsrel=2e-12)[0]
        target = math.exp(-s/2)*(-displacement/math.sqrt(2))**v
        target /= math.sqrt(math.factorial(v))
        assert abs(observed-target) < 2e-12
        overlaps.append({"Delta": displacement, "v": v,
                         "absolute_error": abs(observed-target)})
results["signed_displacement_max_error"] = max(x["absolute_error"]
                                               for x in overlaps)
results["signed_displacement_count"] = len(overlaps)

# Full degenerate zero-third-block example.
gap, coupling = 2.0, .3
k2 = np.diag([0., 0., gap])
k3 = np.array([[0., 0., coupling], [0., 0., coupling],
               [coupling, coupling, 0.]])
pi = np.diag([1., 1., 0.])
reduced_inverse = np.diag([0., 0., 1/gap])
c4 = -pi@k3@reduced_inverse@k3@pi
e4, vectors = np.linalg.eigh(c4[:2, :2])
assert np.max(abs(e4-[-2*coupling**2/gap, 0])) < 1e-14
zero_block = []
for kappa in [.1, .05, .025]:
    observed = np.linalg.eigvalsh(k2+kappa*k3)[0]
    exact = -4*kappa**2*coupling**2 / (
        gap+math.sqrt(gap**2+8*kappa**2*coupling**2))
    assert abs(observed-exact) < 2e-14
    zero_block.append({"kappa": kappa, "scaled_energy": observed,
                       "predicted_second_coefficient": float(e4[0]),
                       "coefficient_error": abs(observed/kappa**2-e4[0])})
results["degenerate_zero_block"] = zero_block

# A nonzero third block with a two-dimensional selected third eigenspace.
k2 = np.diag([0., 0., 0., 2.])
k3 = np.diag([.4, .4, -.3, 0.])
k3[:3, 3] = [.2, -.15, .1]
k3[3, :3] = k3[:3, 3]
k4 = np.zeros((4, 4))
k4[:3, :3] = [[1., .3, .2], [.3, .7, .4], [.2, .4, -.5]]
pi = np.diag([1., 1., 1., 0.])
gamma = np.diag([1., 1., 0., 0.])
red = np.diag([0., 0., 0., .5])
third_inverse = np.diag([0., 0., -1/.7, 0.])
third = .4
c4 = pi@k4@pi-pi@k3@red@k3@pi
e4, vectors = np.linalg.eigh(c4[:2, :2])
residuals = []
for index in [0, 1]:
    u0 = np.zeros(4)
    u0[:2] = vectors[:, index]
    w1 = np.zeros(4)
    w1[:2] = vectors[:, 1-index]  # freedom is the whole selected kernel
    u1 = -red@k3@u0+third_inverse@(e4[index]*np.eye(4)-c4)@u0+w1
    rhs = (third*np.eye(4)-k3)@u1+(e4[index]*np.eye(4)-k4)@u0
    u2 = red@rhs
    r0 = np.linalg.norm(k2@u0)
    r1 = np.linalg.norm(k2@u1+(k3-third*np.eye(4))@u0)
    r2 = np.linalg.norm(k2@u2-rhs)
    assert max(r0, r1, r2) < 2e-13
    residuals.append({"fourth_coefficient": float(e4[index]),
                      "zeroth_residual": r0, "first_residual": r1,
                      "second_residual": r2,
                      "free_kernel_component_norm": float(np.linalg.norm(w1))})
results["selected_third_eigenblock"] = residuals

# Non-Abelian transporter gauge law: entries may change; trace/eigenvalues do not.
sigma_z = np.diag([1., -1.])
sigma_x = np.array([[0., 1.], [1., 0.]])
amat = np.array([[.2, .1+.2j], [.1-.2j, -.3]])


def exp_i(matrix, time):
    eigenvalues, basis = np.linalg.eigh(matrix)
    return (basis*np.exp(1j*time*eigenvalues))@basis.conj().T


u0 = exp_i(sigma_x, .37)
max_residual = 0.
for time in np.linspace(0, 2*math.pi, 17):
    unitary = exp_i(sigma_z, time)@u0
    prime = 1j*sigma_z@unitary
    w = exp_i(amat, time)
    wnew = unitary.conj().T@w@u0
    derivative = prime.conj().T@w@u0+unitary.conj().T@(1j*amat@w)@u0
    anew = unitary.conj().T@amat@unitary+1j*unitary.conj().T@prime
    max_residual = max(max_residual, np.linalg.norm(derivative-1j*anew@wnew))
assert max_residual < 2e-14
loop = exp_i(amat, 2*math.pi)
transformed_loop = u0.conj().T@loop@u0
assert abs(np.trace(loop)-np.trace(transformed_loop)) < 2e-14
results["matrix_holonomy"] = {
    "transport_equation_max_residual": max_residual,
    "matrix_entry_change_norm": float(np.linalg.norm(loop-transformed_loop)),
    "trace_change": float(abs(np.trace(loop)-np.trace(transformed_loop)))}

(ROOT / "research/ch26-repair-checks.json").write_text(
    json.dumps(results, indent=2)+"\n", encoding="utf-8")
print(json.dumps(results, indent=2))
