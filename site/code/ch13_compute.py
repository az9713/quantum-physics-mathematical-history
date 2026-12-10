"""Reproduce C13 model calculations and figures; no manuscript prose generation."""
import json
import math
import platform
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import scipy
from scipy.integrate import simpson, quad, solve_ivp
from scipy.linalg import eigh
from scipy.special import eval_hermite, factorial
import mpmath as mp

ROOT = Path(__file__).resolve().parents[1]
FIGURES = ROOT / "figures"
OUTPUT = ROOT / "code/ch13-results.json"
plt.rcParams.update({
    "figure.facecolor": "#11161c", "axes.facecolor": "#17212b",
    "text.color": "#edf3f7", "axes.labelcolor": "#edf3f7",
    "xtick.color": "#d1dbe4", "ytick.color": "#d1dbe4",
    "axes.edgecolor": "#8092a1", "font.family": "DejaVu Sans",
    "font.size": 18, "axes.labelsize": 21, "axes.titlesize": 21,
    "legend.fontsize": 16, "xtick.labelsize": 17, "ytick.labelsize": 17,
    "svg.fonttype": "none",
})
results = {
    "status": "executed_author_calculation_independent_review_pending",
    "environment": {"python": platform.python_version(),
                    "numpy": np.__version__, "scipy": scipy.__version__,
                    "matplotlib": matplotlib.__version__, "mpmath": mp.__version__},
    "units": "Explicit dimensionless variables; physical conversions in captions",
    "figures": [],
}


def box_weight(xi, tau):
    """L times physical squared wave amplitude; normalized over xi in [0,1]."""
    first, second = np.sin(np.pi*xi), np.sin(2*np.pi*xi)
    return first**2 + second**2 + 2*first*second*np.cos(3*tau)


def box_current(xi, tau):
    """Dimensionless J=hbar*j/E1, so R_tau + J_xi = 0."""
    first, second = np.sin(np.pi*xi), np.sin(2*np.pi*xi)
    first_prime = np.pi*np.cos(np.pi*xi)
    second_prime = 2*np.pi*np.cos(2*np.pi*xi)
    return 2/np.pi**2*(second*first_prime-first*second_prime)*np.sin(3*tau)


def draw_box():
    xi = np.linspace(0, 1, 4001)
    times = [0, np.pi/6, np.pi/3]
    colors = ["#73c5f4", "#e8b86b", "#d395e8"]
    norms = [float(simpson(box_weight(xi, t), x=xi)) for t in times]
    left_norms = [float(simpson(box_weight(xi[:2001], t), x=xi[:2001]))
                  for t in times]
    expected = [.5+4/(3*np.pi)*np.cos(3*t) for t in times]
    assert max(abs(x-1) for x in norms) < 2e-12
    assert max(abs(x-y) for x,y in zip(left_norms, expected)) < 2e-11
    assert np.max(np.abs(box_current(np.array([0., 1.]), np.pi/6))) < 1e-14
    test_tau = np.linspace(0, 2*np.pi/3, 501)
    midpoint = box_current(.5, test_tau)
    expected_midpoint = 4/np.pi*np.sin(3*test_tau)
    assert np.max(np.abs(midpoint-expected_midpoint)) < 1e-14
    fig, axes = plt.subplots(3, 1, figsize=(6.8, 11.6), layout="constrained")
    for t, color, label in zip(times, colors, ["0", "π/6", "π/3"]):
        axes[0].plot(xi, box_weight(xi,t), color=color, lw=2.3,
                     label="τ = "+label)
    axes[0].set(xlabel="ξ = x/L", ylabel="R = L |ψ|²", xlim=(0,1),
                title="Two interval modes: changing weight")
    axes[0].legend(loc="upper center", bbox_to_anchor=(.5,-.25), ncol=3,
                   fontsize=13)
    axes[1].plot(xi, box_current(xi,np.pi/6), color=colors[1], lw=2.3)
    axes[1].axhline(0, color="#8092a1", lw=.7)
    axes[1].set(xlabel="ξ = x/L", ylabel="J = ℏ j / E₁", xlim=(0,1),
                title="Current at τ = π/6")
    axes[2].plot(test_tau, .5+4/(3*np.pi)*np.cos(3*test_tau),
                 color=colors[0], lw=2.3)
    axes[2].set(xlabel="τ = E₁ t / ℏ", ylabel="Left-half weight", ylim=(0,1),
                xlim=(0,2*np.pi/3), title="Flux changes the left-half weight")
    axes[2].set_xticks([0,np.pi/3,2*np.pi/3], ["0", "π/3", "2π/3"])
    for ax in axes:
        ax.grid(alpha=.18)
    stem = FIGURES / "ch13-box-current"
    fig.savefig(stem.with_suffix(".svg"))
    fig.savefig(stem.with_suffix(".png"), dpi=160)
    plt.close(fig)
    return {
        "id": "13.1", "file": str(stem.with_suffix(".svg")),
        "model": "Equal normalized amplitudes in Dirichlet modes n=1,2",
        "variables": "xi=x/L; tau=E1*t/hbar; R=L*abs(psi)^2; J=hbar*j/E1",
        "integration_points": len(xi), "times": times,
        "norms": norms, "left_weights": left_norms,
        "left_weights_exact": expected,
        "max_midpoint_flux": float(4/np.pi),
        "checks": "norm, left integral, wall flux, exact midpoint flux",
    }


