"""C32 quantitative figures; equations and finite models are explicit inputs."""
from pathlib import Path
import hashlib
import json
import platform
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA = {'author_only': True, 'units': 'hbar=kB=1; each panel declares its energy unit',
        'environment': {'python': platform.python_version(),
                        'numpy': np.__version__, 'matplotlib': matplotlib.__version__}}
plt.rcParams.update({'figure.facecolor': '#11161c', 'axes.facecolor': '#11161c',
    'text.color': '#e8edf3', 'axes.labelcolor': '#e8edf3', 'xtick.color': '#b0bdcb',
    'ytick.color': '#b0bdcb', 'axes.edgecolor': '#8296aa', 'font.size': 10,
    'svg.fonttype': 'none', 'savefig.facecolor': '#11161c'})
COLORS = ['#a9d8ef', '#dec48e', '#c9b3e8']


def finish(fig, axes, name):
    for ax in axes:
        ax.grid(alpha=.17)
    fig.savefig(ROOT/f'figures/ch32-{name}.svg', bbox_inches='tight', pad_inches=.18)
    fig.savefig(ROOT/f'figures/ch32-{name}.png', dpi=150, bbox_inches='tight', pad_inches=.18)
    plt.close(fig)


D, gamma, ed, eta = 1., .8, 0., .03
sigma = lambda e: gamma/np.pi*np.log(abs((e+D)/(e-D)))
denom = lambda e: e-ed-sigma(e)
eplus = brentq(denom, D+1e-12, D+10)
eminus = brentq(denom, -D-10, -D-1e-12)
weight = lambda e: 1/(1+gamma/np.pi*(1/(e-D)-1/(e+D)))
zp, zm = weight(eplus), weight(eminus)
dens = lambda e: gamma/(np.pi*((e-ed-sigma(e))**2+gamma**2))
inside = quad(dens, -D, D, epsabs=2e-12, epsrel=2e-12, limit=400)[0]
assert abs(inside+zp+zm-1) < 2e-10
print(json.dumps({'spectral_continuum_mass': inside,
                  'exterior_weights': [zm, zp], 'fixed_resolution_eta_over_D': eta}))
grid = np.linspace(-1.4, 1.4, 1801)
zz = grid+1j*eta
continuum = -np.imag(1/(zz-ed-gamma/np.pi*np.log((zz+D)/(zz-D))))/np.pi
fig, axes = plt.subplots(1, 2, figsize=(10, 4.6), constrained_layout=True)
finite = []
for count, color in zip([8, 64], COLORS):
    energies = -D+(np.arange(count)+.5)*2*D/count
    squares = np.full(count, gamma/np.pi*2*D/count)
    values = -np.imag(1/(zz-ed-np.sum(squares/(zz[:, None]-energies), axis=1)))/np.pi
    axes[0].plot(grid/D, D*values, color=color, label=f'N={count}')
    star = np.diag(np.r_[ed, energies])
    star[0, 1:] = star[1:, 0] = np.sqrt(squares)
    ev, vectors = np.linalg.eigh(star)
    weights = abs(vectors[0])**2
    assert abs(np.sum(weights)-1) < 2e-13
    assert abs(np.sum(weights*ev)-ed) < 2e-13
    finite.append({'N': count, 'energy_levels': ev.tolist(),
                   'weights': weights.tolist(), 'density_at_eta': values.tolist()})
    if count == 64:
        axes[1].step(np.r_[-1.4, ev, 1.4], np.r_[0, np.cumsum(weights), 1],
                     where='post', color=COLORS[1], label='Finite N=64')
axes[0].plot(grid/D, D*continuum, color=COLORS[2], linestyle='--', label='Continuum')
axes[0].set(xlabel='Energy E / D', ylabel='Resolved density D Aη(E)',
             title='Same resolution η / D = 0.03', xlim=(-1.4, 1.4))
axes[0].legend(frameon=False, loc='upper center', ncol=3, bbox_to_anchor=(.5, 1.24))
cdf_x = sorted(set(np.linspace(-1.4, 1.4, 401).tolist()+[eminus, eplus, -D, D]))
cdf_plot_x, cdf = [], []
for e in cdf_x:
    band = 0 if e <= -D else (inside if e >= D else quad(
        dens, -D, e, epsabs=3e-11, epsrel=3e-11, limit=250)[0])
    below = band+(zm if e > eminus else 0)+(zp if e > eplus else 0)
    cdf_plot_x.append(e)
    cdf.append(below)
    if e in [eminus, eplus]:
        cdf_plot_x.append(e)
        cdf.append(below+(zm if e == eminus else zp))
