"""C30 reproducible finite models and scientific figures; author checks only.

All examples are dimensionless with the units stated in each figure. No
experimental data are used. Binary64 arithmetic, deterministic quadrature,
finite canonical recurrences and exact occupation-basis matrix elements.
"""
from pathlib import Path
import hashlib
import itertools
import json
import platform
import numpy as np
import scipy
from scipy.integrate import quad, simpson
from scipy.linalg import expm
from scipy.special import erfc, zeta
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "figures"
checks = []


def check(name, residual, tolerance=1e-11):
    residual = float(residual)
    assert residual <= tolerance, (name, residual, tolerance)
    checks.append(dict(name=name, residual=residual, tolerance=tolerance, passed=True))


plt.rcParams.update({"font.family": "DejaVu Serif", "font.size": 10,
                     "text.color": "#e7edf6", "axes.labelcolor": "#e7edf6",
                     "xtick.color": "#c7d0df", "ytick.color": "#c7d0df",
                     "axes.edgecolor": "#7b879b", "svg.fonttype": "none"})
blue, orange, green = "#82c7ff", "#f4b56a", "#9cd5b1"


def panels():
    fig, axs = plt.subplots(1, 2, figsize=(10.2, 3.8), facecolor="#111a2a")
    for ax in axs:
        ax.set_facecolor("#111a2a")
        ax.grid(alpha=.18)
    return fig, axs


def legend(ax, **kwargs):
    ax.legend(facecolor="#18243a", labelcolor="#e7edf6", fontsize=9, **kwargs)


def save(fig, stem):
    fig.tight_layout(pad=1.5)
    for ext in ["svg", "png"]:
        fig.savefig(OUT / (stem + "." + ext), dpi=150, facecolor=fig.get_facecolor())
    plt.close(fig)


# Overlap model: eigenvalues, optimal effect and finite rectangular window.
for q in [0., .2, .6, .99, 1.]:
    aa = np.array([1., 0.])
    bb = np.array([q, np.sqrt(1-q*q)])
    rho = (np.outer(aa, aa)+np.outer(bb, bb))/2
    check(f"overlap spectrum q{q}", np.max(abs(
        np.linalg.eigvalsh(rho)-np.array([(1-q)/2, (1+q)/2]))))
    D = np.outer(aa, aa)-np.outer(bb, bb)
    ev, vectors = np.linalg.eigh(D)
    F = vectors[:, ev > 0] @ vectors[:, ev > 0].T
    success = .5*(1+np.trace(F@D))
    check(f"optimal binary effect q{q}", abs(success-(1+np.sqrt(1-q*q))/2))
for delta in [.2, 1., 7.]:
    real = quad(lambda t: np.cos(delta*t), -.5, .5, epsabs=1e-13)[0]
    check(f"finite time window delta{delta}", abs(real-np.sinc(delta/(2*np.pi))))
q = np.linspace(0, 1, 801)
lam = (1+q)/2
ent = -lam*np.log(lam)
mask = lam < 1
ent[mask] -= (1-lam[mask])*np.log(1-lam[mask])
fig, axs = panels()
axs[0].plot(q, ent, color=blue, label="Entropy S(ρ̄) / kB")
axs[0].plot(q, (1+np.sqrt(1-q*q))/2, color=orange, label="Optimal sorting success")
axs[0].set(xlabel="Internal overlap q", ylabel="Dimensionless value", xlim=(0, 1), ylim=(0, 1.06))
legend(axs[0], loc="lower left")
dw = np.linspace(0, 8*np.pi, 1601)
axs[1].plot(dw, abs(np.sinc(dw/(2*np.pi))), color=green)
axs[1].set(xlabel="Frequency separation × duration Δω τ",
           ylabel="Absolute time-window visibility", xlim=(0, 8*np.pi), ylim=(0, 1.06))
save(fig, "ch30-distinguishability")

