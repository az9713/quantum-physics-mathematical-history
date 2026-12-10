"""C32 author finite-matrix and analytical cross-checks; no review acceptance."""
from pathlib import Path
import hashlib
import json
import platform
import numpy as np
import scipy
from scipy.linalg import expm
from scipy.optimize import brentq
from scipy.integrate import quad
import sympy as sy

ROOT = Path(__file__).resolve().parents[1]
REPORT = {'author_only': True, 'independent_acceptance': 'Not claimed',
          'environment': {'python': platform.python_version(),
                          'numpy': np.__version__, 'scipy': scipy.__version__,
                          'sympy': sy.__version__},
          'units': 'Numerical energies in declared reference energy, hbar=kB=1',
          'matrix_abs_tolerance': 5e-12, 'seed': 'None; deterministic inputs'}


def fermions(modes):
    mats = []
    for j in range(modes):
        a = np.zeros((2**modes, 2**modes))
        for bits in range(2**modes):
            if bits & (1 << j):
                a[bits ^ (1 << j), bits] = (-1)**((bits & ((1 << j)-1)).bit_count())
        mats.append(a)
    return mats


def norm(a):
    return np.linalg.norm(a, 2)


def comm(a, b):
    return a@b-b@a


pauli = [np.array([[0, 1], [1, 0]]),
         np.array([[0, -1j], [1j, 0]]), np.diag([1, -1])]
ops = fermions(6)
ident = np.eye(64)
for i, a in enumerate(ops):
    for j, b in enumerate(ops):
        assert norm(a@b+b@a) == 0
        assert norm(a@b.T+b.T@a-(ident if i == j else 0)) == 0
eps = np.array([-1/3, .5])
ed, interaction = -3., 8.
amplitudes = np.array([1+1j, 2-1j])/30
d = ops[:2]
c = [ops[2:4], ops[4:6]]
n = [a.T@a for a in d]
H0 = ed*(n[0]+n[1])+interaction*n[0]@n[1]
V = np.zeros((64, 64), complex)
S = np.zeros_like(V)
A, B = 1/(eps-ed), 1/(eps-ed-interaction)
for k in range(2):
    for spin in range(2):
        H0 += eps[k]*(c[k][spin].T@c[k][spin])
        hop = amplitudes[k]*c[k][spin].T@d[spin]
        V += hop+hop.conj().T
        S += (A[k]*(ident-n[1-spin])+B[k]*n[1-spin])@(hop-hop.conj().T)
assert norm(S+S.conj().T) < 5e-12
assert norm(comm(S, H0)+V) < 5e-12
P = np.diag(np.diag(n[0]+n[1]) == 1).astype(float)
imp_spin = [sum((d[a].T*sig[a, b])@d[b] for a in range(2) for b in range(2))/2
            for sig in pauli]
rhs = -np.sum(abs(amplitudes)**2*A)*P.astype(complex)
for k in range(2):
    for kp in range(2):
        factor = amplitudes[k]*amplitudes[kp].conjugate()
        J = factor*(A[k]+A[kp]-B[k]-B[kp])
        W = factor*(A[k]+A[kp]+B[k]+B[kp])/4
        bath_density = sum(c[k][a].T@c[kp][a] for a in range(2))
        bath_spin = [sum((c[k][a].T*sig[a, b])@c[kp][b]
                         for a in range(2) for b in range(2))/2 for sig in pauli]
        rhs += P@(J*sum(imp_spin[a]@bath_spin[a] for a in range(3))+W*bath_density)@P
coefficient_residual = norm(P@comm(S, V)@P/2-rhs)
assert coefficient_residual < 5e-12
H2 = H0+comm(S, V)/2
rotated = expm(S)@(H0+V)@expm(-S)
remainder = norm(rotated-H2)
sn, vn = norm(S), norm(V)
bound = 2*sn*sn*vn*np.exp(2*sn)
assert remainder <= bound
assert norm(P@H2@(ident-P)) < 5e-12
assert abs(vn-2*np.linalg.norm(amplitudes)) < 5e-12
REPORT['SW_complex_two_bath'] = {'eps': eps.tolist(), 'eps_d': ed, 'U': interaction,
    'amplitudes_real_imag': [[z.real, z.imag] for z in amplitudes],
    'generator_residual': norm(comm(S, H0)+V),
    'J_W_C_residual': coefficient_residual,
    'S_norm': sn, 'V_norm': vn, 'actual_remainder_norm': remainder,
    'proved_remainder_upper_bound': bound}

