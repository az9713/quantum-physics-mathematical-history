"""C39 quantitative model figures and bounded author checks; not proofs."""
from pathlib import Path
import hashlib
import json
import math
import platform
import sys

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import mpmath as mp
import numpy as np
import scipy
from scipy.integrate import quad
from scipy.special import eval_hermite, gammaln
from scipy.stats import gamma, poisson

B = Path(__file__).resolve().parents[1]
R = B / 'research'
F = B / 'figures'
mp.mp.dps = 70
checks = {}


def length(depth):
    return 1-mp.tan(depth)/depth


def kcot(x, depth):
    z = mp.sqrt(depth**2+x**2)
    az = mp.sin(z)/z
    bz = mp.cos(z)
    return (bz*mp.cos(x)+x*x*az*mp.sinc(x))/(az*mp.cos(x)-bz*mp.sinc(x))


def re_analytic(depth):
    a = length(depth)
    return 1-1/(depth*depth*a)-1/(3*a*a)


radial = []
for ds in ['0.6', '1.3', '1.45', '1.55', '1.8', '2.7', '3.4']:
    depth = mp.mpf(ds)
    a = length(depth)
    cre = re_analytic(depth)
    dre = mp.diff(lambda x: kcot(x, depth), 0, 2)
    c0 = (1-1/a)/mp.sin(depth)
    ire = 2*mp.quad(lambda r: (1-r/a)**2-(c0*mp.sin(depth*r))**2, [0, 1])
    radial.append({'depth': ds, 'a_over_R': str(a), 'effective_range_over_R': str(cre),
                   'derivative_error': float(abs(dre-cre)), 'integral_error': float(abs(ire-cre))})
checks['radial'] = radial
assert max(x['derivative_error'] for x in radial) < 1e-50
assert max(x['integral_error'] for x in radial) < 1e-50

loss = []
for A in [1, 2, 12, 56, 238]:
    alpha = ((A-1)/(A+1))**2
    xi = 1 if A == 1 else 1+alpha*math.log(alpha)/(1-alpha)
    qmean = (1+alpha)/2
    numerical = quad(lambda q: -math.log(q)/(1-alpha), alpha, 1, epsabs=1e-13)[0]
    cosine = quad(lambda c: (1+A*c)/math.sqrt(A*A+1+2*A*c)/2,
                  -1, 1, epsabs=1e-12)[0]
    loss.append({'A': A, 'alpha': alpha, 'xi': xi, 'mean_energy_ratio': qmean,
                 'mean_cosine': cosine, 'xi_quadrature_error': abs(numerical-xi),
                 'cosine_error': abs(cosine-2/(3*A))})
checks['loss'] = loss
assert max(x['xi_quadrature_error'] for x in loss) < 1e-11
assert max(x['cosine_error'] for x in loss) < 1e-11

form = []
for n in range(7):
    for ql in [.2, 1.1, 2.3]:
        # y=X/(sqrt(2)*ell), independent quadrature of normalized Hermite integral.
        pref = 1/(math.sqrt(2**n*math.factorial(n))*math.sqrt(math.pi))
        real = quad(lambda y: pref*eval_hermite(n, y)*math.exp(-y*y)*math.cos(math.sqrt(2)*ql*y),
                    -12, 12, epsabs=1e-12, limit=200)[0]
        imag = quad(lambda y: pref*eval_hermite(n, y)*math.exp(-y*y)*math.sin(math.sqrt(2)*ql*y),
                    -12, 12, epsabs=1e-12, limit=200)[0]
        expected = math.exp(-ql*ql/2)*(1j*ql)**n/math.sqrt(math.factorial(n))
        form.append(abs(complex(real, imag)-expected))
checks['oscillator_form_factor_max_error'] = max(form)
assert max(form) < 1e-11


def oscillator_sigma(x, n, order=256):
    if x <= n:
        return 0.0
    angles, weights = np.polynomial.legendre.leggauss(order)
    eta = 2*x-n-2*math.sqrt(x*(x-n))*angles
    mass = np.exp(-eta)*np.power(eta, n)/math.factorial(n)
    return 2*math.sqrt(1-n/x)*float(weights@mass)


