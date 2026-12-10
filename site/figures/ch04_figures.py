"""Compute C04 teaching-model figures and checks, not historical measurements."""
from pathlib import Path
import json
import math

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np


def relative_entropy(q, stationary):
    return q * np.log(q / stationary) + (1 - q) * np.log((1 - q) / (1 - stationary))


def main():
    root = Path(__file__).resolve().parents[1]
    (root / 'code').mkdir(exist_ok=True)
    x, g1, g2, a21 = 1.0, 1.0, 3.0, 1.0
    occupation = 1 / math.expm1(x)
    up = (g2 / g1) * a21 * occupation
    down = a21 * (1 + occupation)
    kappa = up + down
    stationary = up / kappa
    expected = g2 * math.exp(-x) / (g1 + g2 * math.exp(-x))
    assert math.isclose(stationary, expected, rel_tol=2e-15)
    assert stationary > 0.5
    assert stationary / g2 < (1 - stationary) / g1
    tau = np.linspace(0, 6, 801)
    histories = {}
    for initial in (0.05, 0.95):
        q = stationary + (initial - stationary) * np.exp(-tau)
        entropy = relative_entropy(q, stationary)
        assert np.all(np.diff(entropy) <= 1e-12)
        histories[str(initial)] = {'q_at_tau1': stationary + (initial - stationary) / math.e,
                                  'D_initial': float(entropy[0]), 'D_tau6': float(entropy[-1])}
    thermal_rows = []
    for xx in (0.1, 1, 5, 10):
        e = math.exp(-xx)
        thermal_rows.append({'x': xx, 'stimulated_fraction_of_downward_events': e,
                             'spontaneous_fraction': 1 - e,
                             'zero_spontaneous_recoil_temperature_ratio': (1 + e) / 2})
    recoil_rows = []
    for delta in (0.0001, 0.01, 0.1):
        emission_ratio = 1 - delta / 2
        absorption_ratio = 1 + delta / (2 * (1 - delta))
        assert math.isclose(2 * emission_ratio, 2 - delta, rel_tol=1e-15)
        recoil_rows.append({'gap_over_upper_rest_energy': delta,
                            'emission_energy_over_gap': emission_ratio,
                            'absorption_energy_over_gap': absorption_ratio})
    result = {'model_parameters': {'x': x, 'g_lower': g1, 'g_upper': g2, 'A21_time_unit': a21},
              'nbar': occupation, 'up_rate_over_A': up, 'down_rate_over_A': down,
              'relaxation_rate_over_A': kappa, 'stationary_upper_fraction': stationary,
              'stationary_upper_per_substate': stationary / g2,
              'stationary_lower_per_substate': (1 - stationary) / g1,
              'histories': histories, 'recoil_thermal_comparison': thermal_rows,
              'exact_kinematic_recoil': recoil_rows,
              'status': 'Computed dimensionless teaching models; not measured historical data.'}
    (root / 'code/ch04-results.json').write_text(json.dumps(result, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(result, indent=2))
    plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 11, 'svg.fonttype': 'none',
                         'text.color': '#e7edf3', 'axes.labelcolor': '#e7edf3',
                         'xtick.color': '#becbd7', 'ytick.color': '#becbd7', 'axes.edgecolor': '#61778b'})
    fig, axes = plt.subplots(1, 2, figsize=(11.4, 4.6), facecolor='#151d26', layout='constrained')
    for ax in axes:
        ax.set_facecolor('#151d26'); ax.grid(alpha=0.15)
    for initial, color in ((0.05, '#a8d8ee'), (0.95, '#e5c58c')):
        q = stationary + (initial - stationary) * np.exp(-tau)
        axes[0].plot(tau, q, color=color, label=f'initial upper fraction {initial}')
        axes[1].semilogy(tau, relative_entropy(q, stationary), color=color)
    axes[0].axhline(stationary, color='#d69ca5', ls='--', lw=1)
    axes[0].set(xlabel='dimensionless time τ = κt', ylabel='Upper-level population fraction', ylim=(0, 1))
    axes[1].set(xlabel='dimensionless time τ = κt', ylabel='Relative entropy D(p || π)')
    legend = axes[0].legend(fontsize=9, facecolor='#202c38', edgecolor='#496174')
    for label in legend.get_texts(): label.set_color('#e7edf3')
    fig.savefig(root / 'figures/ch04-populations.svg', facecolor=fig.get_facecolor())
    fig.savefig(root / 'figures/ch04-populations.png', dpi=160, facecolor=fig.get_facecolor())
    plt.close(fig)
    xx = np.linspace(0.001, 10, 900)
    fig, ax = plt.subplots(figsize=(8.8, 4.5), facecolor='#151d26', layout='constrained')
    ax.set_facecolor('#151d26');ax.grid(alpha=0.15)
    ax.plot(xx, np.ones_like(xx), color='#a8d8ee', label='directed spontaneous recoil: correct bath temperature')
    ax.plot(xx, (1 + np.exp(-xx)) / 2, color='#e5c58c', label='hypothetical zero spontaneous recoil')
    ax.set(xlabel='x = hν/(kBT)', ylabel='Predicted momentum temperature / bath temperature', ylim=(0.45, 1.07), xlim=(0, 10))
    legend = ax.legend(fontsize=9, facecolor='#202c38', edgecolor='#496174', loc='lower right')
    for label in legend.get_texts():label.set_color('#e7edf3')
    fig.savefig(root / 'figures/ch04-recoil-balance.svg', facecolor=fig.get_facecolor())
    fig.savefig(root / 'figures/ch04-recoil-balance.png', dpi=160, facecolor=fig.get_facecolor())
    plt.close(fig)


if __name__ == '__main__':
    main()
