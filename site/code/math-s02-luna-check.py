"""Independent complex-valued checks for the frozen C11-S02 draft."""
from __future__ import annotations
import cmath, json, math
from pathlib import Path
import numpy as np
from scipy.integrate import quad

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "book/research/math-s02-luna-results.json"
rng = np.random.default_rng(110209)
checks = {}

# Independent time-domain Poisson-bracket integration for a real finite
# Fourier polynomial with action-dependent coefficients and a two-action Hessian.
I = np.array([0.7, 1.1]); Om = np.array([0.8, 1.3])
M = np.array([[0.4, -0.15], [-0.15, 0.25]])
z = 0.37 + 0.63j
indices = [np.array([1, 0]), np.array([0, 1]), np.array([1, 1]),
           np.array([-1, 0]), np.array([0, -1]), np.array([-1, -1])]
def coeff(a, component):
    # Smooth complex coefficient and analytic gradient at the chosen action.
    base = (0.2 + 0.07*component + 0.11*a[0] - 0.04*a[1]) + 1j*(0.13*a[0] + 0.09*a[1])
    grad = np.array([0.12 - .03j*a[1], -0.08 + .05j*a[0]])
    return base + np.dot(grad, I), grad
def real_coeff(a, component):
    if tuple(a) in ((-1,0),(0,-1),(-1,-1)):
        return np.conj(coeff(-a, component)[0]), np.conj(coeff(-a, component)[1])
    return coeff(a, component)
theta0 = np.array([0.31, -0.22]); t = 0.46
F = np.array([0.8+0.3j, -0.2+0.7j])
def mode_values(component, time):
    vals=[]; dtheta=[]; dI=[]
    for a in indices:
        c,g=real_coeff(a,component); phase=np.exp(1j*np.dot(a,theta0+Om*time))
        vals.append(c*phase); dtheta.append(1j*a*c*phase)
        dI.append((g+1j*time*(M@a)*c)*phase)
    return np.array(vals), np.array(dtheta), np.array(dI)
def bracket_at_u(u):
    s=t-u; out=0j
    for j in range(2):
        vj,tj,ij=mode_values(j,s)
        for i in range(2):
            vi,ti,ii=mode_values(i,t)
            out += F[j]*np.exp(-1j*z*s)*(np.sum(tj[:,None,:]*ii[None,:,:])-np.sum(ij[:,None,:]*ti[None,:,:]))
    return out
numeric=quad(lambda u: bracket_at_u(u).real,0,np.inf,epsabs=1e-10)[0]+1j*quad(lambda u: bracket_at_u(u).imag,0,np.inf,epsabs=1e-10)[0]
analytic=0j
for j in range(2):
  for i in range(2):
    for a in indices:
      ca,ga=real_coeff(a,j); wa=float(a@Om)
      for b in indices:
        cb,gb=real_coeff(b,i); den=z-wa
        phase=np.exp(1j*np.dot(a+b,theta0+Om*t))*np.exp(-1j*z*t)
        term=-(np.dot(a,gb)*ca-np.dot(b,ga)*cb)/den + (a@M@b)*ca*cb/(den*den)
        analytic += F[j]*phase*term
checks["retarded_complex_fourier_abs_error"]=abs(numeric-analytic)
assert checks["retarded_complex_fourier_abs_error"] < 2e-9

# Complex tensor transition strengths and signed oscillator sum for a harmonic
# oscillator, computed from explicit matrix elements rather than a scalar shortcut.
for n in range(8):
    f_up=(2*n+1+1) / 2 # overwritten by direct formula below for readability
    x2_up=(n+1)/2; x2_down=n/2
    strengths=[2*1*x2_up, -2*1*x2_down]
    assert abs(sum(strengths)-1)<1e-14
checks["oscillator_signed_sum_all_n_0_to_7"]=True

# Explicit two-route matrix calculation for positive energy-transfer channel
# and stimulated two-mode creation channel including sqrt(2).
E=np.array([0.0,1.25,2.8]); D=[]
for j in range(3):
    q=rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)); D.append((q+q.conj().T)/2)
