"""Executed examples for C14. Generates computations/figures, never chapter prose."""
from pathlib import Path
import json, platform
import numpy as np
import scipy
from scipy.integrate import quad, simpson
from scipy.special import erf
from numpy.polynomial.legendre import leggauss
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT=Path(__file__).resolve().parents[1]
FIG=ROOT/"figures"
plt.rcParams.update({"figure.facecolor":"#11161c","axes.facecolor":"#17212b",
 "text.color":"#edf3f7","axes.labelcolor":"#edf3f7","xtick.color":"#d1dbe4",
 "ytick.color":"#d1dbe4","axes.edgecolor":"#8092a1","font.family":"DejaVu Sans",
 "font.size":18,"axes.labelsize":20,"axes.titlesize":20,"legend.fontsize":13,
 "xtick.labelsize":16,"ytick.labelsize":16,"svg.fonttype":"path"})
BLUE,GOLD,PURPLE="#73c5f4","#e8b86b","#d395e8"
OUT={"status":"executed_author_checks_independent_review_pending",
 "environment":{"python":platform.python_version(),"numpy":np.__version__,
 "scipy":scipy.__version__,"matplotlib":matplotlib.__version__},
 "units":"dimensionless coordinates explicitly converted in each caption",
 "figures":[],"checks":{}}

def save(fig,name):
    stem=FIG/name
    fig.savefig(stem.with_suffix('.svg'),bbox_inches='tight',pad_inches=.2)
    fig.savefig(stem.with_suffix('.png'),dpi=160,bbox_inches='tight',pad_inches=.2)
    plt.close(fig)
    return str(stem.with_suffix('.svg'))

def phase_figure():
    t=np.linspace(0,1,1001)
    fig,ax=plt.subplots(2,1,figsize=(6.8,8.4),layout='constrained')
    for n,color in zip([-1,0,1],[PURPLE,BLUE,GOLD]):
        ax[0].plot(t,n+t,color=color,lw=2.3,label=f'n = {n}')
    ax[0].set(xlabel='θ / (2π)',ylabel='p L / (2π ℏ)',title='Phase-boundary momentum branches')
    ax[0].legend(ncol=3,loc='upper center',bbox_to_anchor=(.5,-.26))
    for n,color in [(-1,PURPLE),(0,BLUE)]:
        ax[1].plot(t,(n+t)**2,color=color,lw=2.0,label=f'n = {n}')
    ground=np.minimum(t*t,(t-1)**2)
    ax[1].plot(t,ground,color=GOLD,lw=3.5,ls='--',label='Ground energy')
    ax[1].set(xlabel='θ / (2π)',ylabel='E / Eᵣ',title='Two lowest competing energy branches',ylim=(-.03,1.05))
    ax[1].legend(ncol=3,loc='upper center',bbox_to_anchor=(.5,-.26))
    for a in ax:a.grid(alpha=.18);a.set_xlim(0,1)
    assert abs(ground[500]-.25)<1e-15
    assert ground[0]==ground[-1]==0
    return {'id':'14.1','file':save(fig,'ch14-phase-boundary'),
     'variables':'t=theta/(2pi), momentum=pL/(2pi hbar), E_r=(2pi hbar)^2/(2mL^2)',
     'theta_range':[0,float(2*np.pi)],'points':len(t),
     'midpoint_ground_E_over_Er':float(ground[500]),
     'scope':'Static domain family; no adiabatic change-of-domain evolution inferred',
     'checks':'endpoint spectra relabel n->n+1; theta=pi ground doublet n=0,-1'}

def momentum_amplitude(k,k0=1.2):return (2/np.pi)**.25*np.exp(-(k-k0)**2)

def band_amplitude(xi,K=2.,k0=1.2,N=512):
    nodes,w=leggauss(N);k=K*nodes;weights=K*w*momentum_amplitude(k,k0)/np.sqrt(2*np.pi)
    # Chunked evaluation limits memory without changing quadrature nodes.
    out=np.empty(len(xi),complex)
    for start in range(0,len(xi),500):
        section=xi[start:start+500]
        out[start:start+500]=np.exp(1j*section[:,None]*k[None,:])@weights
    return out

