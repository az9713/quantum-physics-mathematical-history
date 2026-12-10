"""Reproducible C16 quantitative figures and independent quadrature checks.

Dimensionless calculations: a=1 for the spherical step; b=1 for hydrogen.
No empirical data. Binary64 quadrature rtol/atol 2e-11; mpmath 60 digits.
"""
from pathlib import Path
import hashlib
import json
import platform
import sys
import numpy as np
import scipy
from scipy.integrate import quad
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import mpmath as mp

ROOT = Path(__file__).resolve().parents[1]
FIG = ROOT / 'figures'
mp.mp.dps = 60
plt.rcParams.update({
    'figure.facecolor': '#111820', 'axes.facecolor': '#111820',
    'text.color': '#e6edf3', 'axes.labelcolor': '#e6edf3',
    'xtick.color': '#c5d0dc', 'ytick.color': '#c5d0dc',
    'axes.edgecolor': '#8293a6', 'grid.color': '#425061',
    'font.size': 11, 'svg.fonttype': 'none', 'svg.hashsalt': 'ch16-equation-figures-v1',
})


def shape(x):
    x = np.asarray(x, dtype=float)
    out = np.empty_like(x)
    small = abs(x) < 0.03
    z = x[small] ** 2
    out[small] = 1/3 - z/30 + z*z/840 - z*z*z/45360
    y = x[~small]
    out[~small] = (np.sin(y) - y*np.cos(y)) / y**3
    return out.item() if out.ndim == 0 else out


def s_wave(K, g):
    z = complex(K*K - g)**0.5
    v = np.sin(z)/z if abs(z) > 1e-14 else 1
    vp = np.cos(z)
    S = np.exp(-2j*K)*(vp + 1j*K*v)/(vp - 1j*K*v)
    return S, (S - 1)/(2j*K)


def s_born(K, g):
    if K < 0.02:
        return -g*(1/3 - K*K/15 + 2*K**4/315 - K**6/2835)
    return -g*(1 - np.sin(2*K)/(2*K))/(2*K*K)


def qint(fun, lo, hi):
    return quad(fun, lo, hi, epsabs=2e-11, epsrel=2e-11, limit=250)[0]


def h_el(K):
    # Positive integral avoids subtractive cancellation near zero.
    return qint(lambda t: (1/(1+K*K*t) + 1/(1+K*K*t)**2)**2, 0, 1)


def h_exc(K, d=0.75):
    if K*K <= d:
        return 0.0
    K = mp.mpf(float(K))
    d = mp.mpf(d)
    c = mp.mpf(9)/4
    L = mp.sqrt(K*K-d)
    s0, s1 = (K-L)**2, (K+L)**2

    def H(y):
        return mp.log((y-1)/y)+sum(1/(j*y**j) for j in range(1, 5))
    return float(128/(c**5*K*K)*(H(1+s1/c)-H(1+s0/c)))


results = {'environment': {'python': sys.version, 'platform': platform.platform(),
                          'numpy': np.__version__, 'scipy': scipy.__version__,
                          'mpmath_dps': mp.mp.dps, 'matplotlib': matplotlib.__version__},
           'units': {'step': 'length a=1', 'hydrogen': 'length b=1; gamma squared=1; mu/mt=1'},
           'tolerances': {'quadrature_epsabs': 2e-11, 'quadrature_epsrel': 2e-11},
           'checks': {}}

# Check the step transform against its independently integrated radial formula.
errs = []
for x in (0, 0.001, 0.1, 1, 4, 10):
    val = qint(lambda r: r*r*np.sinc(x*r/np.pi), 0, 1)
    errs.append(abs(val-shape(x)))
results['checks']['ball_transform_max_absolute_error'] = max(errs)
assert max(errs) < 2e-12

