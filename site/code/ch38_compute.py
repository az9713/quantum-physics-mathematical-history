"""C38 exact finite checks, phase-space quadratures and reproducible quantitative SVGs."""
from pathlib import Path
import json,hashlib,platform
import numpy as np
import scipy
from scipy.integrate import quad
from scipy.special import loggamma,erf
import mpmath as mp
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1]
mp.mp.dps=55
rng=np.random.default_rng(380038)
I2=np.eye(2);Z2=np.zeros((2,2));I4=np.eye(4)
sigma=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.diag([1.,-1.])]
alpha=[np.block([[Z2,s],[s,Z2]]) for s in sigma]
beta=np.diag([1.,1.,-1.,-1.])
gamma5=np.block([[Z2,I2],[I2,Z2]])
C=(I4-gamma5)/np.sqrt(2)
def dot_alpha(p):return sum(x*a for x,a in zip(p,alpha))
traces=[]
for trial in range(40):
 p=rng.normal(size=3);q=rng.normal(size=3);m=1.;mu=.3
 E=np.sqrt(p@p+m*m);eps=np.sqrt(q@q+mu*mu)
 Pe=(I4+(dot_alpha(p)+m*beta)/E)/2
 Pv=(I4+(dot_alpha(q)-mu*beta)/eps)/2
 tv=np.trace(Pe@Pv).real;tc=np.trace(Pe@C@[email omitted]().T).real
 ev=abs(tv-(1+(p@q-m*mu)/(E*eps)))
 ec=abs(tc-(1+p@q/(E*eps)))
 assert max(ev,ec)<3e-15
 traces.append(dict(vector_residual=ev,chiral_residual=ec))
checks={"spin_trace_trials":traces}
assert np.linalg.norm(C@[email omitted]().T)<1e-15
checks["chiral_mass_term_residual"]=float(np.linalg.norm(C@[email omitted]().T))
# Finite all-species CAR star model, and exact two-level probability.
def ann(m,j):
 a=np.zeros((1<<m,1<<m))
 for b in range(1<<m):
  if (b>>j)&1:a[b^(1<<j),b]=(-1)**((b&((1<<j)-1)).bit_count())
 return a
cs=[ann(4,j) for j in range(4)]
checks["CAR_max"]=max(np.linalg.norm(a@b.T+b.T@a-(np.eye(16) if i==j else 0)) for i,a in enumerate(cs) for j,b in enumerate(cs))
assert checks["CAR_max"]==0
for t in np.linspace(0,10,31):
 H=np.array([[0,.2],[.2,0.]])
 from scipy.linalg import expm
 prob=abs(expm(-1j*H*t)[1,0])**2
 assert abs(prob-np.sin(.2*t)**2)<1e-14
checks["two_level_trials"]=31
# Kernel Gaussian test: analytic expression and independent scalar quadrature.
kernel=[]
for t in [.2,1.,3.,10.]:
 f=lambda x:(t if x==0 else 4*np.sin(t*x/2)**2/(t*x*x))*np.exp(-x*x/2)
 numeric=quad(f,-12,12,epsabs=2e-12,limit=400)[0]
 exact=2*np.pi*erf(t/np.sqrt(2))-2*np.sqrt(2*np.pi)*(-np.expm1(-t*t/2))/t
 assert abs(numeric-exact)<3e-12
 kernel.append(dict(t=t,integral=numeric,analytic=exact,residual=abs(numeric-exact)))
checks["Gaussian_kernel"]=kernel
# Leading point density in the stated factor-four convention.
def logF(E,g,R=.02,m=1.):
 if g==0:return 0.
 p=np.sqrt(max(E*E-m*m,0))
 if p==0:return np.inf if g>0 else -np.inf
 gam=np.sqrt(1-g*g);eta=g*E/p
 return np.log(4)+2*(gam-1)*np.log(2*p*R)+np.pi*eta+2*loggamma(gam+1j*eta).real-2*loggamma(2*gam+1).real
def pF(E,g,R=.02,m=1.):
 p=np.sqrt(max(E*E-m*m,0))
 if g==0:return p
 if p==0:return 0.  # Isolated quadrature endpoint value; no threshold-limit assertion.
 return np.exp(np.log(p)+logF(E,g,R,m))
def spectrum(E,g=0.,mu=0.,E0=4.,m=1.,R=.02):
 eps=E0-E
 if E<m or eps<mu:return 0.
 return pF(E,g,R,m)*E*eps*np.sqrt(max(eps*eps-mu*mu,0))
norms=[]
for g,mu in [(0,0),(.25,0),(.25,.3)]:
 val,err=quad(lambda E:spectrum(E,g,mu),1,4-mu,epsabs=2e-10,epsrel=2e-11,limit=300)
 norms.append(dict(g=g,mu=mu,E0=4,m=1,R=.02,total_weight=val,quad_error=err))