# Canonical cycles versus explicit occupation enumeration, both statistics.
energies = np.array([0., .4, 1.1, 1.7])
beta = .8
for sigma in [1, -1]:
    Z = [1.]
    for N in range(1, 5):
        Z.append(sum(sigma**(l-1)*np.sum(np.exp(-l*beta*energies))*Z[N-l]
                     for l in range(1, N+1))/N)
        possibilities = itertools.product(range(N+1) if sigma == 1 else range(2), repeat=4)
        exact = sum(np.exp(-beta*np.dot(occ, energies)) for occ in possibilities if sum(occ) == N)
        check(f"cycle canonical sigma{sigma} N{N}", abs(Z[N]-exact), 2e-12)

# Two-mode canonical moment constraints.
lists = np.array([[2., 0.], [1., 1.], [0., 2.]])
cov = np.cov(lists, rowvar=False, bias=True)
check("canonical boson covariance row sum", np.max(abs(cov.sum(axis=1))))
check("canonical boson covariance -2/3", abs(cov[0, 1]+2/3))

# Classical Gaussian wave intensity, using Gaussian quadrature exact for
# its quartic polynomial; this tests the stated field ensemble, not data.
nodes, weights = np.polynomial.hermite.hermgauss(3)
variances = np.array([.3, 1.2])
window_matrix = np.array([[.7, .2+.1j], [.2-.1j, .4]])
wave_mean, wave_second = 0., 0.
for indices in itertools.product(range(3), repeat=4):
    points = nodes[list(indices)]
    amplitude = np.sqrt(variances)*np.array([points[0]+1j*points[1], points[2]+1j*points[3]])
    weight = np.prod(weights[list(indices)])/np.pi**2
    intensity = np.vdot(amplitude, window_matrix@amplitude).real
    wave_mean += weight*intensity
    wave_second += weight*intensity**2
wave_C = np.diag(variances)
check("Gaussian window mean", abs(wave_mean-np.trace(wave_C@window_matrix).real))
check("Gaussian interference wave variance", abs(wave_second-wave_mean**2-
      np.trace(wave_C@window_matrix@wave_C@window_matrix).real))

# Normal-ordered relative interference from the exact finite Fock matrices.
cut = 5
ann = np.diag(np.sqrt(np.arange(1, cut)), 1)
op_a, op_b = np.kron(ann, np.eye(cut)), np.kron(np.eye(cut), ann)
initial = np.zeros(cut**2); initial[cut+1] = 1.
for x, y in [(.2, .7), (1., 1.2), (0., np.pi/2)]:
    px = np.exp(1j*x)*op_a+np.exp(-1j*x)*op_b
    py = np.exp(1j*y)*op_a+np.exp(-1j*y)*op_b
    exact = np.linalg.norm(py@px@initial)**2
    check(f"relative number-state interference x{x} y{y}", abs(exact-2*(1+np.cos(2*(x-y)))))

# Free-gas detailed balance at finite line weights, including a drift.
for sigma in [1, -1]:
    e1, e2, chem, thermal = .7, 1.8, -.5, 1.2
    f1, f2 = 1/(np.exp(thermal*(np.array([e1, e2])-chem))-sigma)
    fw, bw = f1*(1+sigma*f2), f2*(1+sigma*f1)
    check(f"line detailed balance sigma{sigma}", abs(bw-np.exp(-thermal*(e2-e1))*fw))
    check(f"line fluctuation response sigma{sigma}", abs(f1-f2-(1-np.exp(-thermal*(e2-e1)))*fw))
    k, qwave, velocity, chemical = .3, .7, .4, -1.
    energy = np.array([k*k/2, (k+qwave)**2/2])
    occupancy = 1/(np.exp(energy-velocity*np.array([k, k+qwave])-chemical)-sigma)
    forward = occupancy[0]*(1+sigma*occupancy[1])
    reverse = occupancy[1]*(1+sigma*occupancy[0])
    check(f"comoving detailed balance sigma{sigma}", abs(
        reverse-np.exp(-(energy[1]-energy[0]-qwave*velocity))*forward))

