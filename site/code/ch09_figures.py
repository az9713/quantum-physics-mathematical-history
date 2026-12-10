from pathlib import Path
import json, math, hashlib, platform
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "figures"
RES = ROOT / "research"
OUT.mkdir(exist_ok=True)
BG, FG, MUTED = "#11161c", "#e8edf3", "#b0bdcb"
GOLD, BLUE, ROSE = "#dec48e", "#a9d8ef", "#e6a7bd"
plt.rcParams.update({"figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG,
    "text.color": FG, "axes.labelcolor": FG, "xtick.color": MUTED, "ytick.color": MUTED,
    "axes.edgecolor": MUTED, "font.family": "DejaVu Serif", "font.size": 11,
    "svg.fonttype": "none", "axes.titlepad": 14})
results = {"environment": {"python": platform.python_version(), "numpy": np.__version__,
    "matplotlib": matplotlib.__version__},
    "constants_SI": {"h": 6.62607015e-34, "c": 299792458., "e": 1.602176634e-19,
                     "electron_mass": 9.1093837139e-31},
    "mass_source": "2022 CODATA electron mass; exact SI h,c,e"}
h, c, e, m = results["constants_SI"].values()
hb = h / (2*np.pi)
def wavelength(U):
    return h / np.sqrt(2*m*e*U) / np.sqrt(1+e*U/(2*m*c*c))
lam54 = wavelength(54.)
angle_lam = 2.15e-10*np.sin(np.deg2rad(50.))
lam_nr54 = h/np.sqrt(2*m*e*54.)
lamfilm = wavelength(13800.)
rings = np.array([.003, .005, .0067])
theta_rings = np.arctan(rings/.1)
ds = lamfilm/(2*np.sin(theta_rings/2))
results["measurements_recomputed"] = {
    "nickel_inputs": {"U_V": 54., "colatitude_deg": 50., "row_spacing_m": 2.15e-10},
    "lambda54_A": float(lam54/1e-10), "lambda_angle_A": float(angle_lam/1e-10),
    "angle_minus_voltage_percent": float(100*(angle_lam/lam54-1)),
    "relativistic_wavelength_correction_percent54": float(100*(lam54/lam_nr54-1)),
    "film_U_V": 13800., "film_distance_m": .1, "film_radii_m": rings.tolist(),
    "film_lambda_A": float(lamfilm/1e-10), "film_deflection_deg": np.rad2deg(theta_rings).tolist(),
    "conditional_film_d_A": (ds/1e-10).tolist(),
    "plane_row_prediction_deg54": float(np.rad2deg(np.arcsin(lam54/2.15e-10)))}
beta=.6
gamma=1/np.sqrt(1-beta*beta)
assert abs(gamma-1.25)<1e-14
fig, axs=plt.subplots(1,2,figsize=(12,4.8),layout="constrained")
ax=axs[0]
xx=np.linspace(0,22,200)
for n in range(-2,5):
    tt=beta*xx+2*np.pi*n/gamma
    ax.plot(xx,tt,color=BLUE,alpha=.6,lw=1.3)
tt=np.linspace(0,18,200)
ax.plot(beta*tt,tt,color=GOLD,lw=2.6,label=r"body $X=\beta T$")
ax.plot(tt,tt,"--",color=MUTED,lw=1,label="light slope")
ax.set(xlim=(0,22),ylim=(0,18),xlabel=r"$X=\omega_0x/c$",ylabel=r"$T=\omega_0t$",
       title=r"Phase contours: $\gamma(T-\beta X)=2\pi n$, $\beta=0.6$")
ax.legend(loc="lower right",fontsize=10)
b=np.linspace(0,.95,400);g=1/np.sqrt(1-b*b)
axs[1].plot(b,g,color=BLUE,lw=2,label=r"wave: $\omega/\omega_0=\gamma$")
axs[1].plot(b,1/g,color=GOLD,lw=2,label=r"clock along path: $1/\gamma$")
axs[1].set(xlabel=r"$v/c$",ylabel="coordinate-time phase rate / rest rate",
           title="Different derivatives of one scalar phase")
axs[1].legend(loc="upper left",fontsize=10)
fig.savefig(OUT/"ch09-phase.svg",bbox_inches="tight",pad_inches=.15);plt.close(fig)

