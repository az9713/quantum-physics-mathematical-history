"""C23 exact finite algebra and Gaussian checks; computed scientific figures.

Author verification, not independent acceptance. Dimensionless computations set
hbar=m=L=1; physical units and scaling are stated in the manuscript. No RNG.
"""
from pathlib import Path
from itertools import product
import hashlib
import json
import platform
import numpy as np
import sympy as s
import scipy
from scipy.integrate import quad
from scipy.special import erfc
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'research/ch23-computation-results.json'
REPORT = {'author_only': True, 'independent_acceptance': 'Not claimed',
          'environment': {'python': platform.python_version(),
                          'sympy': s.__version__, 'numpy': np.__version__,
                          'scipy': scipy.__version__,
                          'matplotlib': matplotlib.__version__},
          'units': 'hbar=m=L=1 in numerical checks; r and angles dimensionless',
          'tolerances': {'matrix_exact': 'zero symbolic residual',
                         'numeric_covariance_abs': 2e-10,
                         'gaussian_integrals_abs': 2e-10},
          'random_seed': 'None; deterministic exact and quadrature checks'}

I = s.eye(2)
X = s.Matrix([[0, 1], [1, 0]])
Y = s.Matrix([[0, -s.I], [s.I, 0]])
Z = s.diag(1, -1)
psi = s.Matrix([0, 1, -1, 0]) / s.sqrt(2)
rho = psi*psi.H
kron = s.kronecker_product
assert (psi.H*psi)[0] == 1
correlations = []
for i, a in enumerate([X, Y, Z]):
    for j, b in enumerate([X, Y, Z]):
        val = s.simplify((psi.H*kron(a, b)*psi)[0])
        assert val == (-1 if i == j else 0)
        correlations.append(str(val))
A0, A1 = kron(Z, I), kron(X, I)
B0, B1 = kron(I, (Z+X)/s.sqrt(2)), kron(I, (Z-X)/s.sqrt(2))
C = A0*(B0+B1)+A1*(B0-B1)
assert C*psi == -2*s.sqrt(2)*psi
comm = lambda a, b: a*b-b*a
assert C*C == 4*s.eye(4)-comm(A0, A1)*comm(B0, B1)
REPORT['singlet_correlations_xyz'] = correlations
REPORT['CHSH_eigenvalues_exact'] = {str(k): int(v) for k, v in C.eigenvals().items()}
REPORT['CHSH_deterministic_values'] = sorted(set(
    a0*(b0+b1)+a1*(b0-b1) for a0, a1, b0, b1 in product([-1, 1], repeat=4)))
assert REPORT['CHSH_deterministic_values'] == [-2, 2]


def reduce_b(mat, da, db):
    return s.Matrix(db, db, lambda j, k: sum(mat[i*db+j, i*db+k] for i in range(da)))


K0 = s.diag(1, 0)
K1 = s.Matrix([[0, 1], [0, 0]])
assert K0.H*K0+K1.H*K1 == I
output = sum((kron(k, I)*rho*kron(k.H, I) for k in [K0, K1]), s.zeros(4))
assert reduce_b(output, 2, 2) == reduce_b(rho, 2, 2) == I/2
REPORT['nonunitary_local_channel_remote_residual'] = '0'

# A nonorthogonal ensemble with rho=diag(1/4,3/4): the two signed vectors
# have coefficients sqrt(p/2), +/-sqrt((1-p)/2).
p = s.Rational(1, 4)
v0 = s.Matrix([s.sqrt(p/2), s.sqrt((1-p)/2)])
v1 = s.Matrix([s.sqrt(p/2), -s.sqrt((1-p)/2)])
assert v0*v0.H+v1*v1.H == s.diag(p, 1-p)
weighted_rows = [s.Matrix([s.conjugate(v[0])/s.sqrt(p),
                           s.conjugate(v[1])/s.sqrt(1-p)]) for v in [v0, v1]]
assert sum((u*u.H for u in weighted_rows), s.zeros(2)) == I
purification = s.Matrix([s.sqrt(p), 0, 0, s.sqrt(1-p)])
for u, v in zip(weighted_rows, [v0, v1]):
    assert kron(u.H, I)*purification == v
REPORT['ensemble_theorem_exact_residuals'] = ['0', '0', '0']
REPORT['maximum_steering_p_quarter_to_plus'] = '3/8'
REPORT['countable_truncation_weights'] = [
    {'N': n, 'pmax': str((1-s.Rational(1, 2)**n)/n)} for n in [1, 2, 4, 8, 16]]

# Symbolic covariance, conditional variances, kernel purity, and propagation.
sp, sm, h, t, mass = s.symbols('s_plus s_minus hbar t m', positive=True)
xx = (sp**2+sm**2)/2
xc = (sp**2-sm**2)/2
pp = h**2*(sp**-2+sm**-2)/8
pc = h**2*(sp**-2-sm**-2)/8
V = s.Matrix([[xx, 0, xc, 0], [0, pp, 0, pc],
              [xc, 0, xx, 0], [0, pc, 0, pp]])