def energy_cdf(u,k0=1.2):
    k=np.sqrt(np.maximum(u,0))
    return .5*(erf(np.sqrt(2)*(k-k0))+erf(np.sqrt(2)*(k+k0)))

def band_figure():
    K,k0=2.,1.2
    xi=np.linspace(-12,12,4001)
    k=np.linspace(-3.5,4.5,4001)
    b512=band_amplitude(xi,K,k0,512)
    b256=band_amplitude(xi,K,k0,256)
    convergence=float(np.max(abs(b512-b256)))
    assert convergence<5e-13
    # Independent scalar quadrature checks, with real/imag integrals separated.
    quadrature_checks=[]
    for x in [0.,1.,4.,10.]:
        real=quad(lambda z: np.cos(z*x)*momentum_amplitude(z,k0)/np.sqrt(2*np.pi),-K,K,epsabs=1e-12)[0]
        imag=quad(lambda z: np.sin(z*x)*momentum_amplitude(z,k0)/np.sqrt(2*np.pi),-K,K,epsabs=1e-12)[0]
        calc=band_amplitude(np.array([x]),K,k0,512)[0]
        error=abs(calc-(real+1j*imag));assert error<3e-13
        quadrature_checks.append({'xi':x,'complex_amplitude':[float(real),float(imag)],'difference':float(error)})
    exact=float(energy_cdf(K*K,k0))
    independent=quad(lambda z: float(abs(momentum_amplitude(z,k0))**2),-K,K,epsabs=1e-12)[0]
    assert abs(exact-independent)<3e-13
    shown=float(simpson(abs(b512)**2,x=xi))
    peak=momentum_amplitude(k0,k0)
    C=2*peak/np.sqrt(2*np.pi)
    tail_bound=float(2*C*C/12)
    assert 0<exact-shown<tail_bound
    u=np.linspace(0,9,1001)
    fig,ax=plt.subplots(3,1,figsize=(6.8,11.4),layout='constrained')
    full=abs(momentum_amplitude(k,k0))**2
    ax[0].plot(k,full,color=BLUE,lw=2.4)
    ax[0].fill_between(k,0,full,where=(abs(k)<=K),color=GOLD,alpha=.6)
    for sign in [-1,1]:ax[0].axvline(sign*K,color=GOLD,ls='--',lw=1.4)
    ax[0].set(xlabel='κ = σ p / ℏ',ylabel='Momentum density',title='A finite energy band: |κ| ≤ 2',xlim=(-3.5,4.5))
    original=np.exp(-xi*xi/2)/np.sqrt(2*np.pi)
    ax[1].plot(xi,original,color=BLUE,lw=2.4,label='Original normalized wave')
    ax[1].plot(xi,abs(b512)**2,color=GOLD,lw=2.2,label='Projected wave; not renormalized')
    ax[1].set(xlabel='ξ = x / σ',ylabel='σ |ψ(x)|²',title='The projection changes the spatial wave',xlim=(-12,12))
    ax[1].legend(loc='upper center',bbox_to_anchor=(.5,-.25))
    ax[2].plot(u,energy_cdf(u,k0),color=BLUE,lw=2.4)
    ax[2].axvline(K*K,color=GOLD,ls='--',lw=1.5)
    ax[2].scatter([K*K],[exact],color=GOLD,s=45,zorder=3)
    ax[2].set(xlabel='u = E / E₀',ylabel='P(H ≤ E)',title=f'Band weight = {exact:.9f}',xlim=(0,9),ylim=(0,1.03))
    for a in ax:a.grid(alpha=.18)
    return {'id':'14.2','file':save(fig,'ch14-energy-band'),
      'variables':'xi=x/sigma; kappa=sigma*p/hbar; E0=hbar^2/(2m sigma^2); initial x0=0, sigma*p0/hbar=1.2',
      'band_kappa':[-K,K],'energy_band_over_E0':[0,K*K],
      'band_weight_exact':exact,'band_weight_momentum_quadrature':float(independent),
      'displayed_position_window':[-12,12],'projected_weight_in_displayed_window':shown,
      'omitted_position_weight':exact-shown,'proved_omitted_tail_upper_bound':tail_bound,
      'tail_bound_argument':'One integration by parts gives |phi_band(xi)| <= C/|xi|, C=(|g(K)|+|g(-K)|+integral|gprime|)/sqrt(2pi)=2g(k0)/sqrt(2pi); integrate squared bound outside R=12',
      'Gauss_Legendre_orders':[256,512],'max_amplitude_order_difference':convergence,
      'independent_scalar_quadrature':quadrature_checks,
      'qualification':'Projected squared amplitude has total integral equal to band probability, not one; no state-update postulate inferred'}