k0, sk=.75,.08
wc=np.sqrt(1+k0*k0);vg=k0/wc;D=wc**-3
q=np.linspace(-12*sk,12*sk,48001)
w=np.exp(-q*q/(2*sk*sk))/(np.sqrt(2*np.pi)*sk)
exact=np.sqrt(1+(k0+q)**2);quadratic=wc+vg*q+.5*D*q*q
times=np.linspace(0,160,161)
errs=np.array([np.sqrt(np.trapezoid(w*np.abs(np.exp(-1j*(exact-quadratic)*t)-1)**2,q)) for t in times])
bound=np.sqrt(15)*times*sk**3/2
assert np.all(errs<=bound+1e-13)
q2=q[::2];w2=w[::2];ex2=exact[::2];qu2=quadratic[::2]
err2=np.array([np.sqrt(np.trapezoid(w2*np.abs(np.exp(-1j*(ex2-qu2)*t)-1)**2,q2)) for t in times])
assert np.max(np.abs(err2-errs))<1e-11
fig,axs=plt.subplots(1,2,figsize=(12,4.8),layout="constrained")
x=np.linspace(-50,160,3200)
for t,col in zip([0,80,160],[GOLD,BLUE,ROSE]):
    z=2*D*sk*sk*t;y=x-vg*t
    density=np.sqrt(2*sk*sk/np.pi)/np.sqrt(1+z*z)*np.exp(-2*sk*sk*y*y/(1+z*z))
    assert abs(np.trapezoid(density,x)-1)<2e-5
    axs[0].plot(x,density,color=col,lw=2,label=rf"$T={t}$")
axs[0].set(xlabel=r"$X$ ($c=\omega_0=1$)",ylabel=r"$|\psi_{\rm q}|^2$",
           title=r"$k_0=0.75,\ \sigma_k=0.08,\ v_g=0.6$")
axs[0].legend(fontsize=10)
axs[1].plot(times,errs,color=BLUE,lw=2,label="exact norm difference")
axs[1].plot(times,bound,color=GOLD,lw=2,ls="--",label="uniform Taylor bound")
axs[1].set(xlabel=r"$T$",ylabel="amplitude norm",title="Quadratic packet vs. relativistic dispersion")
axs[1].legend(fontsize=10)
fig.savefig(OUT/"ch09-packet.svg",bbox_inches="tight",pad_inches=.15);plt.close(fig)
results["packet"]={"units":"c=omega0=1","k0":k0,"sigma_k":sk,"vg":vg,"D":D,
    "t160_error":float(errs[-1]),"t160_bound":float(bound[-1]),
    "quadrature_change":float(np.max(np.abs(errs-err2))),
    "spectral_mass":float(np.trapezoid(w,q))}

fig,axs=plt.subplots(1,3,figsize=(13,4.4),layout="constrained")
ang=np.linspace(0,2*np.pi,1201)
for ax,n in zip(axs[:2],[3,3.4]):
    rr=1+.18*np.cos(n*ang)
    ax.plot(np.cos(ang),np.sin(ang),color=MUTED,lw=.8,ls="--")
    ax.plot(rr*np.cos(ang),rr*np.sin(ang),color=GOLD if n==3 else ROSE,lw=2)
    ax.scatter([rr[0],rr[-1]],[0,0],color=[BLUE,ROSE],s=35,zorder=4)
    ax.set_aspect("equal");ax.set(xlim=(-1.3,1.3),ylim=(-1.3,1.3))
    ax.set_axis_off()
    ax.set_title(rf"phase winding $n={n}$")
    ax.text(0,-1.3,"periodic" if n==3 else "endpoint mismatch",ha="center",color=MUTED)
ax=axs[2]
for nx in range(1,6):
    for ny in range(1,6):
        inside=nx*nx+ny*ny+1<=4.5**2
        ax.scatter(nx,ny,color=GOLD if inside else MUTED,s=25)
a=np.linspace(0,np.pi/2,100);rr=np.sqrt(4.5**2-1)
ax.plot(rr*np.cos(a),rr*np.sin(a),color=BLUE)
ax.set(xlim=(0,5.5),ylim=(0,5.5),xlabel=r"$n_x$",ylabel=r"$n_y$",
       title=r"Box lattice slice $n_z=1$, $|\boldsymbol{n}|\leq4.5$")