omega = s.diag(s.Matrix([[0, 1], [-1, 0]]), s.Matrix([[0, 1], [-1, 0]]))
assert all(s.simplify(e) == 0 for e in V*omega*V-h**2*omega/4)
vx = s.factor(xx-xc**2/xx)
vp = s.factor(pp-pc**2/pp)
assert s.factor(vx-2*sp**2*sm**2/(sp**2+sm**2)) == 0
assert s.factor(vp-h**2/(2*(sp**2+sm**2))) == 0
free = s.diag(s.Matrix([[1, t/mass], [0, 1]]), s.Matrix([[1, t/mass], [0, 1]]))
vt = free*V*free.T
matched = s.Matrix([[1, 0, -1, 2*t/mass]])
value = (matched*vt*matched.T)[0]
assert s.factor(value-(2*sm**2+t**2*h**2/(2*mass**2*sp**2))) == 0
REPORT['symbolic_gaussian_residuals'] = {'symplectic': '0', 'conditionals': '0',
                                          'free_matched_variance': '0'}

gaussians = []
for r in [0, .5, 1, 1.5, 2]:
    plus, minus = np.exp(r), np.exp(-r)
    xvar = (plus**2+minus**2)/2
    cvar = (plus**2-minus**2)/2
    pvar = (plus**-2+minus**-2)/8
    dvar = (plus**-2-minus**-2)/8
    covariance = np.array([[xvar, 0, cvar, 0], [0, pvar, 0, dvar],
                           [cvar, 0, xvar, 0], [0, dvar, 0, pvar]])
    for sigma in [plus, minus]:
        norm = quad(lambda q: np.exp(-q*q/(2*sigma*sigma))/(np.sqrt(2*np.pi)*sigma), -np.inf, np.inf,
                    epsabs=2e-12, epsrel=2e-12)[0]
        second = quad(lambda q: q*q*np.exp(-q*q/(2*sigma*sigma))/(np.sqrt(2*np.pi)*sigma), -np.inf, np.inf,
                      epsabs=2e-12, epsrel=2e-12)[0]
        assert abs(norm-1) < 2e-10 and abs(second-sigma*sigma) < 2e-10
    # Conditional y integration uses its normalized amplitude slice at x=1.
    mean, var = cvar/xvar, xvar-cvar*cvar/xvar
    cond_second = quad(lambda y: (y-mean)**2*np.exp(-(y-mean)**2/(2*var))/np.sqrt(2*np.pi*var),
                       -np.inf, np.inf, epsabs=2e-12, epsrel=2e-12)[0]
    assert abs(cond_second-var) < 2e-10
    gaussians.append({'r': r, 'covariance': covariance.tolist(),
                      'xB_given_xA1_mean': mean, 'x_inference_variance': var,
                      'p_inference_variance': pvar-dvar*dvar/pvar,
                      'inference_product_over_hbar_half': 1/np.cosh(2*r),
                      'purity': 1/np.cosh(2*r), 'kinetic_energy': pvar})
REPORT['gaussians'] = gaussians
REPORT['erfc1'] = float(erfc(1))

# Local detection selection toy, including independent shared sign.
selected = {}
for x, y in product([0, 1], repeat=2):
    samples = []
    for xs, ys, rr in product([0, 1], [0, 1], [-1, 1]):
        if x == xs and y == ys:
            samples.append((rr, rr*(-1)**(xs*ys)))
    assert len(samples) == 2
    assert sum(a for a, b in samples) == sum(b for a, b in samples) == 0
    selected[f'{x}{y}'] = sum(a*b for a, b in samples)/len(samples)
assert selected['00']+selected['01']+selected['10']-selected['11'] == 4
REPORT['postselected_local_model'] = {'coincidence_probability': .25,
                                       'correlations': selected, 'S': 4}
REPORT['problem_answers'] = {'Gaussian_r_log2_cosine': '17/8',
                              'Gaussian_r_log2_purity': '8/17',
                              'noisy_CHSH_v_three_quarters': float(3*s.sqrt(2)/2),
                              'environment_gamma': '1/4', 'environment_trace_norm': '1/4'}

plt.rcParams.update({'figure.facecolor': '#11161c', 'axes.facecolor': '#11161c',
                     'text.color': '#e8edf3', 'axes.labelcolor': '#e8edf3',
                     'xtick.color': '#b0bdcb', 'ytick.color': '#b0bdcb',
                     'axes.edgecolor': '#8296aa', 'font.size': 11,
                     'svg.fonttype': 'none', 'savefig.facecolor': '#11161c'})
colors = ['#a9d8ef', '#dec48e', '#c9b3e8']
fig, axes = plt.subplots(1, 2, figsize=(10, 4.8), constrained_layout=True)
angle = np.linspace(0, 2*np.pi, 721)
for r, color in zip([0, .75, 1.5], colors):
    plus, minus = np.exp(r), np.exp(-r)
    u, v = plus*np.cos(angle), minus*np.sin(angle)
    a, b = (u+v)/np.sqrt(2), (u-v)/np.sqrt(2)
    assert np.max(abs(u*u/plus**2+v*v/minus**2-1)) < 2e-14
    axes[0].plot(a, b, color=color, label=f'r={r:g}')