# Optical theorem at second order: overlap convolution vs angular Born square.
optical = []
for K in (0.2, 1, 3):
    g = 0.6
    overlap = lambda s: np.pi*(4+s)*(2-s)**2/12
    lhs = g*g/(4*np.pi*K)*qint(lambda s: overlap(s)*np.sin(K*s)**2, 0, 2)
    sigma = 2*np.pi*g*g*qint(lambda t: shape(K*np.sqrt(2-2*t))**2, -1, 1)
    rhs = K*sigma/(4*np.pi)
    optical.append({'ka': K, 'Im_second_Born_forward_over_a': lhs,
                    'optical_rhs_over_a': rhs, 'difference': lhs-rhs})
    assert abs(lhs-rhs) < 2e-12
results['checks']['second_order_optical_theorem'] = optical

unitarity = []
bound_ratio = []
born_avg_errors = []
for K in np.geomspace(0.01, 10, 200):
    S, f = s_wave(K, 0.6)
    fb = s_born(K, 0.6)
    avg = -0.3*qint(lambda t: shape(K*np.sqrt(2-2*t)), -1, 1)
    unitarity.append(abs(abs(S)-1))
    born_avg_errors.append(abs(avg-fb))
    bound_ratio.append(abs(f-fb)/(0.6**2/(6*(1-0.6/2))))
assert max(unitarity) < 2e-13
assert max(born_avg_errors) < 2e-12
assert max(bound_ratio) < 1
results['checks'].update(s_wave_unitarity_max_error=max(unitarity),
                         s_wave_born_angular_average_max_error=max(born_avg_errors),
                         s_wave_error_to_proven_bound_max_ratio=max(bound_ratio),
                         scattering_length_g_point6=float(1-np.tanh(np.sqrt(.6))/np.sqrt(.6)))

hydrogen = []
for energy_ratio in (1.001, 1.2, 2, 10, 100):
    K = np.sqrt(.75*energy_ratio)
    L = np.sqrt(K*K-.75)
    # Direct angle integration, including the outgoing/incoming speed ratio.
    direct = 2*(L/K)*qint(lambda t: 128/((K*K+L*L-2*K*L*t)*
                                                (K*K+L*L-2*K*L*t+2.25)**5), -1, 1)
    closed = h_exc(K)
    hydrogen.append({'energy_over_gap': energy_ratio, 'sigma2_over_pi_b2_analytic': closed,
                     'direct_angle_integral': direct, 'relative_difference': abs(direct-closed)/closed})
    assert abs(direct-closed)/closed < 2e-9
results['checks']['hydrogen_total_analytic_vs_angular'] = hydrogen
threshold_checks = []
for excess in (1e-3, 1e-5, 1e-7):
    K = np.sqrt(.75*(1+excess))
    speed_ratio = np.sqrt((K*K-.75)/(K*K))
    threshold_checks.append({'energy_excess_fraction':excess,
                             'coefficient':h_exc(K)/speed_ratio})
assert abs(threshold_checks[-1]['coefficient']-2048/729) < 1e-5
results['checks']['hydrogen_threshold_limit'] = threshold_checks
high_checks = []
for K in (100, 1000):
    asymptotic = 128/(2.25**5*K*K)*(np.log(4*2.25*K*K/.75**2)-25/12)
    high_checks.append({'K':K,'sigma_exact_model':h_exc(K),
                        'sigma_asymptotic_model':asymptotic,
                        'absolute_difference':abs(h_exc(K)-asymptotic)})
assert high_checks[-1]['absolute_difference'] < 1e-10
results['checks']['hydrogen_high_energy_limit'] = high_checks
results['checks']['original_formula_comparison'] = {
    'source': 'Born Gottingen original p158eq41 printedPLUS rational term; p159eq43 inherits threshold. p159eq44 full expression compared in log(3K/d) convention; constant sign/value differs materially.',
    'eq41_divided_log_threshold': 9/4,
    'eq41_positive_rational_threshold':1575/1024,
    'eq41_printed_plus_bracket_threshold':3879/1024,
    'eq41_required_minus_bracket_threshold':729/1024,
    'eq41_printed_rounded_prefactor_times_plus':3.9464*3879/1024,
    'threshold_coefficient_recomputed_exact': '2048/729',
    'threshold_coefficient_recomputed': 2048/729,
    'threshold_coefficient_printed_eq43': 14.9,
    'high_energy_log_argument_convention':'log(3K/d_star)',
    'high_energy_log_coefficient_recomputed': 256/(2.25**5),
    'high_energy_log_coefficient_printed_eq44': 4.26*24/23,
    'high_energy_constant_recomputed': -256/(2.25**5)*25/24,
    'high_energy_constant_printed_eq44': 4.26,
    'high_energy_printed_expression':'4.26 * (1 - (24/23)*log(d_star/(3*K)))',
    'high_energy_recomputed_expression':'(256/c**5) * (log(3*K/d_star) - 25/24) + O(K**-2)',
    'status': 'author numerical/source discrepancy; requires independent reconstruction'}

