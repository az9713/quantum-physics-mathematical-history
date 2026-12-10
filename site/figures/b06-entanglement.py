"""Compute the exact two-state example and check independent matrix formulas."""
from pathlib import Path
import csv
import hashlib
import json
import platform

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

B = Path(__file__).resolve().parents[1]
theta = np.linspace(0.0, np.pi / 2.0, 321)
rows = []
errors = []
for t in theta:
    psi = np.array([np.cos(t), 0.0, 0.0, np.sin(t)])
    rho = np.outer(psi, psi)
    reduced = np.trace(rho.reshape(2, 2, 2, 2), axis1=1, axis2=3)
    partial_transpose = rho.reshape(2, 2, 2, 2).transpose(0, 3, 2, 1)
    minimum = np.linalg.eigvalsh(partial_transpose.reshape(4, 4))[0]
    purity = np.trace(reduced @ reduced)
    expected = 1.0 - 0.5 * np.sin(2.0 * t) ** 2
    errors.extend([abs(purity - expected), abs(minimum + np.cos(t) * np.sin(t))])
    rows.append([float(t), float(purity), float(minimum)])
assert max(errors) < 2e-15

csv_path = B / 'figures/b06-entanglement.csv'
with csv_path.open('w', newline='', encoding='utf-8') as stream:
    writer = csv.writer(stream)
    writer.writerow(['theta_radians', 'marginal_purity', 'minimum_partial_transpose_eigenvalue'])
    writer.writerows(rows)

plt.rcParams.update({'font.size': 11, 'svg.fonttype': 'none'})
fig, axes = plt.subplots(1, 2, figsize=(9.5, 3.6), constrained_layout=True)
for ax in axes:
    ax.set_xlim(0, np.pi / 2)
    ax.set_xticks([0, np.pi / 4, np.pi / 2], ['0', 'π/4', 'π/2'])
    ax.set_xlabel('θ (radians)')
    ax.grid(alpha=0.25)
    ax.set_facecolor('#f7f7f3')
axes[0].plot(theta, np.ones_like(theta), color='#2c7770', label='Global purity')
axes[0].plot(theta, np.array(rows)[:, 1], color='#914d24', label='Marginal purity')
axes[0].set_ylim(0.42, 1.08)
axes[0].set_ylabel('tr(ρ²), dimensionless')
axes[0].legend(loc='lower left', frameon=False)
axes[0].set_title('A pure pair can have mixed members')
axes[1].plot(theta, np.array(rows)[:, 2], color='#5b5098')
axes[1].axhline(0.0, color='#333333', linewidth=0.8)
axes[1].set_ylim(-0.55, 0.06)
axes[1].set_ylabel('Smallest eigenvalue of partial transpose')
axes[1].set_title('Negative values witness entanglement')
svg = B / 'figures/b06-entanglement.svg'
fig.savefig(svg, facecolor='#ffffff')
plt.close(fig)

# Independently vectorize the channel and verify Choi factor ordering.
channel_results = []
for gamma in [0.0, 0.1, 0.5, 1.0]:
    kraus = [np.diag([1.0, np.sqrt(1.0 - gamma)]),
             np.array([[0.0, np.sqrt(gamma)], [0.0, 0.0]])]
    choi = np.zeros((4, 4))
    for i in range(2):
        for j in range(2):
            unit = np.zeros((2, 2))
            unit[i, j] = 1.0
            phi = sum(k @ unit @ k.T for k in kraus)
            choi += np.kron(unit, phi)
    expected_eigenvalues = sorted([0.0, 0.0, gamma, 2.0 - gamma])
    assert np.allclose(np.linalg.eigvalsh(choi), expected_eigenvalues, atol=1e-14)
    assert np.allclose(np.trace(choi.reshape(2, 2, 2, 2), axis1=1, axis2=3), np.eye(2))
    channel_results.append({'gamma': gamma, 'choi_eigenvalues': np.linalg.eigvalsh(choi).tolist()})

result = {
    'purpose': 'Finite numerical checks supplement, rather than prove, the analytic formulas.',
    'python': platform.python_version(),
    'numpy': np.__version__,
    'matplotlib': matplotlib.__version__,
    'samples': len(rows),
    'max_absolute_matrix_formula_residual': max(errors),
    'midpoint': rows[160],
    'channel_checks': channel_results,
    'svg_sha256': hashlib.sha256(svg.read_bytes()).hexdigest(),
    'csv_sha256': hashlib.sha256(csv_path.read_bytes()).hexdigest(),
}
(B / 'research/b06-computation.json').write_text(json.dumps(result, indent=2) + '\n', encoding='utf-8')
print(json.dumps(result, indent=2))