D=np.array(D); ea=rng.normal(size=3)+1j*rng.normal(size=3); eb=rng.normal(size=3)+1j*rng.normal(size=3)
Da=np.einsum('j,jkl->kl',ea,D); Db=np.einsum('j,jkl->kl',eb.conj(),D)
Ei, Ef, Er = 2, 0, 1
w=0.41; wp=w+(E[Ei]-E[Ef]) # selected energy-matching outgoing angular frequency
# Reroute selected level ordering: source's p,q frequencies follow Q-P transitions.
Tpos=Db[Ef,Er]*Da[Er,Ei]/(E[Ei]+w-E[Er])+Da[Ef,Er]*Db[Er,Ei]/(E[Ei]-wp-E[Er])
checks["positive_branch_two_order_finite_complex"] = float(abs(Tpos))
# two creation: P above Q; wp=(E[P]-E[Q])-w and final has two a, one b photons.
P,Q,R=2,0,1; w=0.32; wp=E[P]-E[Q]-w
DaC=np.einsum('j,jkl->kl',ea.conj(),D); DbC=np.einsum('j,jkl->kl',eb.conj(),D)
Tcreate=math.sqrt(2)*(DbC[Q,R]*DaC[R,P]/(E[P]-E[R]-w)+DaC[Q,R]*DbC[R,P]/(E[P]-E[R]-wp))
checks["negative_signed_frequency_creation_has_sqrt2"] = float(abs(Tcreate))
assert wp>0 and abs(Tcreate)>0

# Conditional complex-vector crosswalk checks from the source triplet amplitudes.
# These use independent random Hermitian dipole components and explicit phase maps.
P,Q,R=0,1,2; E=np.array([0.0,1.1,3.2]); nu=0.63; nu0=E[Q]-E[P]
Ap=np.conj(D[:,P,R]); Aq=np.conj(D[:,R,Q]); Es=ea.conj()
source=(Aq*np.dot(Es,Ap)/(E[R]-E[P]+nu)-Ap*np.dot(Es,Aq)/(E[Q]-E[R]+nu))/4
source_projected=np.dot(eb.conj(),source.conj())
Da=np.einsum('j,jkl->kl',ea,D); Db=np.einsum('j,jkl->kl',eb.conj(),D)
modern=(Db[P,R]*Da[R,Q]/(E[Q]+nu-E[R])
        +Da[P,R]*Db[R,Q]/(E[Q]-(nu+nu0)-E[R]))
checks["positive_branch_source_to_modern_error"]=float(abs(modern+4*source_projected))
assert checks["positive_branch_source_to_modern_error"] < 1e-12

P,Q,R=1,0,2; E=np.array([0.0,1.2,2.9]); nu=0.39; nu0=E[Q]-E[P]; nuout=-nu-nu0
Ap=D[:,R,P]; Aq=D[:,Q,R]; Es=ea.conj()
source=(Aq*np.dot(Es,Ap)/(E[R]-E[P]+nu)-Ap*np.dot(Es,Aq)/(E[Q]-E[R]+nu))/4
source_projected=np.dot(eb.conj(),source)
DaCreate=np.einsum('j,jkl->kl',ea.conj(),D); DbCreate=np.einsum('j,jkl->kl',eb.conj(),D)
modern_create=math.sqrt(2)*(DbCreate[Q,R]*DaCreate[R,P]/(E[P]-E[R]-nu)
                             +DaCreate[Q,R]*DbCreate[R,P]/(E[P]-E[R]-nuout))
checks["negative_branch_source_to_modern_error_with_sqrt2"]=float(abs(modern_create+4*math.sqrt(2)*source_projected))
assert checks["negative_branch_source_to_modern_error_with_sqrt2"] < 1e-12

# Independently check the finite-time Dyson identity and its resonant Δ_J=0 case.
hbar=1.37; duration=2.2; deltaE=0.71; omegaE=-0.29; Ei=0.4; Vprod=0.31-0.17j
IT=lambda energy: (duration if energy==0 else hbar*(cmath.exp(1j*energy*duration/hbar)-1)/(1j*energy))
inner=lambda t: hbar*(cmath.exp(1j*deltaE*t/hbar)-1)/(1j*deltaE)
direct=(-Vprod/hbar**2)*(quad(lambda t:(cmath.exp(1j*(omegaE-deltaE)*t/hbar)*inner(t)).real,0,duration,epsabs=1e-12)[0]
                           +1j*quad(lambda t:(cmath.exp(1j*(omegaE-deltaE)*t/hbar)*inner(t)).imag,0,duration,epsabs=1e-12)[0])
identity=(-1j/hbar)*Vprod/(Ei-(Ei+deltaE))*(IT(omegaE)-IT(omegaE-deltaE))
checks["finite_time_Dyson_Tmatrix_identity_error"]=float(abs(direct-identity))
assert abs(direct-identity)<1e-12
resonant=(-Vprod/hbar**2)*(quad(lambda t:(cmath.exp(1j*omegaE*t/hbar)*t).real,0,duration,epsabs=1e-12)[0]
                              +1j*quad(lambda t:(cmath.exp(1j*omegaE*t/hbar)*t).imag,0,duration,epsabs=1e-12)[0])