axes[0].set(xlabel=r'$x_A/L$', ylabel=r'$x_B/L$', xlim=(-3.6, 3.6), ylim=(-3.6, 3.6))
axes[0].set_aspect('equal')
axes[0].set_title('Unit covariance contours')
axes[0].legend(frameon=False, loc='upper left')
rgrid = np.linspace(0, 2, 401)
axes[1].semilogy(rgrid, 1/np.cosh(2*rgrid), color=colors[0], label='Inference product / (ℏ/2)')
axes[1].semilogy(rgrid, np.cosh(2*rgrid), color=colors[1], label='Kinetic energy / E*')
axes[1].set(xlabel='Squeezing parameter r', ylabel='Dimensionless ratios', xlim=(0, 2))
axes[1].set_title('E* = ℏ² / (4 m L²)')
axes[1].legend(frameon=False, fontsize=9, loc='upper left')
for ax in axes:
    ax.grid(alpha=.17)
fig.savefig(ROOT / 'figures/ch23-covariance.svg', bbox_inches='tight', pad_inches=.18)
fig.savefig(ROOT / 'figures/ch23-covariance.png', dpi=150, bbox_inches='tight', pad_inches=.18)
plt.close(fig)

fig, axes = plt.subplots(1, 2, figsize=(10, 4.8), constrained_layout=True)
theta = np.linspace(0, np.pi, 721)
axes[0].plot(theta/np.pi, -np.cos(theta), color=colors[0], label='Singlet')
axes[0].plot(theta/np.pi, -1+2*theta/np.pi, color=colors[1], label='Local sign model')
axes[0].plot(theta/np.pi, -np.cos(theta)/3, color=colors[2], label='Isotropic product mixture')
axes[0].set(xlabel='Relative angle θ / π', ylabel='Sign correlation E', xlim=(0, 1), ylim=(-1.07, 1.07))
axes[0].legend(frameon=False, fontsize=9, loc='upper left')
tgrid = np.linspace(0, np.pi/2, 401)
axes[1].plot(tgrid/np.pi, 2*(np.cos(tgrid)+np.sin(tgrid)), color=colors[0], label='Singlet |S|')
axes[1].axhline(2, color=colors[1], linestyle='--', label='Local sign model and local bound')
axes[1].axhline(2*np.sqrt(2), color=colors[2], linestyle=':', label='Quantum bound')
axes[1].set(xlabel='Analyzer parameter θ / π', ylabel='Absolute CHSH value', xlim=(0, .5), ylim=(1.85, 3.05))
axes[1].legend(frameon=False, fontsize=9, loc='upper center', bbox_to_anchor=(.5, 1.25))
for ax in axes:
    ax.grid(alpha=.17)
fig.savefig(ROOT / 'figures/ch23-bell.svg', bbox_inches='tight', pad_inches=.18)
fig.savefig(ROOT / 'figures/ch23-bell.png', dpi=150, bbox_inches='tight', pad_inches=.18)
plt.close(fig)
REPORT['figures'] = {'covariance_ellipse_vertices_per_curve': len(angle),
                       'r_grid': [0, 2, len(rgrid)],
                       'bell_theta_grid': [0, 'pi', len(theta)],
                       'CHSH_theta_grid': [0, 'pi/2', len(tgrid)]}
figure_data = {'units': REPORT['units'], 'ellipses': [],
               'r_grid': rgrid.tolist(),
               'inference_ratio': (1/np.cosh(2*rgrid)).tolist(),
               'energy_ratio': np.cosh(2*rgrid).tolist(),
               'bell_theta_radians': theta.tolist(),
               'singlet_E': (-np.cos(theta)).tolist(),
               'local_sign_E': (-1+2*theta/np.pi).tolist(),
               'product_mixture_E': (-np.cos(theta)/3).tolist(),
               'CHSH_theta_radians': tgrid.tolist(),
               'singlet_abs_CHSH': (2*(np.cos(tgrid)+np.sin(tgrid))).tolist()}
for r in [0, .75, 1.5]:
    u, v = np.exp(r)*np.cos(angle), np.exp(-r)*np.sin(angle)
    figure_data['ellipses'].append({'r': r, 'xA_over_L': ((u+v)/np.sqrt(2)).tolist(),
                                    'xB_over_L': ((u-v)/np.sqrt(2)).tolist()})
(ROOT/'research/ch23-figure-data.json').write_text(json.dumps(figure_data, indent=2), encoding='utf-8')
REPORT['manuscript_sha256'] = hashlib.sha256((ROOT/'chapters/ch23.html').read_bytes()).hexdigest()
OUT.write_text(json.dumps(REPORT, indent=2), encoding='utf-8')
print(json.dumps({'matrix_checks': 'passed', 'gaussian_checks': 'passed',
                  'erfc1': REPORT['erfc1'], 'CHSH_spectrum': REPORT['CHSH_eigenvalues_exact'],
                  'figure_files': ['ch23-covariance.svg', 'ch23-bell.svg'],
                  'sha256': REPORT['manuscript_sha256']}, indent=2))