def fermi_g1(x):
    x = np.asarray(x)
    out = np.ones_like(x, dtype=float)
    nz = abs(x) > 1e-4
    out[nz] = 3*(np.sin(x[nz])-x[nz]*np.cos(x[nz]))/x[nz]**3
    out[~nz] = 1-x[~nz]**2/10+x[~nz]**4/280
    return out


for x in [0., .1, 1., 3.]:
    integral = quad(lambda k: 3*k*k*np.sinc(k*x/np.pi), 0, 1, epsabs=1e-12)[0]
    check(f"Fermi Fourier sphere x{x}", abs(integral-fermi_g1(np.array([x]))[0]))
for Q in [0., .2, 1., 1.9, 2., 3.]:
    h = max(0, 1-Q/2)
    overlap = 2*np.pi*h*h*(1-h/3)
    formula = 3*Q/4-Q**3/16 if Q <= 2 else 1
    check(f"Fermi cap overlap Q{Q}", abs(1-overlap/(4*np.pi/3)-formula))
fig, axs = panels()
r = np.linspace(0, 4, 1001)
axs[0].plot(r, 1+np.exp(-2*np.pi*r*r), color=blue, label="Dilute Bose; x = r/λT")
axs[0].plot(r, 1-np.exp(-2*np.pi*r*r), color=orange, label="Dilute Fermi; x = r/λT")
axs[0].plot(r, 1-fermi_g1(r)**2, color=green, label="T = 0 Fermi; x = kF r")
axs[0].set(xlabel="Dimensionless radius x (see legend)", ylabel=r"Pair correlation $g^{(2)}$", xlim=(0, 4), ylim=(-.04, 2.06))
legend(axs[0], loc="lower right")
Q = np.linspace(0, 3, 801)
sq = np.where(Q <= 2, 3*Q/4-Q**3/16, 1.)
axs[1].plot(Q, sq, color=orange)
axs[1].set(xlabel="Wave vector magnitude |q| / kF", ylabel="Static structure factor S(q)", xlim=(0, 3), ylim=(-.03, 1.06))
save(fig, "ch30-correlations")

# Infinite lattice constant: exact cubic partial sum and explicit shell bound.
R = 80
yz = np.arange(-R, R+1)
rr = yz[:, None]**2+yz[None, :]**2
lattice_lower = 0.
for nx in range(R+1):
    squares = rr+nx*nx
    mask = squares > 0
    lattice_lower += (1 if nx == 0 else 2)*np.sum(1/squares[mask].astype(float)**2)
lattice_upper = lattice_lower+24/R+2/(3*R**3)
check("positive lattice constant and explicit bracket", max(0, -lattice_lower, lattice_lower-lattice_upper))