# Exact local Anderson spectrum in the Ntot=2 sector, with rational parameters.
a = [sy.Matrix(x.astype(int)) for x in fermions(4)]
U, vv = sy.Integer(6), sy.Rational(1, 5)
nd = [x.T*x for x in a[:2]]
h = -U*(nd[0]+nd[1])/2+U*nd[0]*nd[1]
for spin in range(2):
    hop = vv*a[2+spin].T*a[spin]
    h += hop+hop.T
indices = [b for b in range(16) if b.bit_count() == 2]
eigenvalues = h.extract(indices, indices).eigenvals()
singlet_energy = (-U-sy.sqrt(U*U+64*vv*vv))/4
assert eigenvalues[-U/2] == 3 and eigenvalues[singlet_energy] == 1
gap = sy.simplify(-U/2-singlet_energy)
gap2 = 8*vv*vv/U
assert 0 <= float(gap2-gap) <= float(128*vv**4/U**3)
REPORT['exact_local_Anderson'] = {'U': str(U), 'v': str(vv),
    'Ntot2_eigenvalues': {str(k): int(v) for k, v in eigenvalues.items()},
    'singlet_triplet_gap': str(gap), 'second_order_gap': str(gap2),
    'error': float(gap2-gap), 'error_upper_bound': float(128*vv**4/U**3)}

# The explicit source's symmetric HF example U/Gamma=5.
polarization = brentq(lambda m: 2*np.arctan(2.5*m)/np.pi-m, 1e-8, 1)
assert abs(polarization-2*np.arctan(2.5*polarization)/np.pi) < 1e-12
REPORT['HF_U_over_Gamma5'] = {'m': polarization, 'n_up': (1+polarization)/2,
                              'n_down': (1-polarization)/2}

# Flat finite-band continuum: exterior poles are part of spectral normalization.
Dband, Gamma, level = 1., .8, 0.
sigma_real = lambda e: Gamma/np.pi*np.log(abs((e+Dband)/(e-Dband)))
F = lambda e: e-level-sigma_real(e)
ep = brentq(F, Dband+1e-12, Dband+10)
em = brentq(F, -Dband-10, -Dband-1e-12)
weight = lambda e: 1/(1+Gamma/np.pi*(1/(e-Dband)-1/(e+Dband)))
density = lambda e: Gamma/(np.pi*((e-level-sigma_real(e))**2+Gamma**2))
mass_continuum, mass_error = quad(density, -Dband, Dband,
                                  epsabs=2e-12, epsrel=2e-12, limit=400)
assert abs(mass_continuum+weight(ep)+weight(em)-1) < 2e-10
REPORT['flat_finite_band'] = {'D': Dband, 'Gamma': Gamma, 'eps_d': level,
    'exterior_poles': [em, ep], 'exterior_weights': [weight(em), weight(ep)],
    'continuum_mass': mass_continuum, 'quadrature_error_estimate': mass_error,
    'total_mass_residual': mass_continuum+weight(ep)+weight(em)-1}

# The finite singlet theorem is tested on a two-orbital bath and an impurity spin.
ff = fermions(4)
nn = [x.T@x for x in ff]
rest = .8*(nn[2]+nn[3])
spin0 = [sum((ff[a].T*sig[a, b])@ff[b]
             for a in range(2) for b in range(2))/2 for sig in pauli]
coupling = sum(np.kron(pauli[a]/2, spin0[a]) for a in range(3))
Jstrong = 1.2
hstar = Jstrong*coupling+np.kron(np.eye(2), rest)
hop = .05*sum(ff[a].T@ff[2+a]+ff[2+a].T@ff[a] for a in range(2))
perturbation = np.kron(np.eye(2), hop)
ev0, vec0 = np.linalg.eigh(hstar)
ev, vec = np.linalg.eigh(hstar+perturbation)
t0 = norm(perturbation)
gap0 = min(3*Jstrong/4, .8)
assert 2*t0 < gap0
assert abs(ev0[0]+3*Jstrong/4) < 1e-12
overlap = abs(vec0[:, 0].conj()@vec[:, 0])**2
bound_weight = 1/(1+(t0/(gap0-t0))**2)
singlet_projection = np.kron(np.eye(2), nn[0]+nn[1]-2*nn[0]@nn[1])@(
    np.eye(32)/4-coupling)
