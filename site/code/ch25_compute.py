"""Reproduce C25 dimensionless harmonic and trap-model figures and checks."""
from pathlib import Path
import json
import platform
import numpy as np
import scipy
from scipy.integrate import quad, cumulative_trapezoid
from scipy.optimize import brentq
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
plt.rcParams.update({'figure.facecolor': '#111923', 'axes.facecolor': '#111923',
                     'text.color': '#e4edf5', 'axes.labelcolor': '#e4edf5',
                     'xtick.color': '#b9cad7', 'ytick.color': '#b9cad7',
                     'axes.edgecolor': '#8295a4', 'font.size': 11,
                     'svg.fonttype': 'none', 'svg.hashsalt': 'ch25',
                     'savefig.bbox': 'tight', 'savefig.pad_inches': .18,
                     'savefig.facecolor': '#111923'})
m1, m2, spring = 1., 4., 1.
q = np.linspace(-np.pi, np.pi, 1001)
s = spring * (1/m1 + 1/m2)
disc = np.sqrt(s*s - 4*spring**2/(m1*m2)*np.sin(q/2)**2)
wm, wp = np.sqrt(s-disc), np.sqrt(s+disc)
fig, ax = plt.subplots(figsize=(8, 4.4), layout='constrained')
ax.plot(q/np.pi, wm, color='#61d5c6', label='acoustic')
ax.plot(q/np.pi, wp, color='#f2b76c', label='optical')
ax.set(xlabel=r'$qa/\pi$', ylabel=r'$\omega/\sqrt{\kappa/m_A}$',
       title='Alternating masses: $m_B/m_A=4$')
ax.legend(facecolor='#111923', labelcolor='#e4edf5')
ax.grid(alpha=.2)
fig.savefig(ROOT/'figures/ch25-diatomic.svg', metadata={'Date': None})
fig.savefig(ROOT/'research/ch25-diatomic-preview.png', dpi=150)
plt.close(fig)
max_res, max_orth = 0., 0.
for k in q[::7]:
    d = np.array([[2/m1, -(1+np.exp(-1j*k))/np.sqrt(m1*m2)],
                  [-(1+np.exp(1j*k))/np.sqrt(m1*m2), 2/m2]])
    vals, vecs = np.linalg.eigh(d)
    max_res = max(max_res, float(np.linalg.norm(d@vecs-vecs*vals)))
    max_orth = max(max_orth, float(np.linalg.norm(vecs.conj()[email omitted](2))))
def heat(x):
    a = np.exp(-x)
    return x*x*a/(-np.expm1(-x))**2 if x else 1.
thermal_integral = quad(lambda x: x**4*np.exp(-x)/(-np.expm1(-x))**2,
                        0., 100., epsabs=1e-10)[0]
theta = np.geomspace(.02, 12., 100)
cv = np.array([quad(lambda k: heat(np.sqrt(max(0., s-np.sqrt(s*s-
    4/(m1*m2)*np.sin(k/2)**2)))/t)+heat(np.sqrt(s+np.sqrt(s*s-
    4/(m1*m2)*np.sin(k/2)**2))/t), 0., np.pi, epsabs=1e-9)[0]/np.pi
    for t in theta])
fig, ax = plt.subplots(figsize=(8, 4.4), layout='constrained')
ax.semilogx(theta, cv, color='#61d5c6')
ax.axhline(2., color='#f2b76c', linestyle='--', label='two modes per cell')
ax.set(xlabel=r'$k_BT/(\hbar\sqrt{\kappa/m_A})$',
       ylabel=r'$C_V/(N k_B)$', title='One-dimensional diatomic model')
ax.legend(facecolor='#111923', labelcolor='#e4edf5'); ax.grid(alpha=.2)
fig.savefig(ROOT/'figures/ch25-capacity.svg', metadata={'Date': None}); plt.close(fig)
# Trap example: E/k_B = 5000 K, attempt rate 1e8 s^-1, heating 1 K/s.
activation, attempt, rate, start = 5000., 1e8, 1., 100.
tp = brentq(lambda t: attempt*np.exp(-activation/t)-rate*activation/t**2,
            100., 600., xtol=1e-11)
temp = np.linspace(100., 600., 10001)
escape = attempt*np.exp(-activation/temp)
survival = np.exp(-cumulative_trapezoid(escape/rate, temp, initial=0.))
intensity = escape*survival
fig, ax = plt.subplots(figsize=(8, 4.4), layout='constrained')
ax.plot(temp, intensity, color='#f2b76c')
ax.axvline(tp, color='#61d5c6', linestyle='--', label=f'peak {tp:.6f} K')
ax.set(xlabel='temperature (K)', ylabel=r'$I/(\eta n_0)$ (s$^{-1}$)',
       title='Modern first-order trap reconstruction; illustrative parameters')
ax.legend(facecolor='#111923', labelcolor='#e4edf5'); ax.grid(alpha=.2)
fig.savefig(ROOT/'figures/ch25-trap.svg', metadata={'Date': None})
fig.savefig(ROOT/'research/ch25-trap-preview.png', dpi=150); plt.close(fig)
result = {'python': platform.python_version(), 'numpy': np.__version__,
          'scipy': scipy.__version__, 'matplotlib': matplotlib.__version__,
          'precision': 'IEEE754 float64/complex128',
          'quadrature': {'thermal_interval': [0, 100], 'thermal_epsabs': 1e-10,
                         'capacity_epsabs': 1e-9, 'trap_grid_points': 10001,
                         'trap_interval_K': [100, 600], 'trap_root_xtol_K': 1e-11},
          'units': 'harmonic plots use a=kappa=m_A=hbar=k_B=1; trap uses K,s',
          'masses': [m1, m2], 'max_eigen_residual': max_res,
          'max_orthogonality_error': max_orth,
          'edge_frequencies': [float(wm[-1]), float(wp[-1])],
          'optical_center_frequency': float(wp[500]),
          'thermal_integral_numeric': thermal_integral,
          'thermal_integral_exact': float(4*np.pi**4/15),
          'high_temperature_cv_at_12': float(cv[-1]),
          'trap_parameters': {'E_over_kB_K': activation, 's_per_s': attempt,
                              'heating_K_per_s': rate, 'T0_K': start},
          'trap_peak_K': tp,
          'trap_integrated_emission': float(np.trapezoid(intensity, temp))}
assert max_res < 1e-12 and max_orth < 1e-12
assert abs(thermal_integral-4*np.pi**4/15) < 1e-9
assert abs(np.trapezoid(intensity, temp)-1) < 1e-4
(ROOT/'code/ch25-results.json').write_text(json.dumps(result, indent=2), encoding='utf-8')
print(json.dumps(result, indent=2))