# Canonical excitation probabilities from the exact generating recurrence.
nc = np.pi**1.5*zeta(1.5)
canonical = []
for L in [1., 2., 3., 4.]:
    N = int(np.floor((nc+10)*L**3))
    nmax = int(np.ceil(8*L))
    ngrid = np.arange(-nmax, nmax+1)
    e = (ngrid[:, None, None]**2+ngrid[None, :, None]**2+ngrid[None, None, :]**2)/L**2
    e = e[e > 0]
    reference_f = np.exp(-e)/(-np.expm1(-e))
    ref_mean, ref_var = np.sum(reference_f), np.sum(reference_f*(1+reference_f))
    log_p0 = np.sum(np.log(-np.expm1(-e)))
    ll = np.arange(1, N+1)
    theta = np.sum(np.exp(-ll[:, None]*ngrid[None, :]**2/L**2), axis=1)
    heat = theta**3-1
    prob = np.zeros(N+1); prob[0] = np.exp(log_p0)
    for count in range(1, N+1):
        prob[count] = np.dot(heat[:count], prob[count-1::-1])/count
    retained = prob.sum()
    prob /= retained
    counts = np.arange(N+1)
    mean_excited = np.dot(counts, prob)
    variance = np.dot((counts-mean_excited)**2, prob)
    mean_ground = N-mean_excited
    # Union bound outside a cube, monotone Gaussian integral in each coordinate.
    gauss_tail = 3*L*np.sqrt(np.pi)*erfc(nmax/L)*(1+L*np.sqrt(np.pi))**2
    number_tail_bound = gauss_tail/(1-np.exp(-(nmax/L)**2))
    check(f"canonical normalization probability L{L}", max(0, retained-1), 2e-11)
    check(f"Gaussian omitted occupation L{L}", number_tail_bound, 1e-22)
    canonical.append(dict(L=L, N=N, reference_mean=float(ref_mean), reference_variance=float(ref_var),
                          canonical_excited_mean=float(mean_excited), canonical_ground_mean=float(mean_ground),
                          canonical_ground_variance=float(variance), discarded_probability=float(max(0, 1-retained)),
                          cube_nmax=nmax, omitted_number_bound=float(number_tail_bound),
                          grand_ground_variance_same_mean=float(mean_ground*(1+mean_ground))))
fig, axs = panels()
Ls = np.array([v["L"] for v in canonical])
vv = np.array([v["canonical_ground_variance"] for v in canonical])
gg = np.array([v["grand_ground_variance_same_mean"] for v in canonical])
axs[0].plot(Ls, vv/Ls**4, "o-", color=blue, label="Finite canonical variance / L⁴")
axs[0].axhspan(lattice_lower, lattice_upper, color=green, alpha=.3, label="Proved lattice-constant bracket")
axs[0].set(xlabel="Periodic cube side L (βα = 1)", ylabel="Ground-number variance / L⁴")
legend(axs[0], loc="lower right")
axs[1].loglog(Ls, vv, "o-", color=blue, label="Canonical")
axs[1].loglog(Ls, gg, "s--", color=orange, label="Grand, same ground mean")
axs[1].set(xlabel="Periodic cube side L (βα = 1)", ylabel="Ground-number variance")
legend(axs[1], loc="upper left")
save(fig, "ch30-condensate")

# Number-conserving finite-contact comparison: matrices only on the bounded
# excitation subspaces in the theorem, never an uncontrolled full cutoff.
momenta = [0, -2, -1, 1, 2]
d, M, kap = 4, 2, 1.
states = [occ for occ in itertools.product(range(M+3), repeat=d) if sum(occ) <= M+2]
index = {occ: i for i, occ in enumerate(states)}
inputs = [occ for occ in states if sum(occ) <= M]
tuples = [(i, j, r, s) for i, j, r, s in itertools.product(range(d+1), repeat=4)
          if momenta[i]+momenta[j] == momenta[r]+momenta[s]]


def act(occ, operations):
    occ = list(occ); factor = 1.
    for mode, change in operations:
        if change < 0:
            if occ[mode] == 0:
                return None, 0.
            factor *= np.sqrt(occ[mode]); occ[mode] -= 1
        else:
            factor *= np.sqrt(occ[mode]+1); occ[mode] += 1
    return tuple(occ), factor


