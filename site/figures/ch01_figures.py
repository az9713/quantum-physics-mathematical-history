"""Compute Chapter 1 figures and numerical checks; contains no chapter prose."""
from pathlib import Path
import json
import math
import sys

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np


def main():
    root = Path(__file__).resolve().parents[1]
    out = root / 'figures'
    out.mkdir(exist_ok=True)
    samples = []
    for x in (0.1, 1.0, 5.0, 10.0):
        ratio = x / math.expm1(x)
        samples.append({'x': x, 'U_over_kT': ratio,
                        'RJ_relative_error_percent': 100 * (1 / ratio - 1),
                        'Wien_relative_error_percent': -100 * math.exp(-x)})
    finite = []
    y = 2.0
    limit = (1 + y) * math.log1p(y) - y * math.log(y)
    for n in (10, 100, 1000, 10000):
        p = 2 * n
        exact = (math.lgamma(n + p) - math.lgamma(n) - math.lgamma(p + 1)) / n
        bound = (1 + math.log(n + p) + math.log(n) + math.log(p)
                 + math.log((n + p) / n)) / n
        assert abs(exact - limit) <= bound
        finite.append({'N': n, 'P': p, 'S_over_Nk': exact,
                       'limit_minus_finite': limit - exact, 'proved_bound': bound})
    observed = 64.5
    historical = {key: {'source_deflection': value,
                        'relative_residual_percent': 100 * (value - observed) / observed}
                  for key, value in [('Planck', 63.8), ('Wien', 96.0), ('Lummer-Jahnke', 65.5)]}
    metrics = {'runtime': sys.version, 'numpy': np.__version__,
               'matplotlib': matplotlib.__version__, 'dimensionless_samples': samples,
               'entropy_limit_y2': limit, 'finite_entropy': finite,
               'RK_table_II_500C': {'observed_interpolated_deflection': observed,
                                   'comparisons': historical},
               'source_note': 'Rubens-Kurlbaum 1901 Table II p.348; normalized detector deflections, not absolute energy densities.'}
    (root / 'code').mkdir(exist_ok=True)
    (root / 'code/ch01-results.json').write_text(json.dumps(metrics, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(metrics, indent=2))

    tuples = [(a, b, 4 - a - b) for a in range(5) for b in range(5 - a)]
    assert len(tuples) == math.comb(6, 4) == 15
    assert len(set(tuples)) == 15 and all(sum(t) == 4 for t in tuples)
    pieces = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 490" role="img" aria-labelledby="count-title count-desc">',
              '<title id="count-title">All fifteen energy complexions for three labeled resonators and four elements</title>',
              '<desc id="count-desc">Each ordered triple is encoded by four identical dots and two separators. Empty groups are allowed.</desc>',
              '<rect width="900" height="490" fill="#151d26"/>']
    for i, triple in enumerate(tuples):
        x0, y0 = 14 + (i % 3) * 296, 12 + (i // 3) * 94
        pieces.append(f'<rect x="{x0}" y="{y0}" width="280" height="81" rx="5" fill="#202c38" stroke="#496174"/>')
        pieces.append(f'<text x="{x0 + 16}" y="{y0 + 26}" fill="#dce7f0" font-family="Georgia,serif" font-size="18">{triple}</text>')
        symbols = []
        for j, count in enumerate(triple):
            symbols.extend(['dot'] * count)
            if j < 2:
                symbols.append('bar')
        assert len(symbols) == 6
        for j, kind in enumerate(symbols):
            px = x0 + 25 + 33 * j
            if kind == 'dot':
                pieces.append(f'<circle cx="{px}" cy="{y0+55}" r="5" fill="#e5c58c"/>')
            else:
                pieces.append(f'<line x1="{px}" y1="{y0+42}" x2="{px}" y2="{y0+68}" stroke="#a8d8ee" stroke-width="2"/>')
    pieces.append('</svg>')
    (out / 'ch01-complexions.svg').write_text('\n'.join(pieces), encoding='utf-8')

    plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 11,
                         'svg.fonttype': 'none', 'text.color': '#e7edf3',
                         'axes.labelcolor': '#e7edf3', 'xtick.color': '#becbd7',
                         'ytick.color': '#becbd7', 'axes.edgecolor': '#677a8b'})
    x = np.linspace(0.035, 12.0, 1800)
    planck = x**3 / np.expm1(x)
    wien = x**3 * np.exp(-x)
    rayleigh = x**2
    assert np.all(planck > wien) and np.all(rayleigh > planck)
    fig, axes = plt.subplots(1, 2, figsize=(11.4, 4.5), facecolor='#151d26', layout='constrained')
    for ax in axes:
        ax.set_facecolor('#151d26')
        ax.grid(alpha=0.16)
    axes[0].plot(x, planck, color='#a8d8ee', lw=2, label='Planck: x³/(exp(x) − 1)')
    axes[0].plot(x, wien, color='#e5c58c', lw=1.8, ls='--', label='Wien limit: x³ exp(−x)')
    axes[0].plot(x, rayleigh, color='#d89aa0', lw=1.6, ls=':', label='Equipartition: x²')
    axes[0].set_yscale('log')
    axes[0].set(xlabel='x = hν/(kBT)', ylabel='Dimensionless spectral density', xlim=(0, 12), ylim=(1e-3, 180))
    legend = axes[0].legend(loc='upper left', fontsize=9, facecolor='#202c38', edgecolor='#496174')
    for text in legend.get_texts():
        text.set_color('#e7edf3')
    axes[1].plot(x, x / np.expm1(x), color='#a8d8ee', lw=2)
    axes[1].axhline(1, color='#e5c58c', ls='--', lw=1)
    axes[1].set(xlabel='x = hν/(kBT)', ylabel='Thermal energy / kBT', xlim=(0, 12), ylim=(0, 1.06))
    for sx in (0.1, 1, 5, 10):
        axes[1].plot(sx, sx / math.expm1(sx), 'o', color='#e5c58c', ms=4)
    fig.savefig(out / 'ch01-spectrum.svg', facecolor=fig.get_facecolor())
    fig.savefig(out / 'ch01-spectrum.png', dpi=160, facecolor=fig.get_facecolor())
    plt.close(fig)


if __name__ == '__main__':
    main()
