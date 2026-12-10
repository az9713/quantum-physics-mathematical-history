from pathlib import Path
from collections import Counter
import itertools, math, json, platform, hashlib
import numpy as np
import mpmath as mp
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT=Path(__file__).resolve().parents[1]
OUT,RES=ROOT/"figures",ROOT/"research"
mp.mp.dps=30
BG,FG,MUTED="#11161c","#e8edf3","#b0bdcb"
GOLD,BLUE,ROSE,GREEN="#dec48e","#a9d8ef","#e6a7bd","#b2d9b5"
plt.rcParams.update({"figure.facecolor":BG,"axes.facecolor":BG,"savefig.facecolor":BG,
"text.color":FG,"axes.labelcolor":FG,"xtick.color":MUTED,"ytick.color":MUTED,
"axes.edgecolor":MUTED,"font.family":"DejaVu Serif","font.size":11,
"svg.fonttype":"none","axes.titlepad":13})
R={"environment":{"python":platform.python_version(),"numpy":np.__version__,
"mpmath":mp.__version__,"matplotlib":matplotlib.__version__},
"constants_SI":{"h":6.62607015e-34,"k_B":1.380649e-23},
"constants_source":"https://www.bipm.org/en/measurement-units/si-defining-constants"}
h,k=R["constants_SI"].values()
z3,z5=float(mp.zeta(1.5)),float(mp.zeta(2.5))
R["zeta"]={"3/2":z3,"5/2":z5,"ratio":z5/z3,"Cv_at_Tc_over_Nk":3.75*z5/z3}

def save(fig,name):
    fig.savefig(OUT/name,format="svg",bbox_inches="tight")
    plt.close(fig)

