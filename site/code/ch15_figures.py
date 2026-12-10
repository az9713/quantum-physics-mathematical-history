"""Computed scientific figures; equations and exact strengths in ch15_compute.py."""
from pathlib import Path
import json
import numpy as np
import sympy as s
from scipy.integrate import quad
from scipy.special import eval_genlaguerre, factorial
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
plt.rcParams.update({'figure.facecolor': '#11161c', 'axes.facecolor': '#11161c',
                     'text.color': '#e8edf3', 'axes.labelcolor': '#e8edf3',
                     'xtick.color': '#b0bdcb', 'ytick.color': '#b0bdcb',
                     'axes.edgecolor': '#8296aa', 'font.size': 12,
                     'svg.fonttype': 'none', 'savefig.facecolor': '#11161c'})


def radial(n, ell, radius):
    rho = 2 * radius / n
    norm = (2 / n)**1.5 * np.sqrt(
        factorial(n - ell - 1) / (2 * n * factorial(n + ell)))
    return norm * np.exp(-rho / 2) * rho**ell * eval_genlaguerre(
        n - ell - 1, 2 * ell + 1, rho)


fig, ax = plt.subplots(figsize=(9, 4.8), constrained_layout=True)
radius = np.linspace(0, 20, 2001)
records = []
for n, ell, name, color in [(1, 0, '1s', '#a9d8ef'),
                           (2, 0, '2s', '#dec48e'),
                           (2, 1, '2p', '#c9b3e8')]:
    density = radius**2 * radial(n, ell, radius)**2
    total, error = quad(lambda r: r**2 * radial(n, ell, r)**2, 0, np.inf)
    tail, tail_error = quad(lambda r: r**2 * radial(n, ell, r)**2, 20, np.inf)
    assert abs(total - 1) < 2e-12
    ax.plot(radius, density, label=name, color=color, linewidth=2)
    records.append({'n': n, 'ell': ell, 'quadrature_norm': total,
                    'quadrature_error_estimate': error,
                    'tail_beyond_20a': tail, 'tail_error_estimate': tail_error})
ax.set(xlabel='Radius r / a', ylabel='Radial density a r² |R|²', xlim=(0, 20))
ax.set_title('Bound Coulomb waves: 2s and 2p share an energy')
ax.grid(alpha=.15)
ax.legend(frameon=False)
fig.savefig(ROOT / 'figures/ch15-radial.svg')
fig.savefig(ROOT / 'figures/ch15-radial.png', dpi=150)
plt.close(fig)

data = json.loads((ROOT / 'research/ch15-computation-results.json').read_text())
rows = data['balmer']['3']['resolved']
groups = {}
for row in rows:
    key = ('pi' if row['q'] == 0 else 'sigma', row['shift'])
    groups[key] = groups.get(key, s.S.Zero) + s.sympify(row['strength'])
unit = groups[('pi', 2)] / 729
fig, axes = plt.subplots(2, 1, figsize=(9, 6), sharex=True, sharey=True,
                          constrained_layout=True)
for ax, pol, title, color in zip(axes, ['pi', 'sigma'],
                                ['Parallel dipole π (q=0)', 'Transverse dipole σ (q=±1 summed)'],
                                ['#a9d8ef', '#dec48e']):
    x = sorted(k for p, k in groups if p == pol)
    y = [float(groups[(pol, k)] / unit) for k in x]
    ax.vlines(x, 0, y, color=color, linewidth=2)
    ax.plot(x, y, 'o', color=color, markersize=4)
    ax.set_title(title, loc='left')
    ax.set(ylabel='Strength / u', ylim=(0, 12000), xlim=(-9, 9))
    ax.grid(alpha=.15)
axes[-1].set_xlabel('Signed shift Δ in units 3 e F a / (2 h)')
axes[-1].set_xticks(range(-8, 9, 2))
fig.suptitle('u = (11943936/6103515625) a² per unit upper-state weight', fontsize=11)
fig.savefig(ROOT / 'figures/ch15-stark.svg')
fig.savefig(ROOT / 'figures/ch15-stark.png', dpi=150)
plt.close(fig)
(ROOT / 'research/ch15-figure-data.json').write_text(
    json.dumps({'radial': records, 'radial_grid': [0, 20, 2001],
                'stark': {'upper_n': 3, 'lower_n': 2,
                          'equal_upper_populations': True,
                          'population_convention': 'Unit incoherent weight per upper substate; divide by 9 for normalized n=3 mixture',
                          'common_unit': str(unit),
                          'axis_positions': sorted(set(k for p, k in groups))}},
               indent=2), encoding='utf-8')
print(json.dumps(records, indent=2))
