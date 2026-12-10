"""Author regression checks for the independently identified C23 defects.

Tests reconstruct examples and counterexamples; they do not import author code
or confer independent mathematical acceptance.
"""
from pathlib import Path
import hashlib
import json
import platform
import numpy as np
import sympy as s
from scipy.integrate import quad
from scipy.special import erfc

ROOT = Path(__file__).resolve().parents[1]
I = s.eye(2)
X = s.Matrix([[0, 1], [1, 0]])
Y = s.Matrix([[0, -s.I], [s.I, 0]])
Z = s.diag(1, -1)
kron = s.kronecker_product
zero = s.zeros(2)
out = {'author_only': True, 'independent_acceptance': 'Not claimed',
       'python': platform.python_version(), 'exact_checks': {},
       'numeric_abs_tolerance': 2e-11}

# General tensor transfer and its complex linearity, including nonreal entries.
omega = s.Matrix([1, 0, 0, 1])/s.sqrt(2)
M = s.Matrix([[1+s.I, 2-3*s.I], [4+s.I, -2*s.I]])
assert kron(M, I)*omega == kron(I, M.T)*omega
assert (s.I*M).T == s.I*M.T
comm = X*Y-Y*X
original = s.I*comm
transfer = s.I*(Y.T*X.T-X.T*Y.T)
assert original.T == transfer == -2*Z
wrong_double_conjugation = -s.I*(Y.T*X.T-X.T*Y.T)
assert wrong_double_conjugation == 2*Z != original.T
out['exact_checks']['complex_linear_order_reversing_transfer'] = 'passed'

# The weighted Hermitian criterion requires an initially Hermitian observable.
D = s.diag(s.Rational(1, 2), s.sqrt(3)/2)
for herm in [I, X, Y, Z, X+2*Y+3*Z]:
    N = D*herm.T*D.inv()
    commute = herm.T*D**2-D**2*herm.T == zero
    assert (s.simplify(N-N.H) == zero) == commute
bad = s.I*I
assert bad.T*D**2-D**2*bad.T == zero
assert D*bad.T*D.inv() != (D*bad.T*D.inv()).H
out['exact_checks']['weighted_match_Hermitian_hypothesis'] = 'passed'

# Finite record-first unitary embedding for the reset instrument.
K0, K1 = s.diag(1, 0), s.Matrix([[0, 1], [0, 0]])
V = s.Matrix.vstack(K0, K1)
U = s.Matrix([[1, 0, 0, 0], [0, 0, 1, 0],
              [0, 1, 0, 0], [0, 0, 0, 1]])
assert U.H*U == s.eye(4) and V.H*V == I
record0 = s.Matrix([1, 0])
for j in range(2):
    ej = I[:, j]
    assert U*kron(record0, ej) == V*ej
out['exact_checks']['finite_record_first_unitary'] = 'passed'

# Zero initial partial sums must not be divided by, and w=1 has no remainder.
weights = [s.Rational(1, 2), s.Rational(1, 3), s.Rational(1, 6)]
phi = [0, 0, 1]
partial = [sum(abs(phi[j])**2/weights[j] for j in range(n))
           for n in range(1, 4)]
assert partial == [0, 0, 6]
pure = s.diag(1, 0)
assert pure-s.Matrix([1, 0])*s.Matrix([[1, 0]]) == zero
assert sum(s.Rational(1, 2)**j for j in range(1, 100)) == 1-s.Rational(1, 2)**99
assert s.summation(s.Rational(1, 4)**s.Symbol('j'),
                   (s.Symbol('j'), 1, s.oo)) == s.Rational(1, 3)
out['exact_checks']['zero_partial_sums_unit_weight_and_normalization'] = 'passed'

# A correlated random label can be perfectly inferred locally, while the
# unconditioned marginal is uniform: this does not encode A's chosen setting.
projectors = [s.diag(1, 0), s.diag(0, 1)]
joint = [[s.simplify((omega.H*kron(p, q)*omega)[0])
          for q in projectors] for p in projectors]
assert joint == [[s.Rational(1, 2), 0], [0, s.Rational(1, 2)]]
out['exact_checks']['orthogonal_label_inference'] = 'passed'

# Correlated Schwartz waves exp(+-ia xQ) have the same pointer marginal, but
# opposite X-Pi covariance. Their RMS pointer noise/disturbance must agree.
a, g = .7, 2.0
normal = lambda x: np.exp(-x*x/2)/np.sqrt(2*np.pi)
moment2 = quad(lambda x: x*x*normal(x), -np.inf, np.inf,
               epsabs=1e-12, epsrel=1e-12)[0]
q0, q1 = .3, -.7
kernels = []
for sign in [-1, 1]:
    phase = sign*a*(q0-q1)
    re = quad(lambda x: normal(x)*np.cos(phase*x), -np.inf, np.inf,
              epsabs=1e-12, epsrel=1e-12)[0]
    im = quad(lambda x: normal(x)*np.sin(phase*x), -np.inf, np.inf,
              epsabs=1e-12, epsrel=1e-12)[0]
    kernels.append((re+1j*im)*np.exp(-(q0*q0+q1*q1)/4)/np.sqrt(2*np.pi))
expected_kernel = np.exp(-(q0*q0+q1*q1)/4-a*a*(q0-q1)**2/2)/np.sqrt(2*np.pi)
assert max(abs(k-expected_kernel) for k in kernels) < 2e-11
pointer_var_q = moment2
pointer_var_pi = moment2/4+a*a*moment2
noise2, disturbance2 = pointer_var_q/g**2, g**2*pointer_var_pi
assert abs(noise2-.25) < 2e-11
assert abs(disturbance2-2.96) < 2e-11
assert np.sqrt(noise2*disturbance2) >= .5
out['correlated_pointer'] = {'coupling_g': g, 'correlation_phase_a': a,
    'same_pointer_kernel_residual': float(max(abs(k-expected_kernel) for k in kernels)),
    'X_Pi_covariances': [-a*moment2, a*moment2],
    'noise_RMS_squared_both_states': noise2,
    'disturbance_RMS_squared_both_states': disturbance2}

# Original 3D oscillator tail, independently normalized as a radial density.
radial = lambda t: 4*t*t*np.exp(-t*t)/np.sqrt(np.pi)
radial_norm = quad(radial, 0, np.inf, epsabs=1e-12, epsrel=1e-12)[0]
tail = quad(radial, np.sqrt(3), np.inf, epsabs=1e-12, epsrel=1e-12)[0]
formula = erfc(np.sqrt(3))+2*np.sqrt(3/np.pi)*np.exp(-3)
assert abs(radial_norm-1) < 2e-11 and abs(tail-formula) < 2e-11
out['original_3D_oscillator'] = {'radial_normalization': radial_norm,
    'outside_classical_energy_radius_probability': tail,
    'closed_formula_residual': float(tail-formula),
    'one_dimensional_variant_erfc1': float(erfc(1))}

out['manuscript_sha256'] = hashlib.sha256((ROOT/'chapters/ch23.html').read_bytes()).hexdigest()
(ROOT/'research/ch23-repair-check-results.json').write_text(
    json.dumps(out, indent=2), encoding='utf-8')
print(json.dumps(out, indent=2))