ax.set_aspect("equal")
fig.savefig(OUT/"ch09-cycles.svg",bbox_inches="tight",pad_inches=.15);plt.close(fig)
results["phase_cycle"]={"integer_n":3,"trial_n":3.4,"trial_endpoint_phase_mismatch_rad":float(2*np.pi*.4)}

fig,axs=plt.subplots(1,2,figsize=(12,4.8),layout="constrained")
ax=axs[0];theta=np.deg2rad(50)
ax.axhline(0,color=MUTED);ax.axvline(0,color=MUTED,lw=.7,ls="--")
ax.annotate("",xy=(0,0),xytext=(0,1.65),arrowprops={"arrowstyle":"->","color":GOLD,"lw":2.5})
ax.annotate("",xy=(1.65*np.sin(theta),1.65*np.cos(theta)),xytext=(0,0),
            arrowprops={"arrowstyle":"->","color":BLUE,"lw":2.5})
ax.text(-.8,1.35,r"$\boldsymbol{k}_i=-k\boldsymbol{e}_z$",color=GOLD)
ax.text(.95,1.35,r"$\boldsymbol{k}_f$",color=BLUE)
aa=np.linspace(0,theta,100)
ax.plot(.7*np.sin(aa),.7*np.cos(aa),color=ROSE)
ax.text(.3,.78,r"$\Theta$",color=ROSE)
for j in range(-2,3):ax.scatter(j*.6,0,color=GOLD,s=25)
ax.text(-1.6,-.26,"surface rows (schematic spacing)",fontsize=10)
ax.text(-1.5,-.65,r"propagation deflection $=\pi-\Theta$",fontsize=11)
ax.text(-.25,1.78,r"$+\boldsymbol{e}_z$",fontsize=10)
ax.set(xlim=(-1.8,1.8),ylim=(-.85,1.95),title="Normal-incidence geometry")
ax.set_aspect("equal");ax.axis("off")
deg=np.linspace(20,85,7000)
delta=2*np.pi*2.15e-10*np.sin(np.deg2rad(deg))/lam54
dw=(delta+np.pi)%(2*np.pi)-np.pi
for n,col in zip([4,12,32],[GOLD,BLUE,ROSE]):
    intensity=(np.sinc(n*dw/(2*np.pi))/np.sinc(dw/(2*np.pi)))**2
    axs[1].plot(deg,intensity,color=col,lw=1.7,label=rf"$N={n}$")
axs[1].axvline(50,color=MUTED,ls=":",lw=1,label=r"quoted $\Theta=50^\circ$")
axs[1].set(xlabel=r"colatitude $\Theta$ (degrees)",ylabel=r"$I_N/(N^2I_1)$",
           title="Finite coherent rows; nominal 54 V wavelength",ylim=(-.02,1.04))
axs[1].legend(fontsize=9)
fig.savefig(OUT/"ch09-diffraction.svg",bbox_inches="tight",pad_inches=.15);plt.close(fig)

ts=m/(2*hb*(1e8)**2)
results["worked_examples"]={"electron_packet_sigma_k_per_m":1e8,"initial_sigma_x_m":1/(2e8),
 "width_doubling_time_s":float(np.sqrt(3)*ts),
 "clock_beta06":{"gamma":gamma,"wave_rate":gamma,"clock_rate":1/gamma,
                 "phase_velocity_over_c":1/.6,"group_velocity_over_c":.6},
 "nickel_one_degree_fractional_angle_change":float(1/np.tan(np.deg2rad(50))*np.pi/180),
 "film_smallangle_d_relative_error":((lamfilm*.1/rings)/ds-1).tolist()}

results["worked_examples"].update({"clock_spatial_rate_beta06":gamma*.6**2,"lambda_over_compton_beta06":1/(gamma*.6),"NR_bound_eps01_T1000":1000*.1**4/8,"torus_test_phase_cycles":[.4,.6,1.]})

if __name__=="__main__":
    (RES/"ch09-results.json").write_text(json.dumps(results,indent=2),encoding="utf-8")
    print(json.dumps(results,indent=2))
