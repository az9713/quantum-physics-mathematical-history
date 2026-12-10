"""Reproduce C20 checks and figures. SI symbols; dimensionless test units M=c=hbar=1."""
from pathlib import Path
import hashlib
import json
import platform
import sys
import numpy as np
import scipy
from scipy.integrate import quad
from scipy.special import eval_genlaguerre, eval_hermite, gammaln, sph_harm_y
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

BOOK = Path(__file__).resolve().parents[1]
OUT = BOOK / 'code' / 'ch20-results.json'
FIG = BOOK / 'figures'
sigma = [np.array([[0, 1], [1, 0]], complex),
         np.array([[0, -1j], [1j, 0]], complex),
         np.diag([1, -1]).astype(complex)]
z = np.zeros((2, 2), complex)
i2 = np.eye(2)
i4 = np.eye(4)
alpha = [np.block([[z, s], [s, z]]) for s in sigma]
beta = np.diag([1, 1, -1, -1]).astype(complex)
gamma = [beta] + [beta @ a for a in alpha]
eta = [1, -1, -1, -1]
results = {'environment': {'python': sys.version, 'platform': platform.platform(),
                           'numpy': np.__version__, 'scipy': scipy.__version__,
                           'matplotlib': matplotlib.__version__},
           'units': 'Dimensionless M=m=c=hbar=1, unless figure axes specify ratios',
           'tolerances': {'matrix_atol': 1e-12, 'quad_epsabs': 2e-10,
                          'radial_relative_residual': 1e-9}}

cliff = max(np.max(np.abs(gamma[u] @ gamma[v] + gamma[v] @ gamma[u]
                         - (2 * eta[u] * i4 if u == v else 0)))
            for u in range(4) for v in range(4))
results['clifford_max_error'] = float(cliff)
assert cliff < 1e-12
bc = 1j * gamma[2]
results['charge_conjugation_max_error'] = float(max(
    np.max(np.abs(bc @ g.conj() @ np.linalg.inv(bc) + g)) for g in gamma))

# Literal Bose matrices, collection P227, in the source's order.
ps = [np.array(x, float) for x in [
    [[0, 0, 0, -1], [0, 0, -1, 0], [0, 1, 0, 0], [1, 0, 0, 0]],
    [[0, 0, 1, 0], [0, 0, 0, -1], [-1, 0, 0, 0], [0, 1, 0, 0]],
    [[0, -1, 0, 0], [1, 0, 0, 0], [0, 0, 0, -1], [0, 0, 1, 0]]]]
qs = [np.array(x, float) for x in [
    [[0, 0, 0, 1], [0, 0, -1, 0], [0, 1, 0, 0], [-1, 0, 0, 0]],
    [[0, 0, 1, 0], [0, 0, 0, 1], [-1, 0, 0, 0], [0, -1, 0, 0]],
    [[0, -1, 0, 0], [1, 0, 0, 0], [0, 0, 0, 1], [0, 0, -1, 0]]]]
table_error = 0
for group in [ps, qs]:
    for a in range(3):
        for b in range(3):
            expected = -i4 if a == b else (
                group[3-a-b] if (a, b) in [(0, 1), (1, 2), (2, 0)]
                else -group[3-a-b])
            table_error = max(table_error, float(np.max(
                np.abs(group[a] @ group[b] - expected))))
cross_error = max(float(np.max(np.abs(p @ q - q @ p))) for p in ps for q in qs)
results['bose1939_tables'] = {'within_error': table_error, 'cross_error': cross_error,
                             'identity_counterexample_trace': 4,
                             'minus_identity_counterexample_trace': -4}
assert table_error == cross_error == 0