osc = []
for x in [.01, .1, .4, .9, 1, 1.2, 2, 2.5, 3.5, 4]:
    vals = [oscillator_sigma(x, n) for n in range(5)]
    vals2 = [oscillator_sigma(x, n, 512) for n in range(5)]
    elastic = -math.expm1(-4*x)/x
    osc.append({'x': x, 'channel_coefficients_over_4pi_a2': vals, 'total': sum(vals),
                'elastic_formula_error': abs(vals[0]-elastic),
                'quadrature_doubling_error': max(abs(a-b) for a, b in zip(vals, vals2))})
checks['oscillator_cross_sections'] = osc
assert max(x['elastic_formula_error'] for x in osc) < 1e-11
assert max(x['quadrature_doubling_error'] for x in osc) < 1e-11

u = 10.0
nv = np.arange(0, 65)
prob = poisson.pmf(nv, u)
checks['hydrogen_poisson'] = {'u': u, 'probability_sum_0_to_64': float(prob.sum()),
    'mean_N': float(nv@prob), 'mean_threshold_count': float((nv+1)@prob)}
assert abs(prob.sum()-1) < 1e-12
assert abs(nv@prob-u) < 1e-11

plt.rcParams.update({'figure.facecolor': '#101821', 'axes.facecolor': '#101821',
    'axes.edgecolor': '#a7b6c6', 'text.color': '#e0e7ef', 'axes.labelcolor': '#e0e7ef',
    'xtick.color': '#c6d2df', 'ytick.color': '#c6d2df', 'grid.color': '#334354',
    'font.size': 12, 'axes.titlesize': 14, 'svg.fonttype': 'none', 'svg.hashsalt': 'C39'})
colors = ['#78d8e8', '#ffc56c', '#b7a1ff', '#e998b7', '#8bd4a1']
figures = []


def save(fig, stem, definition, inputs):
    svg = F/(stem+'.svg')
    png = R/(stem+'.png')
    fig.savefig(svg, bbox_inches='tight', metadata={'Date': None})
    fig.savefig(png, bbox_inches='tight', dpi=170)
    plt.close(fig)
    figures.append({'file': str(svg.relative_to(B)), 'png': str(png.relative_to(B)),
        'sha256': hashlib.sha256(svg.read_bytes()).hexdigest(), 'definition': definition,
        'inputs': inputs, 'units': 'explicit dimensionless variables in axes',
        'status': 'executed author quantitative construction; independent review pending'})


fig, ax = plt.subplots(1, 2, figsize=(12, 4.4), constrained_layout=True)
depths = np.linspace(.05, 3.05, 2200)
scattering = 1-np.tan(depths)/depths
scattering[np.abs(depths-math.pi/2) < .018] = np.nan
ax[0].plot(depths, scattering, color=colors[0])
ax[0].axvline(math.pi/2, color=colors[1], ls='--', label='Threshold resonance π/2')
ax[0].axhline(0, color='#a7b6c6', lw=.7)
ax[0].set(xlabel='Well depth parameter χ = R √(2μV₀) / ℏ', ylabel='Scattering length a / R',
          ylim=(-12, 12), title='An exterior length can exceed the force range')
ax[0].legend(fontsize=9, loc='lower left');ax[0].grid(alpha=.55)
d = mp.mpf('1.45');av = float(length(d));rv = float(re_analytic(d))
xx = np.linspace(.0001, 1.2, 501)
kv = np.array([float(kcot(mp.mpf(float(x)), d)) for x in xx])
exact = xx**2/(kv**2+xx**2)
contact = xx**2/((1/av)**2+xx**2)
effective = xx**2/((-1/av+rv*xx**2/2)**2+xx**2)
for values, label, color, style in [(exact, 'Exact finite well', colors[0], '-'),
    (contact, 'Scattering length, with −ik retained', colors[1], '--'),
    (effective, 'Effective range, with −ik retained', colors[2], ':')]:
    ax[1].plot(xx, values, label=label, color=color, ls=style, lw=2)
ax[1].set(xlabel='Relative wave number kR', ylabel='k² σ₀ / (4π)', ylim=(0, 1.03),
          title='One channel: χ = 1.45; unitarity bound = 1')
