"""Finite C31 model checks and quantitative figures; author evidence, not proof."""
from pathlib import Path
import sys, json, hashlib, platform
import numpy as np
import scipy
from scipy.linalg import eigh
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1]
np.random.seed(310031)
def annihilator(m,j):
    a=np.zeros((1<<m,1<<m))
    for b in range(1<<m):
        if b>>j&1:a[b^(1<<j),b]=(-1)**((b&((1<<j)-1)).bit_count())
    return a
def hubbard(n,edges,t,U,N):
    c=[annihilator(2*n,j) for j in range(2*n)]
    dim=1<<(2*n)
    H=np.zeros((dim,dim)); T=H.copy()
    for i,j in edges:
        for s in [0,1]:
            a=c[2*i+s].T@c[2*j+s]
            T-=t*(a+a.T)
    H=T.copy()
    for i in range(n):
        nu=c[2*i].T@c[2*i];nd=c[2*i+1].T@c[2*i+1]
        H+=U*nu@nd
    ids=[b for b in range(dim) if b.bit_count()==N]
    p=[j for j,b in enumerate(ids) if all(((b>>(2*i))&3).bit_count()==1 for i in range(n))]
    q=[j for j in range(len(ids)) if j not in p]
    return H[np.ix_(ids,ids)],T[np.ix_(ids,ids)],p,q
def spin_graph(n,edges,J=1,shift=False):
    H=np.zeros((1<<n,1<<n))
    for b in range(1<<n):
        for i,j in edges:
            same=(b>>i&1)==(b>>j&1)
            H[b,b]+=J*(.25 if same else -.25)
            if not same:H[b^(1<<i)^(1<<j),b]+=.5*J
            if shift:H[b,b]-=.25*J
    return H
def ligand(t,D=3.,Ud=8.,Up=4.):
    dp=2*D+Up
    S=np.diag([0.,D,Ud,dp])
    for j,val in [(0,-np.sqrt(2)*t),(2,-np.sqrt(2)*t),(3,-2*t)]:
        S[1,j]=S[j,1]=val
    T=np.array([[0.,-np.sqrt(2)*t],[-np.sqrt(2)*t,D]])
    es=eigh(S,eigvals_only=True)[0];et=eigh(T,eigvals_only=True)[0]
    return et-es,4*t**4/D**2*(1/Ud+2/dp),es,et
def hund(t,D=3.,Dp=8.,K=1.):
    out=[]
    for da in [Dp-K,Dp+K]:
        H=np.diag([0.,D,da]);H[0,1]=H[1,0]=H[1,2]=H[2,1]=-np.sqrt(2)*t
        out.append(eigh(H,eigvals_only=True)[0])
    return out[0]-out[1],-4*t**4/D**2*(1/(Dp-K)-1/(Dp+K))
checks={}
# Direct CAR in 6 modes.
c=[annihilator(6,j) for j in range(6)]
checks["CAR_max"]=max(np.linalg.norm(a@b.T+b.T@a-(np.eye(64) if i==j else 0))
 for i,a in enumerate(c) for j,b in enumerate(c))
rows=[]
for n,edges in [(2,[(0,1)]),(3,[(0,1),(1,2)])]:
 for t in [.02,.05,.1,.2]:
    H,T,p,q=hubbard(n,edges,t,1.,n)
    K=-T[np.ix_(p,q)]@T[np.ix_(q,p)]
    spin=spin_graph(n,edges,4*t*t,True)
    e=eigh(H,eigvals_only=True)[:len(p)];mu=eigh(K,eigvals_only=True)
    v=np.linalg.norm(T,2);err=max(abs(e-mu))
    bound=v**3/(1-v)**2 if v<.5 else None
    assert max(abs(eigh(K,eigvals_only=True)-eigh(spin,eigvals_only=True)))<1e-13
    if bound is not None:assert err<=bound+1e-13
    rows.append(dict(sites=n,t_over_U=t,normT=v,error=err,bound=bound,exact_low=e.tolist(),effective=mu.tolist()))
checks["hubbard"]=rows
checks["ligand"]=[dict(t=t,exact=ligand(t)[0],fourth=ligand(t)[1]) for t in [.02,.05,.1,.2,.4]]
checks["hund"]=[dict(t=t,exact=hund(t)[0],fourth=hund(t)[1]) for t in [.02,.05,.1,.2,.4]]
# Explicit four-site bipartite valence bonds, arrows A={0,2}->B={1,3}.
def vb(pairs,n=4):
 v=np.zeros(1<<n)
 for b in range(1<<n):
  coeff=1.
  for a,z in pairs:
   ba,bz=(b>>a)&1,(b>>z)&1
   coeff*=0 if ba==bz else (1 if ba==0 else -1)/np.sqrt(2)
  v[b]=coeff
 return v
va=vb([(0,1),(2,3)]);vb_=vb([(0,3),(2,1)])
psi=(va+vb_)/np.sqrt(3);H4=spin_graph(4,[(0,1),(1,2),(2,3),(3,0)])
checks["rvb"]=dict(overlap=float(va@vb_),norm=float(psi@psi),energy=float(psi@H4@psi),
 residual=float(np.linalg.norm(H4@psi+2*psi)),cross=float(va@H4@vb_),
 exact_ground=float(eigh(H4,eigvals_only=True)[0]))