axes[1].plot(cdf_plot_x, cdf, color=COLORS[0], label='Continuum + two atoms')
axes[1].set(xlabel='Energy E / D', ylabel='Cumulative impurity weight',
             title='Zero-resolution probability measure', xlim=(-1.4, 1.4), ylim=(-.03, 1.03))
axes[1].legend(frameon=False, loc='lower right', fontsize=9)
finish(fig, axes, 'spectral')
DATA['spectral'] = {'D': D, 'Gamma': gamma, 'eps_d': ed, 'eta': eta,
    'energy_grid': grid.tolist(), 'continuum_at_eta': continuum.tolist(),
    'finite': finite, 'continuum_mass': inside, 'exterior_poles': [eminus, eplus],
    'exterior_weights': [zm, zp], 'cdf_x': cdf_plot_x, 'cdf': cdf}

ngrid = np.linspace(1e-5, 1-1e-5, 1001)
xc = ngrid-np.sin(2*np.pi*ngrid)/(2*np.pi)
yc = np.sin(np.pi*ngrid)**2
alpha = np.linspace(.2, 2.5, 501)
polarization = np.array([0. if a <= 1 else brentq(
    lambda m: 2*np.arctan(np.pi*a*m/2)/np.pi-m, 1e-8, 1) for a in alpha])
assert np.max(abs(polarization-2*np.arctan(np.pi*alpha*polarization/2)/np.pi)) < 3e-12
fig, axes = plt.subplots(1, 2, figsize=(10, 4.6), constrained_layout=True)
axes[0].fill_between(xc, 0, yc, color=COLORS[0], alpha=.13)
axes[0].plot(xc, yc, color=COLORS[0])
axes[0].text(.5, .24, 'Spin-unstable unpolarized HF', ha='center', fontsize=9)
axes[0].text(.5, 1.035, 'Linearly stable unpolarized HF', ha='center', fontsize=9)
axes[0].set(xlabel='−εd / U', ylabel='Width ratio π Γ / U',
             title='Self-consistency instability', xlim=(0, 1), ylim=(0, 1.12))
axes[1].plot(alpha, polarization, color=COLORS[1], label='Positive HF branch')
axes[1].plot(alpha, -polarization, color=COLORS[2], label='Negative HF branch')
axes[1].axhline(0, color=COLORS[0], linewidth=.8)
axes[1].set(xlabel='U / (π Γ)', ylabel='Impurity polarization m',
             title='Particle–hole symmetry', xlim=(.2, 2.5), ylim=(-1, 1))
axes[1].legend(frameon=False, loc='upper left', fontsize=9)
finish(fig, axes, 'hf')
DATA['HF'] = {'n': ngrid.tolist(), 'x_critical': xc.tolist(),
    'piGamma_over_U_critical': yc.tolist(), 'alpha': alpha.tolist(),
    'polarization_positive': polarization.tolist(),
    'scope': 'Unrestricted Hartree-Fock stationary branches and linear spin instability, not exact many-body phase diagram'}

ct = quad(lambda x: np.tanh(x)/x if x else 1, 0, 1, epsabs=2e-13)[0]
ct += quad(lambda x: (np.tanh(x)-1)/x, 1, np.inf, epsabs=2e-13)[0]
temperatures = np.geomspace(1e-6, 1, 401)
thermal_values = []
for temperature in temperatures:
    cutoff = 1/(2*temperature)
    value = (np.log(cutoff)+ct if cutoff > 20 else quad(
        lambda x: np.tanh(x)/x if x else 1, 0, cutoff, epsabs=2e-12)[0])
    thermal_values.append(value)
fig, axes = plt.subplots(1, 2, figsize=(10, 4.6), constrained_layout=True)
xx = np.log10(1/temperatures)
axes[0].plot(xx, thermal_values, color=COLORS[0], label='Thermal integral')
axes[0].plot(xx, np.log(1/temperatures)+ct-np.log(2), color=COLORS[1],
             linestyle='--', label='Controlled low-T asymptote')
axes[0].set(xlabel='log₁₀[D / (kBT)]', ylabel='Dimensionless kernel L',
             title='Finite thermal smoothing', xlim=(0, 6))
axes[0].legend(frameon=False, loc='upper left', fontsize=9)
flows = []
for g0, color in zip([.04, .07, .1], COLORS):
    ell = np.linspace(0, 1/g0-1/.2, 401)
    coupling = g0/(1-g0*ell)
    assert np.max(coupling) <= .2+1e-14
    axes[1].plot(ell, coupling, color=color, label=f'g₀={g0:g}')
    axes[1].plot(ell[-1], coupling[-1], 'o', color=color, markersize=4)
    flows.append({'g0': g0, 'ell': ell.tolist(), 'g': coupling.tolist()})