checks["spectrum_integrals"]=norms
# Original formula44 integral vs46 using high precision and direct quadrature.
def original_integral(x):
 x=mp.mpf(str(x));W=mp.sqrt(1+x*x)
 I1=mp.mpf(2)/3*(W-1)-x*x/3+x**4/12
 I2=-x/4-x**3/12+x**5/30+W/4*mp.asinh(x)
 val=I1+mp.mpf(".355")*I2
 direct=mp.quad(lambda y:(y+mp.mpf(".355")*y*y)*(W-mp.sqrt(1+y*y))**2,[0,x])
 assert abs(val-direct)<mp.mpf("1e-48")
 return float(val),float(abs(val-direct))
checks["original_integrals"]=[dict(x=x,F=original_integral(x)[0],residual=original_integral(x)[1]) for x in range(1,8)]
# Small-Q plane-wave rate asymptotics.
small=[]
for Q in [.001,.01,.05]:
 exact=quad(lambda T:np.sqrt(T*(T+2))*(1+T)*(Q-T)**2,0,Q,epsabs=1e-22)[0]
 leading=16*np.sqrt(2)/105*Q**3.5
 corrected=leading*(1+5*Q/12)
 small.append(dict(Q=Q,exact=exact,leading=leading,first_correction=corrected,relative_leading_error=exact/leading-1))
checks["nonrelativistic_rates"]=small
# Selected charged-shell interior ODE, and exterior normalized solution evaluation.
from scipy.integrate import solve_ivp
from scipy.special import spherical_jn
shell=[]
g=.6;R=.02;E=2.;p=np.sqrt(E*E-1);eta=g*E/p;zeta=g/p
for kappa in [-1,1]:
 Ep=E+g/R;k=np.sqrt(Ep*Ep-1)
 def inner(r):
  if kappa==-1:return np.array([r*spherical_jn(0,k*r),-k/(Ep+1)*r*spherical_jn(1,k*r)])
  return np.array([r*spherical_jn(1,k*r),k/(Ep+1)*r*spherical_jn(0,k*r)])
 y0=inner(R)
 def rhs(r,y):return np.array([-kappa*y[0]/r+(E+1+g/r)*y[1],kappa*y[1]/r+(1-E-g/r)*y[0]])
 # Scale r by p for comparable oscillation lengths.
 radii=[100/p,200/p,400/p]
 sol=solve_ivp(rhs,(R,radii[-1]),y0,rtol=2e-11,atol=2e-13,t_eval=radii,method="DOP853",max_step=.3/p)
 assert sol.success
 Ds=[]
 for r,y in zip(sol.t,sol.y.T):
  G,F=y;u=(G/np.sqrt(E+1)-1j*F/np.sqrt(E-1))/2
  D=u*np.exp(-1j*(p*r+eta*np.log(2*p*r)));Ds.append(D)
  c=abs(-kappa+1j*zeta);bnd=3*c/(p*r);Ar=6*c*c/(p*r)
  shell.append(dict(kappa=kappa,outer_radius=r,surface_raw=y0.tolist(),outgoing_D_real=D.real,outgoing_D_imag=D.imag,amplitude_absolute=abs(D),relative_vector_tail_bound=2*bnd+2*np.expm1(Ar),ODE_solver_rtol=2e-11,ODE_solver_atol=2e-13))
checks["charged_shell_outgoing_samples"]=shell
# Reproducible figures; all labels above data, stable IDs and no timestamps.
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":10,"text.color":"#e1e9ef",
"axes.labelcolor":"#e1e9ef","xtick.color":"#e1e9ef","ytick.color":"#e1e9ef",
"axes.edgecolor":"#8295a3","axes.facecolor":"#101a23","figure.facecolor":"#101a23",
"svg.fonttype":"none","svg.hashsalt":"ch38","savefig.facecolor":"#101a23"})
figs={}
def finish(fig,name):
 fig.canvas.draw();renderer=fig.canvas.get_renderer()
 for ax in fig.axes:
  ax.grid(alpha=.18)
  legend=ax.get_legend()
  if legend is not None:assert legend.get_window_extent(renderer).y0>=ax.get_window_extent(renderer).y1-1
 fig.savefig(ROOT/"figures"/name,format="svg",metadata={"Date":None})
 plt.close(fig);path=ROOT/"figures"/name
 figs[name]={"sha256":hashlib.sha256(path.read_bytes()).hexdigest(),"code":"code/ch38_compute.py"}
col=["#5ed8cc","#ef96a5","#f6c86d","#a9b8ff"]
fig,ax=plt.subplots(1,2,figsize=(9,3.9),layout="constrained")
t=np.linspace(0,10,600)
ax[0].plot(t,np.sin(.2*t)**2,color=col[0],label="exact resonant pair")
ax[0].plot(t,(.2*t)**2,"--",color=col[1],label="first-order probability")
ax[0].set(xlabel="time (inverse energy units)",ylabel="transition probability / perturbative weight",ylim=(0,4.1))
ts=np.geomspace(.1,50,500)
vals=2*np.pi*erf(ts/np.sqrt(2))-2*np.sqrt(2*np.pi)*(-np.expm1(-ts*ts/2))/ts
ax[1].plot(ts,vals/(2*np.pi),color=col[0],label="Gaussian-tested kernel / 2 pi")
ax[1].axhline(1,color=col[2],ls="--")
ax[1].set(xscale="log",xlabel="time (inverse energy units)",ylabel="normalized kernel integral",ylim=(0,1.05))
for a in ax:a.legend(loc="upper center",bbox_to_anchor=(.5,1.25),frameon=False,fontsize=8)
finish(fig,"ch38-time.svg")
fig,ax=plt.subplots(1,2,figsize=(9,3.9),layout="constrained")
Es=np.linspace(1+1e-7,4,700)
for (g,mu),color,label,norm in zip([(0,0),(.25,0),(.25,.3)],col,["free, neutral mass 0","Coulomb g=0.25, mass 0","Coulomb g=0.25, mass 0.3"],norms):
 ax[0].plot(Es-1,[spectrum(e,g,mu)/norm["total_weight"] for e in Es],color=color,label=label)