def tensor_figure():
    theta=np.linspace(0,np.pi/4,501)
    S=np.array([[0,1],[1,0]],complex)
    purity=[];joint=[];mixture=[]
    for t in theta:
        psi=np.array([np.cos(t),0,0,np.sin(t)],complex)
        coeff=psi.reshape(2,2);reduced=[email omitted]().T
        assert abs(np.trace(reduced)-1)<2e-15
        purity.append(np.trace(reduced@reduced).real)
        joint.append(np.vdot(psi,np.kron(S,S)@psi).real)
        mixed=np.diag([np.cos(t)**2,0,0,np.sin(t)**2])
        mixture.append(np.trace([email omitted](S,S)).real)
    purity=np.array(purity);joint=np.array(joint)
    assert np.max(abs(purity-(1-.5*np.sin(2*theta)**2)))<5e-15
    assert np.max(abs(joint-np.sin(2*theta)))<5e-15
    assert max(abs(np.array(mixture)))==0
    fig,ax=plt.subplots(3,1,figsize=(6.8,10.6),layout='constrained')
    ax[0].plot(theta,np.cos(theta)**2,color=BLUE,lw=2.3,label='Local outcome 0')
    ax[0].plot(theta,np.sin(theta)**2,color=GOLD,lw=2.3,label='Local outcome 1')
    ax[0].set(ylabel='Local probability',title='Pure composite, statistical subsystem')
    ax[0].legend(loc='upper center',bbox_to_anchor=(.5,-.25),ncol=2,fontsize=12)
    ax[1].plot(theta,purity,color=BLUE,lw=2.3,label='Reduced-state purity')
    ax[1].axhline(1,color=GOLD,lw=1.8,ls='--',label='Composite pure-state purity')
    ax[1].set(ylabel='Tr(ρ²)',title='The reduced state need not be pure')
    ax[1].legend(loc='lower left')
    ax[2].plot(theta,joint,color=BLUE,lw=2.3,label='Coherent composite')
    ax[2].plot(theta,mixture,color=GOLD,lw=2.0,ls='--',label='Incoherent composite mixture')
    ax[2].set(ylabel='⟨S ⊗ S⟩',title='Joint correlations distinguish the states')
    ax[2].legend(loc='upper center',bbox_to_anchor=(.5,-.25))
    for a in ax:
        a.set(xlabel='θ',xlim=(0,np.pi/4),ylim=(-.04,1.06))
        a.set_xticks([0,np.pi/8,np.pi/4],['0','π/8','π/4']);a.grid(alpha=.18)
    return {'id':'14.3','file':save(fig,'ch14-partial-trace'),
      'model':'psi=cos(theta)|00>+sin(theta)|11>, 0<=theta<=pi/4; abstract two-level factors',
      'units':'All coefficients, purities and matrix expectations dimensionless',
      'midpoint_theta':float(np.pi/8),'midpoint_local_purity':float(purity[250]),
      'midpoint_joint_SS':float(joint[250]),'endpoint_local_purity':float(purity[-1]),
      'checks':'direct matrix partial trace, trace-one, analytic purity, direct joint pure/mixed expectations'}

def integrated_coefficients(n,a,b):
    out=np.empty(len(n),complex);zero=n==0
    out[zero]=(b-a)/np.sqrt(2*np.pi)
    nz=n[~zero]
    out[~zero]=(np.exp(-1j*nz*a)-np.exp(-1j*nz*b))/(1j*nz*np.sqrt(2*np.pi))
    return out