singlet_weight = (vec[:, 0].conj()@singlet_projection@vec[:, 0]).real
assert overlap >= bound_weight and singlet_weight >= overlap-1e-12
assert ev0[0]-ev[0] <= t0*t0/(gap0-t0)
assert ev[1]-ev[0] >= gap0-2*t0
REPORT['finite_strong_coupling'] = {'J': Jstrong, 'rest_gap': .8,
    'hopping_amplitude': .05, 'hopping_norm': t0, 'unperturbed_gap': gap0,
    'ground_energy_shift_down': float(ev0[0]-ev[0]),
    'shift_upper_bound': t0*t0/(gap0-t0),
    'product_ground_overlap_squared': float(overlap),
    'local_singlet_weight': float(singlet_weight),
    'proved_weight_lower_bound': bound_weight,
    'actual_excitation_gap': float(ev[1]-ev[0]),
    'proved_gap_lower_bound': gap0-2*t0}

Ssigma = sum(np.kron(p/2, p) for p in pauli)
electron_product = sum(np.kron(a@b/4, a@b) for a in pauli for b in pauli)
hole_product = sum(np.kron(b@a/4, a@b) for a in pauli for b in pauli)
assert norm(electron_product-(.75*np.eye(4)-Ssigma)) == 0
assert norm(hole_product-(.75*np.eye(4)+Ssigma)) == 0
thermal_constant = (quad(lambda x: np.tanh(x)/x if x else 1, 0, 1,
                         epsabs=2e-13, epsrel=2e-13)[0]
                    +quad(lambda x: (np.tanh(x)-1)/x, 1, np.inf,
                          epsabs=2e-13, epsrel=2e-13)[0])
thermal = []
for cutoff in [1, 2, 5, 10]:
    val = quad(lambda x: np.tanh(x)/x if x else 1, 0, cutoff,
               epsabs=2e-13, epsrel=2e-13)[0]
    remainder = val-np.log(cutoff)-thermal_constant
    bound = np.exp(-2*cutoff)/cutoff
    assert -2e-12 <= remainder <= bound+2e-12
    thermal.append({'D_over_2kT': cutoff, 'integral': val,
                    'remainder': remainder, 'proved_upper_bound': bound})
REPORT['thermal_log_kernel'] = {'constant': thermal_constant, 'tests': thermal}
REPORT['source_Kondo_minimum_prefactor_kelvin'] = (33/(5*2.6e-10))**.2
REPORT['HF_printed_m_0644_equation_residual'] = 2*np.arctan(2.5*.644)/np.pi-.644

def anisotropic(x0, z0, ell):
    if x0 == 0:
        return 0., z0
    constant = z0*z0-x0*x0
    if abs(constant) < 1e-15:
        z = z0/(1-z0*ell)
    elif constant > 0:
        a = np.sqrt(constant)
        ratio = (z0-a)/(z0+a)*np.exp(2*a*ell)
        z = a*(1+ratio)/(1-ratio)
    else:
        a = np.sqrt(-constant)
        z = a*np.tan(np.arctan(z0/a)+a*ell)
    return np.sqrt(max(0, z*z-constant)), z

aniso_tests = []
for x0, z0 in [(.1, .2), (.1, -.2), (.1, .1), (.1, -.1), (.2, -.1), (0, .2)]:
    x, z = anisotropic(x0, z0, 1)
    xp, zp = anisotropic(x0, z0, 1+1e-5)
    xm, zm = anisotropic(x0, z0, 1-1e-5)
    residual = max(abs((xp-xm)/2e-5-x*z), abs((zp-zm)/2e-5-x*x))
    assert residual < 2e-9
    assert abs(z*z-x*x-(z0*z0-x0*x0)) < 2e-14
    aniso_tests.append({'x0': x0, 'z0': z0, 'x1': x, 'z1': z,
                        'flow_derivative_residual': residual})
REPORT['anisotropic_all_branches'] = aniso_tests


# Many-body trace with genuinely noncommuting complex one-body matrices.
c3 = fermions(3)
def dgamma(matrix):
    return sum(matrix[i,j]*c3[i].T@c3[j] for i in range(3) for j in range(3))