# Render figures after checks establish the claimed effects.
theta = np.linspace(0, np.pi, 601)
fig, ax = plt.subplots(figsize=(8.4, 4.7), layout='constrained')
for K, color in zip((.2, 1, 3, 6), ('#69c9c2', '#f1c16e', '#bca3fa', '#ee8f9b')):
    ax.plot(theta*180/np.pi, shape(2*K*np.sin(theta/2))**2, label=f'ka = {K:g}', color=color)
ax.set(xlabel='Center-of-mass angle (degrees)', ylabel='Born differential cross section / (g²a²)',
       xlim=(0, 180), ylim=(0, .116))
ax.grid(alpha=.4)
ax.legend()
fig.savefig(FIG / 'ch16-ball.svg', metadata={'Date':None})
plt.close(fig)

fig, axes = plt.subplots(1, 2, figsize=(11, 4.5), layout='constrained')
g = np.linspace(0, 1.8, 301)
length = np.zeros_like(g)
length[1:] = 1-np.tanh(np.sqrt(g[1:]))/np.sqrt(g[1:])
axes[0].plot(g, length, color='#69c9c2', label='Exact zero-energy length')
axes[0].plot(g, g/3, '--', color='#f1c16e', label='First Born: g/3')
axes[0].set(xlabel='Repulsive step strength g', ylabel='Scattering length / a', xlim=(0, 1.8))
K = np.geomspace(.03, 10, 301)
err = [abs(s_wave(float(k), .6)[1]-s_born(float(k), .6)) for k in K]
axes[1].plot(K, err, color='#69c9c2', label='Exact s-wave minus Born average')
axes[1].axhline(.6**2/(6*.7), color='#f1c16e', linestyle='--', label='Proven uniform bound D/a')
axes[1].set(xscale='log', xlabel='Wave number ka', ylabel='Absolute amplitude error / a', ylim=(0, .095))
for ax in axes:
    ax.grid(alpha=.4)
    ax.legend(fontsize=9)
fig.savefig(FIG / 'ch16-low-energy.svg', metadata={'Date':None})
plt.close(fig)

fig, ax = plt.subplots(figsize=(8.4, 4.7), layout='constrained')
energies = np.geomspace(.03, 100, 401)
elastic = [h_el(np.sqrt(.75*e)) for e in energies]
excitation = [h_exc(np.sqrt(.75*e)) for e in energies]
ax.plot(energies, elastic, color='#69c9c2', label='Elastic first Born')
ax.plot(energies, excitation, color='#f1c16e', label='Sum of four n = 2 channels')
ax.axvline(1, color='#bca3fa', linestyle=':', label='Excitation threshold')
ax.set(xscale='log', xlabel='Incident kinetic energy / excitation gap',
       ylabel='Total cross section / (πb²)', xlim=(.03, 100), ylim=(0, 4.1))
ax.grid(alpha=.4)
ax.legend()
fig.savefig(FIG / 'ch16-hydrogen.svg', metadata={'Date':None})
plt.close(fig)

results['figures'] = []
for name in ('ball', 'low-energy', 'hydrogen'):
    path = FIG / f'ch16-{name}.svg'
    results['figures'].append({'path': str(path.relative_to(ROOT)),
                              'sha256': hashlib.sha256(path.read_bytes()).hexdigest()})
out = ROOT / 'code/ch16-results.json'
out.write_text(json.dumps(results, indent=2), encoding='utf-8')
print(json.dumps(results, indent=2))