spinchecks = []
for p in [np.zeros(3), np.array([.2, -.4, .7]), np.array([2., 3., -1.])]:
    ep = np.sqrt(1 + p @ p)
    h = beta + sum(alpha[k] * p[k] for k in range(3))
    k = sum(sigma[j] * p[j] for j in range(3)) / (ep + 1)
    n = np.sqrt((ep + 1) / (2 * ep))
    u = n * np.vstack([i2, k])
    w = n * np.vstack([-k, i2])
    checks = [np.linalg.norm(h @ u - ep * u), np.linalg.norm(h @ w + ep * w),
              np.linalg.norm(u.conj().T @ u - i2),
              np.linalg.norm(w.conj().T @ w - i2), np.linalg.norm(u.conj().T @ w),
              np.linalg.norm(u @ u.conj().T - (i4 + h / ep) / 2),
              np.linalg.norm(w @ w.conj().T - (i4 - h / ep) / 2)]
    slash_plus = ep * gamma[0] - sum(gamma[j+1] * p[j] for j in range(3))
    slash_minus = -ep * gamma[0] - sum(gamma[j+1] * p[j] for j in range(3))
    checks += [np.linalg.norm(u @ u.conj().T @ beta - (slash_plus+i4)/(2*ep)),
               np.linalg.norm(w @ w.conj().T @ beta + (slash_minus+i4)/(2*ep))]
    spinchecks.append({'p_over_mc': p.tolist(), 'max_error': float(max(checks))})
assert max(x['max_error'] for x in spinchecks) < 1e-12
results['spinor_checks'] = spinchecks


def sonine(n, a, x, derivative=False):
    if n < 0:
        return np.zeros_like(x, dtype=float)
    fac = (-1)**n * np.exp((gammaln(n + 1) - gammaln(n + a + 1)) / 2)
    if derivative:
        return -fac * eval_genlaguerre(n - 1, a + 1, x) if n else 0 * x
    return fac * eval_genlaguerre(n, a, x)


def state(g, kap, nr):
    gam = np.sqrt(kap**2 - g**2)
    nu = nr + gam
    energy = (1 + g**2 / nu**2)**-.5
    lam = np.sqrt(1 - energy**2)
    b = g / lam
    tau = np.sqrt((1 - energy) / (1 + energy))
    aa = np.sqrt(max(0, b - kap))
    bb = np.sqrt(max(0, b + kap))
    const = np.sqrt(lam / (b * (1 + tau**2)))

    def radial(r, deriv=False):
        rho = 2 * lam * r
        tn, tm = sonine(nr, 2 * gam, rho), sonine(nr - 1, 2 * gam, rho)
        pref = const * rho**gam * np.exp(-rho / 2)
        gv, fv = pref * (aa * tn + bb * tm), -tau * pref * (aa * tn - bb * tm)
        if not deriv:
            return gv, fv
        dn = sonine(nr, 2 * gam, rho, True)
        dm = sonine(nr - 1, 2 * gam, rho, True)
        dg = 2 * lam * (pref * (aa * dn + bb * dm) + (gam / rho - .5) * gv)
        df = 2 * lam * (-tau * pref * (aa * dn - bb * dm)
                        + (gam / rho - .5) * fv)
        return gv, fv, dg, df
    return energy, lam, radial


radial_checks = []
for g in [.1, .4]:
    for kap, nr in [(-1, 0), (-1, 1), (1, 1), (-2, 0), (2, 2)]:
        en, lam, f = state(g, kap, nr)
        norm, err = quad(lambda rho: sum(t*t for t in f(rho / (2*lam))) / (2*lam),
                         0, 160, epsabs=2e-10)
        moment, me = quad(lambda rho: rho * np.prod(f(rho/(2*lam))) / (4*lam**2),
                          0, 160, epsabs=2e-10)
        target = -.25 * (1 - 2 * kap * en)
        residual = []
        for rho in np.geomspace(.005, 35, 40):
            r = rho / (2*lam)
            gv, fv, dg, df = f(r, True)
            lhs1 = dg + kap * gv/r - (en + 1 + g/r) * fv
            lhs2 = df - kap * fv/r + (en - 1 + g/r) * gv
            scale = abs(dg) + abs(df) + abs(gv) + abs(fv) + 1e-25
            residual.append(max(abs(lhs1), abs(lhs2)) / scale)
        rec = {'g': g, 'kappa': kap, 'nr': nr, 'E_over_M': en,
               'norm': norm, 'quad_error': err, 'moment': moment,
               'moment_formula': target, 'moment_error': abs(moment-target),
               'max_radial_relative_residual': max(residual)}
        radial_checks.append(rec)
        assert abs(norm - 1) < 1e-9, rec
        assert abs(moment-target) < 1e-9, rec
        assert max(residual) < 1e-9, rec