def hermite_mode(n, xi):
    return (eval_hermite(n,xi)*np.exp(-xi*xi/2)
            /np.sqrt(2**n*factorial(n)*np.sqrt(np.pi)))


def draw_oscillator():
    xi=np.linspace(-4.5,4.5,4001)
    fig,axes=plt.subplots(3,1,figsize=(6.8,10.2),layout="constrained")
    tails=[]
    for n,ax in enumerate(axes):
        turning=np.sqrt(2*n+1)
        density=hermite_mode(n,xi)**2
        norm=quad(lambda x: float(hermite_mode(n,x)**2),-np.inf,np.inf,
                  epsabs=1e-12)[0]
        tail=2*quad(lambda x: float(hermite_mode(n,x)**2),turning,np.inf,
                    epsabs=1e-12)[0]
        assert abs(norm-1)<2e-12
        assert 0<tail<1
        tails.append(tail)
        ax.plot(xi,density,color="#73c5f4",lw=2.4)
        ax.fill_between(xi,0,density,where=(abs(xi)>=turning),
                        color="#d395e8",alpha=.65)
        for sign in [-1,1]:
            ax.axvline(sign*turning,color="#e8b86b",lw=1.5,ls="--")
        ax.set(xlim=(-4.5,4.5),ylim=(0,.65),xlabel="ξ = x / ℓ",
               ylabel="|φₙ(ξ)|²",title=f"n = {n}; exterior weight = {tail:.6f}")
        ax.grid(alpha=.18)
    stem=FIGURES/"ch13-oscillator-tails"
    fig.savefig(stem.with_suffix(".svg"))
    fig.savefig(stem.with_suffix(".png"),dpi=160)
    plt.close(fig)
    return {"id":"13.1","file":str(stem.with_suffix(".svg")),
            "model":"Normalized Hermite modes n=0,1,2",
            "variables":"xi=x/ell; ell=sqrt(hbar/(m*omega)); plotted density=ell*abs(u)^2",
            "turning_points":[float(np.sqrt(2*n+1)) for n in range(3)],
            "exterior_weights":tails,"checks":"infinite-domain quadrature normalization and tails"}


def cosine_matrix(size):
    c=np.zeros((size,size))
    c[0,0]=-.5
    for k in range(size-2):
        c[k,k+2]=c[k+2,k]=.5
    return c