ax[0].set(xlabel="electron kinetic energy T / m",ylabel="unit-area density per T / m")
Es=np.linspace(1.0001,5,600)
for g,color in [(.1,col[0]),(.3,col[1]),(.6,col[2])]:
 ax[1].plot(Es-1,[np.exp(logF(e,g)) for e in Es],color=color,label=f"charge strength g={g}")
ax[1].set(yscale="log",xlabel="electron kinetic energy T / m",ylabel="leading point factor F0, R m=0.02")
for a in ax:a.legend(loc="upper center",bbox_to_anchor=(.5,1.28),frameon=False,fontsize=8)
finish(fig,"ch38-spectrum.svg")
fig,ax=plt.subplots(1,2,figsize=(9,3.9),layout="constrained")
E=np.linspace(3.2,4.05,700);eps=np.maximum(4-E,0)
for mu,color in [(0,col[0]),(.2,col[1]),(.35,col[2])]:
 K=np.sqrt(eps*np.sqrt(np.maximum(eps*eps-mu*mu,0)))*(eps>=mu)
 ax[0].plot(E,K,color=color,label=f"neutral mass / m = {mu}")
ax[0].set(xlabel="electron total energy E / m",ylabel="Kurie ordinate K / m")
Kmix=np.sqrt(.7*eps**2+.3*np.maximum(eps-.35,0)**2)
ax[1].plot(E,eps,color=col[0],label="one massless branch")
ax[1].plot(E,Kmix,color=col[1],label="70/30 branches, excitation 0.35 m")
ax[1].set(xlabel="electron total energy E / m",ylabel="Kurie ordinate K / m")
for a in ax:a.legend(loc="upper center",bbox_to_anchor=(.5,1.25),frameon=False,fontsize=8)
finish(fig,"ch38-endpoint.svg")
fig,ax=plt.subplots(1,2,figsize=(9,3.9),layout="constrained")
x=np.linspace(.03,10,650)
gam=.8;eta=.6*np.sqrt(1+x*x)/x
shape=np.exp(1.6*np.log(x)+np.pi*eta+2*loggamma(gam+1j*eta).real)
approx=4.5*x+1.6*x*x
ax[0].plot(x,shape,color=col[0],label="exact gamma-function shape")
ax[0].plot(x,approx,"--",color=col[1],label="original 4.5 x + 1.6 x^2")
ax[0].set(xlabel="electron momentum x = p / m",ylabel="dimensionless Coulomb shape")
ax[1].plot(x,100*(approx/shape-1),color=col[2],label="approximation relative error")
ax[1].set(xlabel="electron momentum x = p / m",ylabel="relative error (percent)")
for a in ax:a.legend(loc="upper center",bbox_to_anchor=(.5,1.25),frameon=False,fontsize=8)
checks["original_shape_error_percent"]={"min":float(np.min(100*(approx/shape-1))),"max":float(np.max(100*(approx/shape-1))),"x_grid":[.03,10,650],"g":.6}
finish(fig,"ch38-original-shape.svg")
lamE=np.log(2)/5;lamP=np.log(2)/139;tt=2.25
xratio=(lamE-lamP)*3.68/(lamP*np.expm1((lamE-lamP)*tt)*18.3)
checks["EW_TableI_first_row"]={"day":tt,"Po_heat":3.68,"RaE_heat":18.3,"computed_alpha_beta_ratio":xratio,"printed_ratio":15.4,"beta_energy_using_printed_ratio_eV":5.22e6/15.4}
checks["Sargent_to_Fermi_momentum"]={"RaE_Hrho":5500,"AcB_Hrho_less_reliable":2100,"printed_conversion":1700,"dimensionless_RaE":5500/1700,"dimensionless_AcB":2100/1700}
checks["figures"]=figs
checks["environment"]={"python":platform.python_version(),"numpy":np.__version__,"scipy":scipy.__version__,"mpmath":mp.__version__,"matplotlib":matplotlib.__version__,"precision":"binary64 and55decimaldigits","seed":380038}
(ROOT/"research"/"ch38-computed-results.json").write_text(json.dumps(checks,indent=2),encoding="utf-8")
print(json.dumps({"figures":figs,"spectrum_integrals":norms,"original_integrals":checks["original_integrals"],"original_shape_error_percent":checks["original_shape_error_percent"],"status":"All asserted author checks passed"},indent=2))