contact_checks = []
for N in [16, 32, 64, 128]:
    exact = np.zeros((len(states), len(inputs)))
    quadmat = np.zeros_like(exact)
    for col, occ in enumerate(inputs):
        full = (N-sum(occ),)+occ
        kinetic = sum((momenta[k+1]**2/2)*occ[k] for k in range(d))
        exact[index[occ], col] += kinetic-kap*(N-1)/2
        quadmat[index[occ], col] += kinetic+kap*sum(occ)
        for i, j, r, s in tuples:
            out, factor = act(full, [(s, -1), (r, -1), (j, 1), (i, 1)])
            if out is not None:
                exact[index[out[1:]], col] += kap*factor/(2*N)
        for j in range(1, d+1):
            k = momenta.index(-momenta[j])
            for change in [-1, 1]:
                out, factor = act(occ, [(k-1, change), (j-1, change)])
                if out is not None:
                    quadmat[index[out], col] += kap*factor/2
    error = np.linalg.norm(exact-quadmat, ord=2)
    bound = 64*kap*(d+1)**4*(M+4)**2/np.sqrt(N)
    check(f"finite contact norm bound N{N}", max(0, error-bound))
    contact_checks.append(dict(N=N, norm_error=float(error), bound=float(bound),
                               scaled_error=float(error*np.sqrt(N))))

# Symplectic coefficients and quadratic forms, away from the stability edge.
for A, B in [(2., 1.), (2., -1.), (1., 0.), (1.01, 1.)]:
    E = np.sqrt(A*A-B*B)
    r = .25*np.log((A+B)/(A-B)); u, v = np.cosh(r), np.sinh(r)
    check(f"canonical hyperbolic A{A} B{B}", abs(u*u-v*v-1))
    check(f"pair coefficient zero A{A} B{B}", abs(B*np.cosh(2*r)-A*np.sinh(2*r)))
    check(f"pair energy A{A} B{B}", abs(A*np.cosh(2*r)-B*np.sinh(2*r)-E))
    check(f"pair constant A{A} B{B}", abs(2*A*v*v-2*B*u*v-(E-A)))


def dispersion(p):
    return p*np.sqrt(1+p*p/4)


def depletion_radial(p):
    if p == 0:
        return 0.
    return p*p*((p*p/2+1)/dispersion(p)-1)/(4*np.pi**2)


def energy_radial(p):
    # Stable evaluation of -(E-A)/2, using E²=A²-1.
    return p*p/(4*np.pi**2*(dispersion(p)+p*p/2+1))


limits = np.geomspace(.1, 40, 100)
depletion = np.array([quad(depletion_radial, 0, x, epsabs=1e-11)[0] for x in limits])
minus_energy = np.array([quad(energy_radial, 0, x, epsabs=1e-11)[0] for x in limits])
check("energy cutoff asymptotic radial coefficient", abs(energy_radial(1e4)-1/(4*np.pi**2)), 1e-9)
fig, axs = panels()
p = np.linspace(0, 4, 1201)
axs[0].plot(p, dispersion(p), color=blue, label="Bogoliubov E(p)")
axs[0].plot(p, p, "--", color=green, label="Linear tangent cp")
axs[0].plot(p, p*p/2, color=orange, label="Free ε(p)")
axs[0].set(xlabel="Momentum p (m = κ = ℏ = 1)", ylabel="Energy", xlim=(0, 4))
legend(axs[0], loc="upper left")
axs[1].semilogx(limits, depletion, color=blue, label="Depletion density integral")
axs[1].semilogx(limits, minus_energy, color=orange, label="Minus energy correction density")
axs[1].set(xlabel="Upper momentum cutoff Λ", ylabel="Radial continuum integrals")
legend(axs[1], loc="upper left")
save(fig, "ch30-bogoliubov")

# Physical Hermitian Fourier perturbation and its selected response channel.
def tensor_local(op, site, length):
    out = np.array([[1.+0j]])
    for j in range(length):
        out = np.kron(out, op if j == site else np.eye(2))
    return out


lower = np.array([[0., 1.], [0., 0.]])
parity = np.eye(8)
fermions = []
for j in range(3):
    fermions.append(parity@tensor_local(lower, j, 3))
    parity = parity@tensor_local(np.diag([1., -1.]), j, 3)
energy = np.array([.3, .8, 1.6])
rhoq = sum(fermions[j].conj().T@fermions[j+1] for j in range(2))
Hfree = sum(energy[j]*fermions[j].conj().T@fermions[j] for j in range(3))
occupation = 1/(np.exp(energy+.2)+1)
probability = np.array([1.])
for f in occupation:
    probability = np.kron(probability, [1-f, f])