def draw_perturbation():
    size=18
    couplings=np.linspace(-.3,.3,121)
    energies=[]
    residuals=[]
    for g in couplings:
        h=np.diag(np.arange(1,size+1,dtype=float)**2)+g*cosine_matrix(size)
        vals,vecs=eigh(h,subset_by_index=[0,0])
        mu=vals[0]; vec=vecs[:,0]
        # Full infinite-matrix residual includes two omitted modes.
        residual=abs(g)/2*np.hypot(vec[-2],vec[-1])
        energies.append(mu);residuals.append(residual)
    energies=np.array(energies)
    approximation=1-couplings/2-couplings**2/32
    bounds=5*abs(couplings)**3/9
    # High precision checks make the tiny Galerkin residual meaningful; these
    # are numerical evaluations of a proved bound, not interval certificates.
    mp.mp.dps=70
    records=[]
    for gstr in ["-0.3","-0.1","0.1","0.3"]:
        g=mp.mpf(gstr); n=12
        h=mp.diag([mp.mpf(k*k) for k in range(1,n+1)])
        h[0,0]-=g/2
        for k in range(n-2):h[k,k+2]=h[k+2,k]=g/2
        vals,vecs=mp.eigsy(h)
        mu=vals[0]
        res2=g*g/4*(vecs[n-2,0]**2+vecs[n-1,0]**2)
        width=res2/(mp.mpf(23)/8-mu)
        approx=1-g/2-g*g/32
        bound=5*abs(g)**3/9
        assert abs(mu-approx)+width<bound
        records.append({"g":gstr,"N":n,"mu":str(mu),
                        "full_residual_squared":str(res2),
                        "residual_lower_bound_width":str(width),
                        "perturbation_error":str(abs(mu-approx)),
                        "universal_error_bound":str(bound)})
    # Double precision panel must agree with its independent high precision
    # check at the selected endpoints to its expected rounding scale.
    assert abs(energies[0]-float(records[0]["mu"]))<2e-12
    assert abs(energies[-1]-float(records[-1]["mu"]))<2e-12
    assert np.max(abs(energies-approximation)-bounds)<2e-12
    fig,axes=plt.subplots(2,1,figsize=(6.8,8.4),layout="constrained")
    axes[0].plot(couplings,energies,color="#73c5f4",lw=2.5,label="18-mode eigenvalue")
    axes[0].plot(couplings,approximation,color="#e8b86b",ls="--",lw=1.8,
                 label="1 − g/2 − g²/32")
    axes[0].set(xlabel="g = ε W₀ / E₁",ylabel="E / E₁",title="A bounded cosine perturbation")
    axes[0].legend(fontsize=13)
    error_curve=np.where(abs(couplings)>.004,abs(energies-approximation),np.nan)
    bound_curve=np.where(abs(couplings)>.004,bounds,np.nan)
    axes[1].semilogy(couplings,error_curve,
                     color="#73c5f4",lw=2.5,label="Computed energy error")
    axes[1].semilogy(couplings,bound_curve,color="#e8b86b",ls="--",
                     lw=2,label="Proved bound 5 |g|³ / 9")
    axes[1].set(xlabel="g = ε W₀ / E₁",ylabel="Error / E₁",
                title="Actual error and conservative bound")
    axes[1].legend(fontsize=12,loc="upper center",bbox_to_anchor=(.5,-.25))
    for ax in axes:ax.grid(alpha=.18)
    stem=FIGURES/"ch13-perturbation"
    fig.savefig(stem.with_suffix(".svg"),bbox_inches="tight",pad_inches=.2)
    fig.savefig(stem.with_suffix(".png"),dpi=160,bbox_inches="tight",pad_inches=.2)
    plt.close(fig)
    return {"id":"13.3","file":str(stem.with_suffix(".svg")),
            "model":"Dirichlet box plus epsilon W0 cos(2 pi x/L)",
            "variables":"dimensionless g=epsilon*W0/E1; energies divided by E1",
            "N_plot":size,"g_range":[-.3,.3],"points":len(couplings),
            "high_precision_decimal_digits":70,"high_precision_checks":records,
            "qualification":"Residual theorem exact; evaluations are floating point, not outward-rounded intervals"}


def pulse_amplitude(omega, tau=12., g=.01):
    def f(delta):return tau*np.exp(1j*delta*tau/2)*np.sinc(delta*tau/(2*np.pi))
    return -1j*8*g/(9*np.pi**2)*(f(3+omega)+f(3-omega))