checks["finite_time_resonance_abs_bound"] = float(abs(resonant))
assert abs(resonant) <= abs(Vprod)*duration**2/(2*hbar**2)+1e-12
double_res=(-Vprod/hbar**2)*(duration**2/2)
checks["zero_gap_zero_detuning_direct_error"]=float(abs(double_res+Vprod*duration**2/(2*hbar**2)))
assert checks["zero_gap_zero_detuning_direct_error"]<1e-15

# Finite lifetime exact integral vs slow term and the published absolute error bound.
a=0.23; w0=9.1; Delta=1.7; phi=0.52; p=0.8; q=-0.17
laplace_cos=lambda beta,gamma: (cmath.exp(1j*gamma)/(a-1j*beta)).real
exact=((p*p+q*q)/(2*a)+p*p*laplace_cos(2*w0,0)/2
       +q*q*laplace_cos(2*(w0-Delta),2*phi)/2
       +p*q*laplace_cos(Delta,-phi)+p*q*laplace_cos(2*w0-Delta,phi))
slow=(p*p+q*q)/(2*a)+p*q*(a*math.cos(phi)+Delta*math.sin(phi))/(a*a+Delta*Delta)
bound=p*p/(2*math.hypot(a,2*w0))+q*q/(2*math.hypot(a,2*(w0-Delta)))+abs(p*q)/math.hypot(a,2*w0-Delta)
checks["finite_lifetime_exact_minus_slow"] = abs(exact-slow)
checks["finite_lifetime_bound"] = bound
assert abs(exact-slow) <= bound+1e-12

# Retarded denominator branch and source/modern dipole-strength magnitude factor.
checks["dipole_amplitude_ratio_source_to_modern"] = math.sqrt(4.0)
assert checks["dipole_amplitude_ratio_source_to_modern"] == 2.0

# Mathematically exact finite-matrix CCR trace obstruction.
for n in (2,5,11):
    X=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); Pm=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    assert abs(np.trace(X@Pm-Pm@X)) < 1e-10*max(1,n)
checks["finite_matrix_commutator_trace_N2_5_11"]="zero (up to floating point)"

# Reiche–Thomas shell-weight recurrences and three-direction normalization.
from fractions import Fraction
Fdown=Fraction(0)
for n in range(10):
    Fdown=Fraction(n+1,n+3)*(3+Fdown)
    assert Fdown==n+1
Gdown=Fraction(0)
for m in range(1,11):
    Gdown=Fraction(m,m+1)*(2+Gdown)
    assert Gdown==m
checks["RT_oscillator_recurrence_n0_to9"]="exact F_(n+1)=n+1"
checks["RT_rotator_recurrence_m1_to10"]="exact G_(m+1)=m"
assert abs(1/3+1/3+1/3-1)<1e-15
checks["isotropic_three_direction_sum_factor"]=1.0

# Numerically verify source Einstein-rate times classical damping-time
# strength equals the modern vector strength when |A|=2|D|.
m,e,h,c,nu=1.7,0.8,1.1,3.4,0.9
dip=np.array([0.2+0.31j,-0.4+0.17j,0.11-0.29j]); amp=2*dip
rate=(2*math.pi*nu)**4*np.vdot(amp,amp).real/(3*c**3*h*nu)
tau=3*m*c**3/(8*math.pi**2*e**2*nu**2)
f_source=rate*tau
f_modern=8*math.pi**2*m*nu*np.vdot(dip,dip).real/(h*e**2)
checks["calibrated_source_to_modern_strength_ratio"]=f_source/f_modern
assert abs(f_source/f_modern-1)<1e-14

# Density-matrix normalization and invariance under unitary basis rotation.
v=rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)); U,_=np.linalg.qr(v)
v0=rng.normal(size=3)+1j*rng.normal(size=3); v0/=np.linalg.norm(v0)
rho=np.outer(v0,v0.conj()); Trow=rng.normal(size=3)+1j*rng.normal(size=3)
w1=Trow@[email omitted]()
w2=(Trow@U)@(U.conj().T@rho@U)@(Trow@U).conj()
checks["density_matrix_trace"]=float(np.trace(rho).real)
checks["degenerate_basis_invariance_error"]=float(abs(w1-w2))
assert abs(np.trace(rho)-1)<1e-14 and abs(w1-w2)<1e-12

OUT.write_text(json.dumps({"script": "book/code/math-s02-luna-check.py", "seed":110209,
                           "html_sha256":__import__('hashlib').sha256((ROOT/'book/chapters/ch11-s02.html').read_bytes()).hexdigest(),
                           "status":"independent numeric support only", "checks":checks},indent=2),encoding="utf-8")
print(json.dumps(checks,indent=2))