def normalization_figure():
    B=(-.7,1.3);D=(.2,2.)
    exact=min(B[1],D[1])-max(B[0],D[0])
    Ns=2**np.arange(2,13)
    records=[]
    for N in Ns:
        n=np.arange(-N,N+1)
        x=integrated_coefficients(n,*B);y=integrated_coefficients(n,*D)
        value=np.vdot(x,y)
        bound=4/(np.pi*N)
        assert abs(value-exact)<=bound
        assert abs(value.imag)<1e-14
        records.append({'N':int(N),'sum_real':float(value.real),'sum_imag':float(value.imag),
                        'error':float(abs(value-exact)),'bound':float(bound)})
    fig,ax=plt.subplots(2,1,figsize=(6.8,7.8),layout='constrained')
    ax[0].plot(B,[1,1],color=BLUE,lw=8,label='B = [−0.7, 1.3]')
    ax[0].plot(D,[0,0],color=PURPLE,lw=8,label='D = [0.2, 2.0]')
    ax[0].axvspan(.2,1.3,color=GOLD,alpha=.22,label='Overlap length 1.1')
    ax[0].set(xlabel='λ on [−π, π]',title='Integrated spectral sets',xlim=(-np.pi,np.pi),ylim=(-.6,1.6))
    ax[0].set_yticks([]);ax[0].legend(loc='upper center',bbox_to_anchor=(.5,-.25))
    ax[1].loglog(Ns,[r['error'] for r in records],color=BLUE,lw=2.3,marker='o',label='Finite cross-Parseval error')
    ax[1].loglog(Ns,[r['bound'] for r in records],color=GOLD,lw=2,ls='--',label='Proved bound 4 / (π N)')
    ax[1].set(xlabel='N; retained indices −N through N',ylabel='Absolute error',title='Finite sums approach the overlap measure')
    ax[1].legend(loc='upper center',bbox_to_anchor=(.5,-.25))
    for a in ax:a.grid(alpha=.18)
    return {'id':'14.4','file':save(fig,'ch14-integrated-normalization'),
     'variables':'dimensionless lambda in [-pi,pi]; u_n=exp(i*n*lambda)/sqrt(2pi); X_n(B)=integral_B conjugate(u_n) dlambda',
     'B':B,'D':D,'exact_overlap_measure':exact,'partial_sums':records,
     'error_bound_argument':'|X_n(B)|<=2/(sqrt(2pi)|n|); sum of squared omitted coefficients <=4/(pi N); Cauchy-Schwarz bounds cross tail by same number',
     'qualification':'Finite summed integrated coefficients, not pointwise delta values'}

def matrix_checks():
    rng=np.random.default_rng(1729)
    b=rng.normal(size=(7,7))+1j*rng.normal(size=(7,7));A=(b+b.conj().T)/2
    I=np.eye(7);a0=1.3
    C=(A-1j*a0*I)@np.linalg.inv(A+1j*a0*I)
    unitary=float(np.linalg.norm(C.conj().T@C-I))
    recovered=1j*a0*(I+C)@np.linalg.inv(I-C)
    inverse=float(np.linalg.norm(recovered-A))
    assert unitary<1e-13 and inverse<1e-12
    b0=.7
    Cb=(A-1j*b0*I)@np.linalg.inv(A+1j*b0*I)
    mobius=((a0-b0)*I+(a0+b0)*C)@np.linalg.inv((a0+b0)*I+(a0-b0)*C)
    scale_error=float(np.linalg.norm(Cb-mobius))
    assert scale_error<1e-13
    rho=np.array([[.7,.2j],[-.2j,.3]])
    Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1,-1])
    vals=np.linalg.eigvalsh(rho)
    assert min(vals)>0 and abs(np.trace(rho@rho).real-.66)<1e-15
    assert abs(np.trace(rho@(I[:2,:2]+Y)/2).real-.3)<1e-15
    assert abs(np.trace(rho@(I[:2,:2]+Z)/2).real-.7)<1e-15
    return {'random_seed':1729,'N':7,'a0':a0,'Cayley_unitarity_error':unitary,
      'inverse_Cayley_error':inverse,'finite_state_eigenvalues':vals.tolist(),
      'finite_state_purity':float(np.trace(rho@rho).real),
      'alternate_Cayley_scale_b0':b0,'Mobius_scale_relation_error':scale_error}

OUT['figures']=[phase_figure(),band_figure(),tensor_figure(),normalization_figure()]
OUT['checks']['finite_matrices']=matrix_checks()
(ROOT/'code/ch14-results.json').write_text(json.dumps(OUT,indent=2)+'\n',encoding='utf-8')
print(json.dumps(OUT,indent=2))