def driven_box(N, omega, tau=12., g=.01):
    indices=np.arange(1,N+1)
    x=np.zeros((N,N))
    for row,m in enumerate(indices):
        for col,n in enumerate(indices):
            if (m+n)%2:
                x[row,col]=-8*m*n/(np.pi**2*(m*m-n*n)**2)
    # Shift x/L by 1/2: diagonal becomes zero; interaction V=-g*Xshift.
    v=-g*x
    differences=indices[:,None]**2-indices[None,:]**2
    def rhs(t,b):
        return -1j*(v*np.exp(1j*differences*t)*np.cos(omega*t))@b
    initial=np.zeros(N,dtype=complex);initial[0]=1
    solution=solve_ivp(rhs,(0,tau),initial,method="DOP853",rtol=2e-10,atol=2e-12)
    assert solution.success
    final=solution.y[:,-1]
    assert abs(np.vdot(final,final).real-1)<2e-9
    return final,solution.nfev


def draw_pulse():
    frequencies=np.linspace(1.8,4.2,1201)
    tau=12.;g=.01
    amplitudes=pulse_amplitude(frequencies,tau,g)
    weights=abs(amplitudes)**2
    r=abs(g)*tau/2
    remainder=np.expm1(r)-r
    weight_bounds=2*abs(amplitudes)*remainder+remainder**2
    checks=[]
    for omega in [2.5,3.,3.5]:
        b12,n12=driven_box(12,omega,tau,g)
        b24,n24=driven_box(24,omega,tau,g)
        first=pulse_amplitude(omega,tau,g)
        difference=abs(abs(b12[1])**2-abs(b24[1])**2)
        assert difference<2e-9
        assert abs(b24[1]-first)<=remainder+2e-9
        assert abs(abs(b24[1])**2-abs(first)**2)<=2*abs(first)*remainder+remainder**2+2e-9
        checks.append({"omega_star":omega,"P2_N12":float(abs(b12[1])**2),
                       "P2_N24":float(abs(b24[1])**2),"P2_first_order":float(abs(first)**2),
                       "N12_N24_weight_difference":float(difference),
                       "amplitude_difference":float(abs(b24[1]-first)),
                       "rhs_evaluations":[n12,n24]})
    fig,ax=plt.subplots(figsize=(6.8,6.6),layout="constrained")
    ax.fill_between(frequencies,np.maximum(0,weights-weight_bounds),weights+weight_bounds,
                     color="#73c5f4",alpha=.22,label="Full-model perturbation bound")
    ax.plot(frequencies,weights,color="#73c5f4",lw=2.5,label="Both first-order frequency terms")
    ax.scatter([c["omega_star"] for c in checks],[c["P2_N24"] for c in checks],
                color="#e8b86b",marker="x",s=70,label="24-mode numerical checks",zorder=3)
    ax.set(xlabel="Ω* = ℏ Ω / E₁",ylabel="Second-mode weight",
           title="A finite resonant pulse",xlim=(1.8,4.2))
    ax.legend(fontsize=12,loc="upper center",bbox_to_anchor=(.5,-.24))
    ax.grid(alpha=.18)
    stem=FIGURES/"ch13-pulse"
    fig.savefig(stem.with_suffix(".svg"),bbox_inches="tight",pad_inches=.2)
    fig.savefig(stem.with_suffix(".png"),dpi=160,bbox_inches="tight",pad_inches=.2)
    plt.close(fig)
    return {"id":"13.4","file":str(stem.with_suffix(".svg")),
            "model":"Real cosine field, dipole coupling in Dirichlet interval",
            "variables":"Omega*=hbar*Omega/E1; tau=E1*t/hbar; g=epsilon*q*E0*L/E1",
            "pulse_tau":tau,"g":g,"r":r,"norm_remainder_bound":float(remainder),
            "points":len(frequencies),"finite_basis_checks":checks,
            "qualification":"Shaded error bound pertains to the full bounded model; finite-basis dots are numerical cross-checks, not exact full-system solutions"}


results["figures"].append(draw_oscillator())
box=draw_box();box["id"]="13.2";results["figures"].append(box)
results["figures"].append(draw_perturbation())
results["figures"].append(draw_pulse())
a=np.diag(np.sqrt(np.arange(1,8)),1)
defect=a@[email omitted]([1]*7+[-7])
results["finite_commutator_max_error"]=float(np.max(abs(defect)))
assert results["finite_commutator_max_error"]<4e-15
OUTPUT.write_text(json.dumps(results, indent=2)+"\n", encoding="utf-8")
print(json.dumps(results, indent=2))