results['radial_checks'] = radial_checks
overlap_checks = []
for n, a in [(1, 2.), (2, 2.), (3, 1.7), (5, 2.8)]:
    i1 = quad(lambda x: np.exp(-x) * x**(a+2) * sonine(n, a, x)
              * sonine(n-1, a+2, x), 0, 180, epsabs=2e-10)[0]
    i2v = quad(lambda x: np.exp(-x) * x**(a+2) * sonine(n-1, a, x)
               * sonine(n-2, a+2, x), 0, 180, epsabs=2e-10)[0]
    other = quad(lambda x: np.exp(-x) * x**(a+2) * sonine(n, a, x)
                 * sonine(n-2, a+2, x), 0, 180, epsabs=2e-10)[0]
    expected = [2*np.sqrt(n*(n+a+1)), 2*np.sqrt((n-1)*(n+a))]
    overlap_checks.append({'polynomial_degree_n': n, 'source_energy_N_B': n+a/2,
                           'a': a, 'required_actual': [i1, i2v], 'formula': expected,
                           'different_overlap_n_vs_n_minus2': other,
                           'different_overlap_formula': np.sqrt(n*(n-1))})
    assert max(abs(i1-expected[0]), abs(i2v-expected[1]),
               abs(other-np.sqrt(n*(n-1)))) < 1e-8
results['sonine_mixed_overlaps'] = overlap_checks

# Independent direct angular quadrature, rather than reusing the recurrences.
zz, ww = np.polynomial.legendre.leggauss(48)
ph = np.arange(96) * (2*np.pi/96)
theta = np.arccos(zz)[:, None]
phi = ph[None, :]
weight = ww[:, None] * np.ones((1, len(ph))) * (2*np.pi/len(ph))
ct = np.cos(theta) + 0*phi
st = np.sin(theta) + 0*phi


def harmonic(l, mu):
    if abs(mu) > l:
        return np.zeros_like(ct, complex)
    return sph_harm_y(l, int(round(mu)), theta, phi)


def omega(kap, mj):
    j = abs(kap) - .5
    if kap < 0:
        l = -kap-1
        a, b = np.sqrt((j+mj)/(2*j)), np.sqrt((j-mj)/(2*j))
    else:
        l = kap
        a = -np.sqrt((j-mj+1)/(2*j+2))
        b = np.sqrt((j+mj+1)/(2*j+2))
    return np.stack([a*harmonic(l, mj-.5), b*harmonic(l, mj+.5)], axis=-1)


def angular_inner(a, b):
    return np.sum(weight * np.sum(a.conj()*b, axis=-1))


angular_error = 0.
for kap in [-3, -2, -1, 1, 2, 3]:
    jj = abs(kap)-.5
    for mj in np.arange(-jj, jj+1, 1):
        om = omega(kap, mj)
        sigmar_om = np.stack([ct*om[..., 0] + st*np.exp(-1j*phi)*om[..., 1],
                             st*np.exp(1j*phi)*om[..., 0]-ct*om[..., 1]], axis=-1)
        angular_error = max(angular_error, float(np.max(
            np.abs(sigmar_om + omega(-kap, mj)))))
        assert abs(angular_inner(om, om)-1) < 1e-12
assert angular_error < 1e-12
results['sigmar_identity_max_error'] = angular_error
polar_strengths = []
for s in [-1, 0, 1]:
    cval = ct if s == 0 else (-s)*st*np.exp(1j*s*phi)/np.sqrt(2)
    for kap in [1, -2]:
        mf = .5+s
        if abs(mf) > abs(kap)-.5:
            strength = 0.
        else:
            amp = angular_inner(omega(kap, mf), cval[..., None]*omega(-1, .5))
            strength = float(abs(amp)**2)
        polar_strengths.append({'s': s, 'kappa_final': kap, 'strength': strength})