assert checks["rvb"]["residual"]<1e-13
# Midpoint Brillouin quadrature; no singular nodes, multiple resolutions.
sw=[]
for d,grids in [(1,[256,512,1024,2048]),(2,[100,200,400,800]),(3,[40,80,120,160])]:
 for L in grids:
  ks=2*np.pi*(np.arange(L)+.5)/L-np.pi
  cs=np.cos(ks)
  if d==1:g=cs
  elif d==2:g=(cs[:,None]+cs[None,:])/2
  else:g=(cs[:,None,None]+cs[None,:,None]+cs[None,None,:])/3
  root=np.sqrt(np.maximum(1-g*g,0))
  sw.append(dict(d=d,L=L,I=float(root.mean()),delta=float(.5*(1/root-1).mean())))
checks["spinwave_midpoint"]=sw
# CAS exact coefficient identities.
import sympy as sp
x,D,Ud,Dp=sp.symbols("x D Ud Dp",positive=True)
a,b=sp.symbols("a b")
E=a*x+b*x*x
den=E-D-2*x/(E-Ud)-4*x/(E-Dp)
poly=sp.series(E*den-2*x,x,0,3).removeO().expand()
aa=sp.solve(poly.coeff(x,1),a)[0]
bb=sp.solve(poly.coeff(x,2).subs(a,aa),b)[0]
assert sp.simplify(aa+2/D)==0
assert sp.simplify(bb-(4/D**3-4/(D**2*Ud)-8/(D**2*Dp)))==0
checks["symbolic"]={"singlet_t2":str(aa),"singlet_t4":str(bb),"residual":"0"}
# Publication figures, labels separate from data.
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":10,"text.color":"#e1e9ef",
 "axes.labelcolor":"#e1e9ef","xtick.color":"#e1e9ef","ytick.color":"#e1e9ef",
 "axes.edgecolor":"#8295a3","axes.facecolor":"#101a23","figure.facecolor":"#101a23",
 "svg.fonttype":"none","svg.hashsalt":"ch31","savefig.facecolor":"#101a23"})
figs={}
def finish(fig,name):
 fig.canvas.draw()
 renderer=fig.canvas.get_renderer()
 for axes in fig.axes:
  legend=axes.get_legend()
  if legend is not None:
   assert legend.get_window_extent(renderer).y0>=axes.get_window_extent(renderer).y1-1
 fig.savefig(ROOT/"figures"/name,format="svg",metadata={"Date":None})
 plt.close(fig)
 p=ROOT/"figures"/name
 figs[name]={"sha256":hashlib.sha256(p.read_bytes()).hexdigest(),"units":"Dimensionless energy ratios in declared finite models","code":"code/ch31_compute.py"}
fig,ax=plt.subplots(1,2,figsize=(9,3.8),layout="constrained")
ts=np.linspace(.001,.35,350)
gap=8*ts**2/(np.sqrt(1+16*ts**2)+1)
ax[0].plot(ts,gap/(4*ts**2),color="#5ed8cc",label="exact dimer / leading")
ax[0].plot(ts,1-4*ts**2,"--",color="#f6c86d",label="through fourth order")
ax[0].set(xlabel="hopping |t| / U",ylabel="exchange ratio",ylim=(.5,1.04))
ax[1].semilogy(ts,gap**2,color="#ef96a5",label="absolute exchange error / U")
ax[1].semilogy(ts,16*ts**4,"--",color="#f6c86d",label="proved upper bound")
ax[1].set(xlabel="hopping |t| / U",ylabel="error in units U")
for a in ax:a.grid(alpha=.18);a.legend(loc="upper center",bbox_to_anchor=(.5,1.26),frameon=False,fontsize=8)
finish(fig,"ch31-dimer.svg")
fig,ax=plt.subplots(1,2,figsize=(9,3.8),layout="constrained")
ts=np.linspace(.01,.5,150)
ax[0].plot(ts,[ligand(t)[0]/ligand(t)[1] for t in ts],color="#5ed8cc",label="shared ligand orbital")
ax[1].plot(ts,[hund(t)[0]/hund(t)[1] for t in ts],color="#ef96a5",label="distinct orbitals + Hund splitting")
for a in ax:
 a.axhline(1,color="#f6c86d",ls="--",lw=1)
 a.set(xlabel="metal\u2013ligand hopping t (energy units)",ylabel="exact exchange / fourth order")
 a.grid(alpha=.18);a.legend(loc="upper center",bbox_to_anchor=(.5,1.2),frameon=False,fontsize=8)
finish(fig,"ch31-ligand.svg")
fig,ax=plt.subplots(1,2,figsize=(9,3.8),layout="constrained")
q=np.linspace(0,np.pi,400);g=(1+np.cos(q))/2
ax[0].plot(q/np.pi,np.sqrt(1-g*g),color="#5ed8cc")
ax[0].set(xlabel="square-lattice path k = (q,0), q / \u03c0",ylabel="magnon energy / (4 J S)")
for d,color in [(1,"#ef96a5"),(2,"#5ed8cc"),(3,"#f6c86d")]:
 data=[x for x in sw if x["d"]==d]
 ax[1].plot([r["L"] for r in data],[r["delta"] for r in data],"o-",color=color,label=f"dimension {d}")
ax[1].set(xscale="log",xlabel="midpoint grid points per direction",ylabel="zero-point spin reduction")
ax[1].legend(loc="upper center",bbox_to_anchor=(.5,1.24),ncol=3,frameon=False,fontsize=8)
for a in ax:a.grid(alpha=.18)
finish(fig,"ch31-spinwave.svg")
checks["environment"]={"python":platform.python_version(),"numpy":np.__version__,"scipy":scipy.__version__,"sympy":sp.__version__,"matplotlib":matplotlib.__version__,"precision":"binary64; symbolic exact","seed":310031,"tolerance":1e-13}
checks["figures"]=figs
(ROOT/"code"/"ch31-results.json").write_text(json.dumps(checks,indent=2),encoding="utf-8")
print(json.dumps(checks,indent=2))