axes[1].axhline(.2, color='#a0a8b1', linestyle=':', linewidth=1)
axes[1].set(xlabel='Removed scale ℓ = ln(D₀ / D)', ylabel='Running g = ρ J',
             title='One-loop flow stopped at g = 0.2', xlim=(0, 20.5), ylim=(0, .23))
axes[1].legend(frameon=False, loc='upper center', bbox_to_anchor=(.5, 1.24), ncol=3)
finish(fig, axes, 'scaling')
DATA['scaling'] = {'temperature_over_D': temperatures.tolist(), 'L': thermal_values,
    'C_tanh': ct, 'asymptotic_branch_error_max': float(np.exp(-40)/20),
    'flows': flows, 'scope': 'Selected thermal kernel and retained one-loop ODE only; no trajectory through its formal pole'}

# Local Anderson exact spectrum versus SW; separate finite Kondo theorem test.
ratio = np.linspace(0, .15, 401)
jexact = (np.sqrt(1+64*ratio**2)-1)/4
j2 = 8*ratio**2
bound = 128*ratio**4
assert np.all(jexact <= j2+1e-14) and np.all(jexact >= j2-bound-1e-14)
fig, axes = plt.subplots(1, 2, figsize=(10, 4.6), constrained_layout=True)
axes[0].fill_between(ratio, j2-bound, j2, color=COLORS[1], alpha=.17,
                     label='Proved error interval')
axes[0].plot(ratio, jexact, color=COLORS[0], label='Exact singlet–triplet gap')
axes[0].plot(ratio, j2, color=COLORS[1], linestyle='--', label='Second-order exchange')
axes[0].set(xlabel='Hopping ratio v / U', ylabel='Gap / U',
             title='One-bath-orbital Anderson model', xlim=(0, .15), ylim=(0, .195))
axes[0].legend(frameon=False, loc='upper left', fontsize=8.5)

def annihilation(modes, j):
    a = np.zeros((2**modes, 2**modes))
    for bits in range(2**modes):
        if bits & (1 << j):
            a[bits ^ (1 << j), bits] = (-1)**((bits & ((1 << j)-1)).bit_count())
    return a

ff = [annihilation(4, j) for j in range(4)]
nn = [a.T@a for a in ff]
pauli = [np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1])]
bspin = [sum((ff[a].T*sig[a, b])@ff[b] for a in range(2) for b in range(2))/2
         for sig in pauli]
exchange = sum(np.kron(pauli[a]/2, bspin[a]) for a in range(3))
rest = np.kron(np.eye(2), .8*(nn[2]+nn[3]))
hop = np.kron(np.eye(2), .05*sum(ff[a].T@ff[2+a]+ff[2+a].T@ff[a] for a in range(2)))
singlet = np.kron(np.eye(2), nn[0]+nn[1]-2*nn[0]@nn[1])@(np.eye(32)/4-exchange)
js = np.linspace(.3, 4, 301)
weights, lower = [], []
for j in js:
    values, vectors = np.linalg.eigh(j*exchange+rest+hop)
    weights.append(float((vectors[:, 0].conj()@singlet@vectors[:, 0]).real))
    gap = min(3*j/4, .8)
    lower.append(1/(1+(.1/(gap-.1))**2))
assert np.min(np.array(weights)-lower) > -2e-12
axes[1].plot(js, weights, color=COLORS[0], label='Exact finite ground state')
axes[1].plot(js, lower, color=COLORS[2], linestyle='--', label='Proved lower bound')
axes[1].set(xlabel='Exchange J / E*', ylabel='Local singlet probability',
             title='Finite Kondo box: t/E*=0.05, ε₁/E*=0.8', xlim=(.3, 4), ylim=(.57, 1.015))
axes[1].legend(frameon=False, loc='lower right', fontsize=8.5)
finish(fig, axes, 'local')
DATA['local'] = {'v_over_U': ratio.tolist(), 'exact_gap_over_U': jexact.tolist(),
    'second_order_over_U': j2.tolist(), 'gap_error_upper_over_U': bound.tolist(),
    'Kondo_box_J_over_reference': js.tolist(), 'singlet_probability': weights,
    'proved_lower_bound': lower, 'Kondo_box_rest_energy': .8,
    'Kondo_box_hopping': .05, 'reference_energy_symbol': 'E*'}

(ROOT/'research/ch32-figure-data.json').write_text(json.dumps(DATA, indent=2), encoding='utf-8')
print(json.dumps({'figures': ['spectral', 'hf', 'scaling', 'local'],
                  'manuscript_sha256': hashlib.sha256((ROOT/'chapters/ch32.html').read_bytes()).hexdigest()}))
