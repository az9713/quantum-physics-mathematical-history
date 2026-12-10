"""Additional finite example checks for C25; no general theorem certification."""
from pathlib import Path
import json
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq

ROOT = Path(__file__).resolve().parents[1]
# The local Schur example in the solutions.
a, b, delta = 3., .7, 2.
g = a-b*b/delta**2
schur = []
for q in [.1, .03, .01, .003]:
    lo = np.linalg.eigvalsh([[a*q*q, b*q], [b*q, delta**2]])[0]
    schur.append({'q': q, 'lambda_over_q2': float(lo/q**2),
                  'coefficient': g})
assert abs(schur[-1]['lambda_over_q2']-g) < 1e-6
# Three-dimensional vector-spring example: rationalize the acoustic root.
m1, m2, k, spacing = 1., 4., 1., 1.
expected_c2 = 2*k*spacing**2/(m1+m2)
three_d = []
direction = np.array([1., 2., 3.])/np.sqrt(14.)
for rho in [.1, .03, .01, .003]:
    q = rho*direction
    det = 64*k*k*(1-np.prod(np.cos(q*spacing/2)**2))/(m1*m2)
    trace = 8*k*(1/m1+1/m2)
    upper = (trace+np.sqrt(trace**2-4*det))/2
    lower = det/upper
    three_d.append({'rho': rho, 'lambda_over_rho2': float(lower/rho**2)})
assert abs(three_d[-1]['lambda_over_rho2']-expected_c2) < 1e-6
# Exact analytic survival integrated by adaptive quadrature, independent of the figure grid.
A, attempt, ramp, start = 5000., 1e8, 1., 100.
rate = lambda T: attempt*np.exp(-A/T)
survival = lambda T: np.exp(-quad(lambda u: rate(u)/ramp, start, T,
                                epsabs=1e-12, epsrel=1e-12)[0])
intensity = lambda T: rate(T)*survival(T)
peak = brentq(lambda T: rate(T)-ramp*A/T**2, 100., 600., xtol=1e-11)
peak_residual = rate(peak)-ramp*A/peak**2
inverse = []
for T in [200., 230., 250.]:
    area = quad(intensity, T, 350., epsabs=1e-12, epsrel=1e-11)[0]
    inferred = ramp*intensity(T)/area
    inverse.append({'T_K': T, 'true_rate': rate(T), 'inferred_rate': inferred,
                    'relative_error': abs(inferred/rate(T)-1)})
assert max(v['relative_error'] for v in inverse) < 1e-9
assert abs(peak_residual) < 1e-13
# Two-ramp peak extraction, solution25.5.
ramp2 = 2.
peak2 = brentq(lambda T: rate(T)-ramp2*A/T**2, 100., 600.)
recovered_A = np.log((ramp2/peak2**2)/(ramp/peak**2))/(1/peak-1/peak2)
assert abs(recovered_A-A) < 1e-7
report = {'author_only': True, 'precision': 'float64',
          'schur_coefficient': schur, 'three_dimensional_acoustic': three_d,
          'expected_3d_c2': expected_c2, 'trap_peak_residual': peak_residual,
          'trap_inverse': inverse, 'two_ramp_recovered_A_K': recovered_A,
          'quadrature': 'scipy quad epsabs1e-12, epsrel1e-11 or stricter; tail to350K negligible for these inputs'}
(ROOT/'code/ch25-model-results.json').write_text(json.dumps(report, indent=2), encoding='utf-8')
print(json.dumps(report, indent=2))