density = np.diag(probability)
amplitude, time = .3+.2j, .7
perturbation = amplitude*rhoq.conj().T+np.conj(amplitude)*rhoq
check("physical Fourier perturbation Hermitian", np.max(abs(perturbation-perturbation.conj().T)))
def evolved(op, t):
    U = expm(-1j*Hfree*t)
    return U.conj().T@op@U
same_channel = evolved(rhoq, time)@rhoq-rhoq@evolved(rhoq, time)
check("same-q momentum-transfer expectation zero", abs(np.trace(density@same_channel)))
step = 1e-5
expectations = []
for coupling in [-step, step]:
    U = expm(-1j*(Hfree+coupling*perturbation)*time)
    expectations.append(np.trace([email omitted]().T@rhoq@U))
derivative = (expectations[1]-expectations[0])/(2*step)
delta = np.diff(energy)
predicted = amplitude*np.sum(np.diff(-occupation)*(np.exp(-1j*delta*time)-1)/delta)
check("Hermitian finite-gas response vs selected Kubo channel", abs(derivative-predicted), 2e-9)
for eta in [.2, .05, .01]:
    real_pv = quad(lambda x: x/(x*x+eta*eta)*np.exp(-x*x)*(1+.3*x),
                   -10, 10, epsabs=1e-12)[0]
    check(f"real PV approximate identity eta{eta}",
          max(0, abs(real_pv-.3*np.sqrt(np.pi))-.3*np.pi*eta), 1e-11)
virial_exact = 2**(-1.5)-2**(-2.5)
check("later printed rounded dilute coefficient", abs(virial_exact-.1768), 5e-5)
for barrier in [1., 4., 25.]:
    lam = np.sqrt(barrier)
    coefficient = 1/(lam*np.cosh(lam))
    scattering_length = 1-np.tanh(lam)/lam
    radial_integral = quad(lambda r: 4*np.pi*barrier*coefficient*r*np.sinh(lam*r),
                           0, 1, epsabs=1e-12)[0]
    check(f"bounded core flux normalization K{barrier}",
          abs(radial_integral-4*np.pi*scattering_length), 2e-12)

result = dict(environment=dict(python=platform.python_version(), numpy=np.__version__,
                              scipy=scipy.__version__, matplotlib=matplotlib.__version__),
              checks=checks, check_count=len(checks),
              source_coefficient_crosswalk=dict(first1924_printed=.0318,
                  later1925_rounded=.1768, modern_exact=virial_exact,
                  later_approximate_linear_fit=.186,
                  qualification="First conflicts; later inversion agrees after rounding; linear fit distinct; no historical cause inferred"),
              units="figure captions; canonical beta*alpha=1; Bogoliubov m=kappa=hbar=1",
              lattice_constant=dict(cube_radius=R, lower=lattice_lower, upper=lattice_upper,
                                    tail_bound=lattice_upper-lattice_lower),
              canonical=canonical, contact=contact_checks,
              contact_model=dict(momenta=momenta, M=M, kappa=kap, input_dim=len(inputs), output_dim=len(states)),
              bogoliubov_integrals=dict(cutoffs=limits.tolist(), depletion=depletion.tolist(),
                                       minus_energy=minus_energy.tolist()),
              figures={name: hashlib.sha256((OUT/name).read_bytes()).hexdigest() for name in
                       ["ch30-distinguishability.svg", "ch30-correlations.svg", "ch30-condensate.svg", "ch30-bogoliubov.svg"]})
(ROOT/"code/ch30-results.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
print(json.dumps(dict(checks=len(checks), all_passed=True, lattice_bracket=[lattice_lower, lattice_upper],
                      canonical=canonical, contact=contact_checks), indent=2))