ax[1].legend(fontsize=8.7, loc='lower right');ax[1].grid(alpha=.55)
save(fig, 'ch39-scattering', 'Exact attractive spherical well of range R; a=R[1−tanχ/χ], matched K; contact and effective-range radial models.',
     {'depth_plot': [.05, 3.05, 2200], 'pole_exclusion': .018, 'amplitude_depth': 1.45,
      'kR': [.0001, 1.2, 501], 'a_over_R': av, 'effective_range_over_R': rv})

fig, ax = plt.subplots(1, 2, figsize=(12, 4.2), constrained_layout=True)
nv_plot = np.arange(27)
ax[0].bar(nv_plot, poisson.pmf(nv_plot, u), color=colors[0], width=.8)
ax[0].axvline(u, color=colors[1], ls='--', label='Mean N(u) = 10')
ax[0].set(xlabel='Completed collisions before lethargy u = 10', ylabel='Probability',
          title='Hydrogen: N(u) is exactly Poisson')
ax[0].legend(fontsize=10);ax[0].grid(axis='y', alpha=.55)
ss = np.linspace(0, 42, 1401)
for n, color in zip([5, 10, 20], colors):
    ax[1].plot(ss, gamma.pdf(ss, a=n), label=f'n = {n}; mean Sₙ = {n}', color=color)
ax[1].set(xlabel='Accumulated lethargy Sₙ = ln(E₀ / Eₙ)', ylabel='Density per unit lethargy',
          title='Energy remains distributed after a fixed count')
ax[1].legend(fontsize=9.5);ax[1].grid(alpha=.55)
save(fig, 'ch39-moderation', 'Exact independent equal-mass stationary-target isotropic model: Poisson count and gamma lethargy densities.',
     {'lethargy_threshold': 10, 'plotted_N': [0, 26], 'fixed_counts': [5, 10, 20],
      'lethargy_grid': [0, 42, 1401], 'mean_first_threshold_count': 11})

xx = np.linspace(.001, 4, 801)
channels = np.array([[oscillator_sigma(x, n, 96) for x in xx] for n in range(4)])
fig, ax = plt.subplots(figsize=(9, 4.8), constrained_layout=True)
for n, color in zip(range(4), colors):
    ax.plot(xx, channels[n], label=f'Excitation N = {n}', color=color, lw=1.7)
ax.plot(xx, channels.sum(axis=0), label='Sum of all open channels on this interval', color='#e5eaf2', lw=2.5)
ax.axhline(1, ls='--', color='#879aab', label='Free-proton low-energy coefficient')
ax.set(xlabel='Incident energy E / (ℏω)', ylabel='Born coefficient σ / (4πa²)',
       title='Anchored ground-state proton oscillator; b = 2a', ylim=(0, 4.15), xlim=(0, 4))
ax.legend(fontsize=9, loc='upper right');ax.grid(alpha=.55)
save(fig, 'ch39-bound-proton', 'Stationary first Born oscillator coefficients, not exact full scattering: angular integral of Eq39.23 with F=1, equal masses and ground-state target.',
     {'x': [.001, 4, 801], 'channels': [0, 1, 2, 3], 'angular_quadrature': 96,
      'threshold_at_4': 'N4 has zero flux exactly at x4; absent below4', 'scattering_length_relation': 'b=2a'})

out = {'chapter': 'C39', 'category': 'executed author support; not independent acceptance',
       'environment': {'python': sys.version, 'platform': platform.platform(), 'numpy': np.__version__,
                       'scipy': scipy.__version__, 'matplotlib': matplotlib.__version__, 'mpmath': mp.__version__},
       'precision': {'radial_digits': 70, 'quadrature': 'adaptive or Gauss-Legendre as listed', 'tolerance': 1e-11},
       'checks': checks, 'figures': figures}
(R/'ch39-computation-results.json').write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding='utf8')
print(json.dumps({'radial_cases': len(radial), 'form_factor_max_error': max(form),
    'oscillator_max_quad_error': max(x['quadrature_doubling_error'] for x in osc),
    'figures': [f['file'] for f in figures]}, indent=2))