a = np.array([[.1,.2j,.03],[-.2j,-.3,.07j],[.03,-.07j,.2]])
b = np.array([[-.2,.04,.11j],[.04,.1,.08],[-.11j,.08,.3]])
lhs = np.trace(expm(dgamma(a))@expm(dgamma(b)))
rhs = np.linalg.det(np.eye(3)+expm(a)@expm(b))
assert abs(lhs-rhs) < 3e-13
REPORT['finite_fermion_trace'] = {'absolute_error': float(abs(lhs-rhs))}

# Logarithmic overlap and proved finite-size remainder, with high precision.
import mpmath as mp
mp.mp.dps = 55
orthotests = []
for alpha in [mp.mpf('.13'),mp.mpf('.37'),mp.mpf('-.49')]:
    c = alpha**2
    kc = c*c/(2*(1-c))
    # r_l series summed by its absolutely convergent zeta expansion.
    logrconstant = -sum(c**k*mp.zeta(2*k-1)/k for k in range(2,110))
    logconstant = -c*(mp.euler+1)+logrconstant
    for size in [3,11,101,1001]:
        logf = size*mp.log(mp.sin(mp.pi*alpha)/(mp.pi*alpha))
        logf -= sum((size-l)*mp.log1p(-c/l**2) for l in range(1,size))
        error = abs(logf+c*mp.log(size)-logconstant)
        bound = 2*c/size+3*kc/size**2
        assert error <= bound
        orthotests.append({'alpha': float(alpha),'N':size,
             'log_asymptotic_error':float(error),'proved_upper':float(bound)})
REPORT['twisted_sea'] = orthotests

# Finite logarithmic star, reorthogonalized chain and exact spectrum.
q, cutoff = .6, 12
indices = np.arange(cutoff)
positive = (1+q)*q**indices/2
energies = np.r_[-positive, 0., positive]
weights = np.r_[(1-q)*q**indices/2,q**cutoff,(1-q)*q**indices/2]
assert abs(weights.sum()-1) < 3e-16
bath = np.diag(energies)
basis = [np.sqrt(weights)]
for n in range(len(energies)-1):
    residual = bath@basis[-1]
    # Two full passes expose rounding rather than trusting a three-term loop.
    for _ in range(2):
        for vector in basis:
            residual -= vector*(vector@residual)
    beta = np.linalg.norm(residual)
    assert beta > 1e-14
    basis.append(residual/beta)
u = np.array(basis).T
chain = u.T@bath@u
orth_error = norm([email omitted](len(weights)))
tri_error = norm(chain-np.diag(np.diag(chain))-np.diag(np.diag(chain,1),1)-np.diag(np.diag(chain,-1),-1))
spec_error = np.max(abs(np.linalg.eigvalsh(chain)-np.sort(energies)))
assert orth_error < 3e-14 and tri_error < 3e-14 and spec_error < 3e-14
REPORT['log_star_chain'] = {'q':q,'M0':cutoff,'weight_sum':float(weights.sum()),
    'orthogonality_error':float(orth_error),'tridiagonal_error':float(tri_error),
    'spectrum_error':float(spec_error)}

# Finite kept/discarded min-max bound on noncommuting blocks.
a = np.array([[-.7,.12],[.12,-.1]])
d = np.array([[1.5,.08],[.08,1.8]])
b = np.array([[.06,.03j],[.02j,-.04]])
top = np.max(np.linalg.eigvalsh(a))
gap = np.min(np.linalg.eigvalsh(d))-top
bnorm = norm(b)
full = np.block([[a,b],[b.conj().T,d]])
mu, lam = np.linalg.eigvalsh(a), np.linalg.eigvalsh(full)
assert np.all(lam[:2] <= mu+1e-14)
assert np.all(lam[:2] >= mu-bnorm**2/gap-1e-14)
assert lam[2] >= top+gap-bnorm-1e-14
REPORT['finite_truncation'] = {'G':float(gap),'b':float(bnorm),
    'low_exact':lam[:2].tolist(),'kept':mu.tolist(), 'shift_bound':float(bnorm**2/gap)}

REPORT['manuscript_sha256'] = hashlib.sha256((ROOT/'chapters/ch32.html').read_bytes()).hexdigest()
(ROOT/'research/ch32-computation-results.json').write_text(
    json.dumps(REPORT, indent=2), encoding='utf-8')
print(json.dumps(REPORT, indent=2))