occ=[x for x in itertools.product(range(4),repeat=3) if sum(x)==3]
occ.sort(reverse=True)
weights=[math.factorial(3)//math.prod(math.factorial(v) for v in x) for x in occ]
hist=Counter(tuple(sorted(x,reverse=True)) for x in occ)
assert len(occ)==math.comb(5,2)==10 and sum(weights)==3**3
assert sorted(hist.values())==[1,3,6]
R["finite_count"]={"G":3,"N":3,"occupations":occ,"labeled_weights":weights,
"occupation_count":len(occ),"labeled_count":sum(weights),"histogram_multiplicities":list(hist.values())}
fig,ax=plt.subplots(figsize=(11,6.4),layout="constrained")
ax.set(xlim=(-.7,6.4),ylim=(-.9,10),xticks=[],yticks=[])
for s in ax.spines.values():s.set_visible(False)
for i,(row,w) in enumerate(zip(occ,weights)):
    yy=9-i
    for j,nj in enumerate(row):
        ax.scatter(j,yy,s=700,facecolor=BG,edgecolor=BLUE,lw=1.5)
        ax.text(j,yy,str(nj),ha="center",va="center",fontsize=13)
    ax.barh(yy,1,left=3,height=.55,color=GOLD)
    ax.barh(yy,w,left=4.2,height=.55,color=ROSE)
    ax.text(3.5,yy,"1",ha="center",va="center",color=BG,fontsize=10)
    ax.text(4.2+w/2,yy,str(w),ha="center",va="center",color=BG,fontsize=10)
ax.text(1,9.8,"occupations of three labeled modes",ha="center")
ax.text(3.5,9.8,"Bose",ha="center",color=GOLD)
ax.text(5.25,9.8,"labeled weight",ha="center",color=ROSE)
ax.text(3.5,-.8,"sum = 10",ha="center",color=GOLD)
ax.text(5.25,-.8,"sum = 27",ha="center",color=ROSE)
ax.set_xlim(-.7,10.6)
save(fig,"ch10-counting.svg")

def g(s,z):
    if z==1:return float(mp.zeta(s))
    return float(mp.polylog(s,mp.mpf(float(z))))

alphas=np.geomspace(1e-4,3,180)
fig,axs=plt.subplots(1,2,figsize=(12,4.9),layout="constrained")
for s,col in [(1.5,BLUE),(2.5,GOLD)]:
    zz=np.r_[np.linspace(0,.95,100),1-np.geomspace(.05,1e-6,70),1.]
    yy=[g(s,z) if z else 0 for z in zz]
    axs[0].plot(zz,yy,color=col,label=fr"$g_{{{s:g}}}(z)$")
    axs[0].scatter([1],[g(s,1)],color=col,s=25)
axs[0].set(xlabel="fugacity z",ylabel="Bose function",title="Finite endpoints in three dimensions")
axs[0].legend()
for s,col in [(.5,ROSE),(1,GREEN),(1.5,BLUE)]:
    yy=[float(mp.polylog(s,mp.exp(-float(a)))) for a in alphas]
    axs[1].loglog(alphas,yy,color=col,label=fr"$g_{{{s:g}}}(e^{{-\alpha}})$")
axs[1].set(xlabel=r"$\alpha=-\ln z$",ylabel="Bose function",title="Infrared divergence when d/2 ≤ 1")
axs[1].legend()
save(fig,"ch10-bose-functions.svg")

def bulk_alpha(t):
    if t<=1:return 0.
    target=z3/t**1.5
    lo,hi=0.,max(2.,math.log(2/target))
    for _ in range(47):
        mid=(lo+hi)/2
        if float(mp.polylog(1.5,mp.exp(-mid)))>target:lo=mid
        else:hi=mid
    return (lo+hi)/2

ts=np.r_[np.linspace(.08,.98,40),1.,np.linspace(1.01,3.,64)]
bulk=[]
for t in ts:
    al=bulk_alpha(float(t))
    z=math.exp(-al)
    u3=z3 if t<=1 else float(mp.polylog(1.5,mp.exp(-al)))
    u5=z5 if t<=1 else float(mp.polylog(2.5,mp.exp(-al)))
    eta=z3/t**1.5
    pr=u5/eta
    cv=3.75*z5/z3*t**1.5 if t<=1 else 3.75*u5/u3-2.25*u3/float(mp.polylog(.5,mp.exp(-al)))
    bulk.append((float(t),al,1-t**1.5 if t<1 else 0,1.5*t*pr,pr,cv))
bulk=np.array(bulk)
R["bulk_curve_columns"]=["T/Tc","-log_z","N0/N","E/(NkTc)","P/(nkT)","Cv/(Nk)"]
R["bulk_curve"]=bulk.tolist()

def degeneracies(cut):
    n=np.arange(-cut,cut+1,dtype=np.int64)**2
    q=(n[:,None,None]+n[None,:,None]+n[None,None,:]).ravel()
    cnt=np.bincount(q)
    inds=np.flatnonzero(cnt)
    return inds[inds>0].astype(float),cnt[inds[inds>0]].astype(float)

def finite_mean(N,t,pair=None,cut_extra=0):
    b=math.pi*(z3/N)**(2/3)/t
    cut=math.ceil(math.sqrt(50/b))+cut_extra
    q,deg=degeneracies(cut) if pair is None else pair
    lo,hi=1e-12,10.
    for _ in range(64):
        al=(lo+hi)/2
        ng=1/math.expm1(al)
        ex=float(np.sum(deg/np.expm1(al+b*q)))
        if ng+ex>N:lo=al
        else:hi=al
    al=(lo+hi)/2
    ng=1/math.expm1(al)
    ex=float(np.sum(deg/np.expm1(al+b*q)))
    tail=6*math.exp(-b*cut**2)/(b*cut)*(1+math.sqrt(math.pi/b))**2
    assert abs((ng+ex)/N-1)<2e-12 and tail/N<1e-15
    return {"N":N,"T_over_Tc":t,"minus_log_z":al,"N0_over_N":ng/N,
    "mean_N_residual":ng+ex-N,"cube_cut":cut,"occupation_tail_bound":tail}

finites=[]
fts=np.linspace(.35,1.65,18)
fig,axs=plt.subplots(1,2,figsize=(12,5),layout="constrained")
tt=np.linspace(.01,1.65,250)
axs[0].plot(tt,np.maximum(1-tt**1.5,0),color=FG,lw=2.5,label="thermodynamic limit")
for N,col in [(100,ROSE),(1000,GOLD),(10000,BLUE)]:
    vals=[finite_mean(N,float(t)) for t in fts]
    finites+=vals
    axs[0].plot(fts,[v["N0_over_N"] for v in vals],"o-",ms=3,color=col,label=f"grand mean N = {N:,}")
    axs[1].plot(fts,[-v["T_over_Tc"]*v["minus_log_z"] for v in vals],"o-",ms=3,color=col,label=f"N = {N:,}")
axs[0].set(xlabel=r"$T/T_c$",ylabel=r"$\overline{N_0}/N$",title="Finite-box rounding of the mean occupation")
axs[0].legend(fontsize=9)
bulk_short=bulk[bulk[:,0]<=1.65]
axs[1].plot(bulk_short[:,0],-bulk_short[:,0]*bulk_short[:,1],color=FG,lw=2.5,label="thermodynamic limit")
axs[1].axhline(0,color=MUTED,lw=.7)
axs[1].set(xlabel=r"$T/T_c$",ylabel=r"$\mu/(k_BT_c)$",title="The finite-volume chemical potential stays negative")
axs[1].legend(fontsize=9)
save(fig,"ch10-condensation.svg")
R["finite_box_curve"]=finites
check=finite_mean(1000,.8)
check2=finite_mean(1000,.8,cut_extra=6)
assert abs(check["N0_over_N"]-check2["N0_over_N"])<3e-14
R["cutoff_crosscheck"]={"base":check,"expanded":check2}

fig,axs=plt.subplots(1,3,figsize=(15,4.8),layout="constrained")
for ax,j,ylabel,title in [
(axs[0],3,r"$E/(Nk_BT_c)$","Energy"),
(axs[1],4,r"$P/(nk_BT)$","Pressure ratio"),
(axs[2],5,r"$C_V/(Nk_B)$","Fixed-density heat capacity")]:
    ax.plot(bulk[:,0],bulk[:,j],color=BLUE,lw=2)
    ax.axvline(1,color=MUTED,lw=.8,ls=":")
    ax.set(xlabel=r"$T/T_c$",ylabel=ylabel,title=title)
axs[0].plot(bulk[:,0],1.5*bulk[:,0],color=GOLD,ls="--",label="classical")
axs[1].axhline(1,color=GOLD,ls="--",label="classical")
axs[2].axhline(1.5,color=GOLD,ls="--",label="classical")
for ax in axs:ax.legend(fontsize=9)
save(fig,"ch10-thermodynamics.svg")

eta_vals=np.linspace(.002,.35,110)
data=[]
coef=1/8+1/(3*math.sqrt(3))
for eta in eta_vals:
    lo,hi=0.,min(float(eta),.999999)
    for _ in range(46):
        mid=(lo+hi)/2
        if g(1.5,mid)>eta:hi=mid
        else:lo=mid
    z=(lo+hi)/2
    pr=g(2.5,z)/eta
    approx=1-eta/(2**2.5)
    bound=coef*eta**2/(1-eta)
    assert abs(pr-approx)<=bound
    data.append((float(eta),z,pr,approx,bound))
data=np.array(data)
fig,axs=plt.subplots(1,2,figsize=(12,5),layout="constrained")
axs[0].fill_between(data[:,0],data[:,3]-data[:,4],data[:,3]+data[:,4],color=GOLD,alpha=.18,label="rigorous error envelope")
axs[0].plot(data[:,0],data[:,2],color=BLUE,lw=2,label="exact bulk pressure")
axs[0].plot(data[:,0],data[:,3],color=GOLD,ls="--",label="first correction")
axs[0].set(xlabel=r"$\eta=n\lambda_T^3$",ylabel=r"$P/(nk_BT)$",title="A controlled dilute approximation")
axs[0].legend(fontsize=9)
mean=np.geomspace(.01,1000,250)
for G,col in [(1,ROSE),(10,GOLD),(100,BLUE)]:
    axs[1].loglog(mean,1+mean/G,color=col,label=f"G = {G}")
axs[1].set(xlabel=r"group mean $\overline{N_G}$",ylabel=r"$\mathrm{Var}(N_G)/\overline{N_G}$",title="Grand-canonical fluctuation enhancement")
axs[1].legend()
save(fig,"ch10-classical-fluctuations.svg")
R["classical_curve_columns"]=["eta","z","P/(nkT)","first_correction","error_bound"]
R["classical_curve"]=data.tolist()

checks=[]
mp.mp.dps=45
for s,z in [(mp.mpf("1.5"),mp.mpf(".3")),(mp.mpf("2.5"),mp.mpf(".9")),(mp.mpf("1.5"),mp.mpf("1"))]:
    integral=mp.quad(lambda x:x**(s-1)/(mp.exp(x)/z-1),[0,1,mp.inf])/mp.gamma(s)
    target=mp.polylog(s,z) if z<1 else mp.zeta(s)
    err=abs(integral-target)
    assert err<mp.mpf("1e-20")
    checks.append({"s":str(s),"z":str(z),"integral":str(integral),"series_function":str(target),"abs_difference":str(err)})
R["integral_crosschecks"]=checks
for z in [.01,.3,.8,.98]:
    eta=g(1.5,z);a=2**-1.5
    if eta<1:
        assert abs(z-eta+a*eta**2)<=(2*a*a+3**-1.5)*eta**3/(1-eta)
        ent=2.5*g(2.5,z)/eta-math.log(z)
        assert abs(ent-(2.5-math.log(eta)))<=3.5*a*eta/(1-eta)
mass,n=1.44316e-25,1e20
Tc=h*h/(2*math.pi*mass*k)*(n/z3)**(2/3)
lam=(z3/n)**(1/3)
eta=.1
lo,hi=0.,eta
for _ in range(65):
    mid=(lo+hi)/2
    if g(1.5,mid)>eta:hi=mid
    else:lo=mid
z=(lo+hi)/2
R["solution_values"]={"chosen_mass_kg":mass,"chosen_density_m-3":n,"Tc_K":Tc,
"lambda_at_Tc_m":lam,"zeta3half":z3,"zeta5half":z5,
"T_half_condensate_fraction":1-.5**1.5,"T_half_E_over_NkTc":1.5*z5/z3*.5**2.5,
"mean_ground1000_z":1000/1001,"mean_ground1000_mu_over_kT":math.log(1000/1001),
"mean_ground1000_relative_sd":math.sqrt(1+1/1000),
"eta_point1_z":z,"eta_point1_pressure_ratio":g(2.5,z)/eta,
"eta_point1_first_correction":1-eta/2**2.5,
"eta_point1_error_bound":coef*eta**2/(1-eta),
"eta_point1_actual_pressure_error":abs(g(2.5,z)/eta-(1-eta/2**2.5))}
R["checks"]={"finite_count":"passed","finite_mean_constraints":"54 roots passed",
"finite_cube_tail_bounds":"all below 1e-15 of target mean N",
"expanded_cutoff":"passed","Bose_integral_independent_quadrature":"3 cases passed <1e-20",
"classical_envelope":"110 values passed; inversion and entropy spot checks passed"}
R["figures"]=[{"file":p.name,"sha256":hashlib.sha256(p.read_bytes()).hexdigest()} for p in sorted(OUT.glob("ch10-*.svg"))]
(RES/"ch10-numerics.json").write_text(json.dumps(R,indent=2),encoding="utf8")
print(json.dumps({"checks":R["checks"],"zeta":R["zeta"],"solution_values":R["solution_values"]},indent=2))