expected = [2/9, 1/9, 1/9, 2/9, 0, 1/3]
assert max(abs(x['strength']-y) for x, y in zip(polar_strengths, expected)) < 1e-12
results['dipole_example_angular_strengths'] = polar_strengths
field_angular_errors = []
for l in [1, 2, 3]:
    for mj in np.arange(-l+.5, l, 1):
        om = omega(l, mj)
        other = omega(l+1, mj)
        tom = np.stack([-1j*st*np.exp(-1j*phi)*other[..., 1],
                        1j*st*np.exp(1j*phi)*other[..., 0]], axis=-1)
        val = angular_inner(om, tom)
        target = -1j*np.sqrt((l+.5)**2-mj**2)/(2*l+1)
        field_angular_errors.append(float(abs(val-target)))
results['mixed_field_angular_max_error'] = max(field_angular_errors)
assert max(field_angular_errors) < 1e-12


def hermite_function(n, x, derivative=False):
    if n < 0:
        return np.zeros_like(x)
    pref = np.exp(-x*x/2 - .25*np.log(np.pi)
                  - .5*(n*np.log(2)+gammaln(n+1)))
    hn = eval_hermite(n, x)
    return pref*(2*n*eval_hermite(n-1, x)-x*hn) if derivative and n else (
        -x*pref if derivative else pref*hn)


landau_error = 0.
xx = np.linspace(-4, 4, 121)
for tau_b in [-1, 1]:
    for n in range(7):
        hn, dn = hermite_function(n, xx), hermite_function(n, xx, True)
        # hbar|qB|=1; direct pi_x=-i d/dxi, pi_y=-tau_b xi.
        pix, piy = -1j*dn, -tau_b*xx*hn
        low = pix + 1j*tau_b*piy
        high = pix - 1j*tau_b*piy
        landau_error = max(landau_error, float(np.max(np.abs(
            low + 1j*np.sqrt(2*n)*hermite_function(n-1, xx)))),
            float(np.max(np.abs(high-1j*np.sqrt(2*(n+1))*hermite_function(n+1, xx)))))
    for nn in range(6):
        for pz in [-1., .3, 2.]:
            pp = np.array([[tau_b*pz, 1j*np.sqrt(2*nn)],
                           [-1j*np.sqrt(2*nn), -tau_b*pz]]) if nn else np.array([[tau_b*pz]])
            ident = np.eye(len(pp))
            hh = np.block([[ident, pp], [pp, -ident]])
            en = np.sqrt(1+pz*pz+2*nn)
            target = np.array([-en]*len(pp)+[en]*len(pp))
            landau_error = max(landau_error, float(np.max(
                np.abs(np.linalg.eigvalsh(hh)-target))))
assert landau_error < 1e-12
results['landau_ladders_and_blocks_max_error'] = landau_error

# Exact two-state eigenvalues versus the displayed quadratic formula.
zeeman_error = 0
for l in [1, 2, 3]:
    for mj in np.arange(-l+.5, l, 1):
        for bfield in np.linspace(-3, 3, 31):
            da = 2*l/(2*l+1)
            db = (2*l+2)/(2*l+1)
            mix = np.sqrt((l+.5)**2 - mj**2)/(2*l+1)
            mat = np.array([[-.5+bfield*da*mj, bfield*mix],
                            [bfield*mix, .5+bfield*db*mj]])
            radius = np.sqrt((-.5-bfield*mj/(2*l+1))**2
                             + bfield**2*mix**2)
            exact = np.array([bfield*mj-radius, bfield*mj+radius])
            zeeman_error = max(zeeman_error, float(np.max(
                np.abs(np.linalg.eigvalsh(mat)-exact))))
results['zeeman_formula_max_error'] = zeeman_error
assert zeeman_error < 1e-12

plt.rcParams.update({'font.size': 12, 'figure.facecolor': '#10151f',
                     'axes.facecolor': '#10151f', 'text.color': '#e6eaf1',
                     'axes.labelcolor': '#e6eaf1', 'xtick.color': '#bac7d9',
                     'ytick.color': '#bac7d9', 'axes.edgecolor': '#8190a6',
                     'svg.fonttype': 'none', 'savefig.facecolor': '#10151f'})
fig, ax = plt.subplots(figsize=(8, 4.6), layout='constrained')
pp = np.linspace(0, 2.2, 441)
ee = np.sqrt(1+pp**2)
ax.plot(pp, ee, color='#70d6c7', lw=2.5, label='Exact positive branch')
ax.plot(pp, -ee, color='#e9a58a', lw=2.5, label='Exact negative branch')
ax.plot(pp, 1+pp**2/2-pp**4/8, color='#a8bafa', ls='--', lw=2,
        label='Positive expansion through p⁴')
ax.axhline(0, color='#536078', lw=.7)
ax.set(xlabel='Momentum p/(mc)', ylabel='Total energy E/(mc²)',
       xlim=(0, 2.2), ylim=(-2.7, 2.7))
ax.grid(alpha=.16)
ax.legend(loc='lower left', facecolor='#1c2635', labelcolor='#e6eaf1', fontsize=10)
fig.savefig(FIG/'ch20-dispersion.svg', metadata={'Date': None})
fig.savefig(FIG/'ch20-dispersion.png', dpi=160)
plt.close(fig)
fig, ax = plt.subplots(figsize=(8, 4.6), layout='constrained')
bf = np.linspace(-4, 4, 801)
rad = np.sqrt((-.5-bf/6)**2 + 2*bf**2/9)
ax.plot(bf, bf/2-rad, color='#70d6c7', lw=2.5, label='Lower eigenvalue')
ax.plot(bf, bf/2+rad, color='#e9a58a', lw=2.5, label='Upper eigenvalue')
ax.plot(bf, -.5+bf/3, color='#70d6c7', ls=':', alpha=.65, label='Weak-field tangents')
ax.plot(bf, .5+2*bf/3, color='#e9a58a', ls=':', alpha=.65)
ax.set(xlabel='Field energy b_B / zero-field gap',
       ylabel='Energy / zero-field gap', xlim=(-4, 4), ylim=(-4.5, 4.5))
ax.grid(alpha=.16)
ax.legend(loc='upper left', facecolor='#1c2635', labelcolor='#e6eaf1', fontsize=10)
fig.savefig(FIG/'ch20-zeeman.svg', metadata={'Date': None})
fig.savefig(FIG/'ch20-zeeman.png', dpi=160)
plt.close(fig)
results['figures'] = []
for name, count, model in [('dispersion', 441, 'E/M=±sqrt(1+x²); 1+x²/2−x⁴/8'),
                           ('zeeman', 801, 'eq20.44 l=1 mj=.5 Ea=-.5 Eb=.5')]:
    path = FIG / f'ch20-{name}.svg'
    results['figures'].append({'file': str(path.relative_to(BOOK)), 'samples': count,
                               'model': model, 'sha256': hashlib.sha256(path.read_bytes()).hexdigest(),
                               'status': 'generated; rendered inspection separately recorded'})
OUT.write_text(json.dumps(results, indent=2), encoding='utf8')
print(json.dumps({'clifford_error': cliff, 'bose_table_error': table_error,
                  'radial_cases': len(radial_checks),
                  'max_radial_residual': max(x['max_radial_relative_residual'] for x in radial_checks),
                  'max_normalization_error': max(abs(x['norm']-1) for x in radial_checks),
                  'max_radial_moment_error': max(x['moment_error'] for x in radial_checks),
                  'mixed_sonine_cases': len(overlap_checks), 'zeeman_error': zeeman_error,
                  'figures': [x['file'] for x in results['figures']]}, indent=2))
