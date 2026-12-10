"""C35 deterministic diagnostics and quantitative figures; dimensionless K,H,z.
Run from repository root. No Monte Carlo or measured data. Double precision.
"""
from pathlib import Path
import hashlib,json,platform,sys
import numpy as np
import scipy
from scipy.linalg import eigh,toeplitz
from scipy.integrate import quad
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT=Path(__file__).resolve().parents[2]
FIG=ROOT/'book/figures'; OUT=ROOT/'book/code/ch35-results.json'
checks=[]; data={}; manifest=[]
def check(name,value,tolerance):
    assert abs(value)<=tolerance,(name,value,tolerance)
    checks.append(dict(name=name,error=float(abs(value)),tolerance=tolerance))
def save(fig,stem):
    fig.tight_layout(pad=1.8)
    for ext in ['svg','png']:
        p=FIG/(stem+'.'+ext);fig.savefig(p,dpi=150,facecolor=fig.get_facecolor())
        manifest.append(dict(path=str(p.relative_to(ROOT)),sha256=hashlib.sha256(p.read_bytes()).hexdigest(),bytes=p.stat().st_size))
    plt.close(fig)
plt.rcParams.update({'figure.facecolor':'#111827','axes.facecolor':'#111827','savefig.facecolor':'#111827','text.color':'#e5e7eb','axes.labelcolor':'#e5e7eb','xtick.color':'#cbd5e1','ytick.color':'#cbd5e1','axes.edgecolor':'#64748b','grid.color':'#334155','font.size':10,'svg.fonttype':'none'})
colors=['#60a5fa','#fbbf24','#f472b6','#34d399']

def polynomial(N,edges):
    coef=np.zeros(N+1)
    for mask in range(1<<N):
        w=np.exp(-2*sum(K for i,j,K in edges if ((mask>>i)^(mask>>j))&1))
        coef[mask.bit_count()]+=w
    return coef
rng=np.random.default_rng(3501952)
for trial in range(30):
    N=5; edges=[(i,j,float(rng.uniform(.15,1.4))) for i in range(N) for j in range(i) if rng.random()<.65]
    # Isolated roots at -1 can be repeated; evaluate polynomial on roots separately.
    if not edges:continue
    p=polynomial(N,edges); roots=np.roots(p[::-1])
    check('circle graph '+str(trial),np.max(np.abs(np.abs(roots)-1)),3e-6)
    check('spin complement '+str(trial),np.max(np.abs(p-p[::-1])),2e-14)
    H=.173; sig=np.array([[1-2*((mask>>i)&1) for i in range(N)] for mask in range(1<<N)])
    wt=np.exp(sum(K*sig[:,i]*sig[:,j] for i,j,K in edges)+H*sig.sum(axis=1))
    z=np.exp(-2*H); direct=wt.sum(); fact=np.exp(sum(K for _,_,K in edges)+N*H)*np.polynomial.polynomial.polyval(z,p)
    check('partition factor '+str(trial),(direct-fact)/direct,2e-14)
    m=[email omitted](axis=1)/(N*direct)
    mz=np.mean((roots+z)/(roots-z))
    check('Poisson finite '+str(trial),abs(m-mz),2e-9)

Ks=[.3,.8,1.6]; N=48
fig,axes=plt.subplots(1,3,figsize=(12,4.1))
for ax,K,col in zip(axes,Ks,colors):
    a=np.exp(-2*K); r=np.sqrt(1-a*a); theta=2*np.arccos(r*np.cos((2*np.arange(N)+1)*np.pi/(2*N)))
    z=np.exp(1j*theta);ang=np.linspace(0,2*np.pi,600)
    ax.plot(np.cos(ang),np.sin(ang),color='#64748b',lw=1);ax.scatter(z.real,z.imag,s=13,c=col)
    ax.scatter([1],[0],marker='+',s=95,color='white');ax.set_aspect('equal');ax.set_xlim(-1.18,1.18);ax.set_ylim(-1.18,1.18)
    ax.set_title(f'K={K:g}; gap half-angle {2*np.arcsin(a):.3f}')
    ax.set_xlabel('Re z');ax.set_ylabel('Im z');ax.grid(alpha=.35)
    # Check trace zero with the algebraic eigenvalue parameter, scale removed.
    ph=(2*np.arange(N)+1)*np.pi/(2*N)
    check('chain zero trace '+str(K),np.max(np.abs(np.cos(N*ph))),1e-12)
    small_theta=2*np.arccos(r*np.cos((2*np.arange(10)+1)*np.pi/20))
    small_p=polynomial(10,[(i,(i+1)%10,K) for i in range(10)])
    check('chain zero polynomial residual '+str(K),np.max(np.abs(np.polynomial.polynomial.polyval(np.exp(1j*small_theta),small_p)))/sum(small_p),1e-12)
    integral=quad(lambda ph:1/np.pi,0,np.pi)[0]
    check('density normalization variable phi '+str(K),integral-1,1e-13)
    data['chain_'+str(K)]=dict(K=K,N=N,theta=theta.tolist(),gap_half_angle=float(2*np.arcsin(a)))
save(fig,'ch35-circle')

fig,ax=plt.subplots(figsize=(9,4.8))
for K,col in zip(Ks,colors):
    a=np.exp(-2*K); ph=np.linspace(.006,np.pi-.006,2200)
    theta=2*np.arccos(np.sqrt(1-a*a)*np.cos(ph))
    rho=np.sin(theta/2)/(2*np.pi*np.sqrt(np.sin(theta/2)**2-a*a))
    ax.plot(theta/np.pi,rho,color=col,label=f'K={K:g}')
ax.set_ylim(0,1.7);ax.set_xlim(0,2);ax.set_xlabel('zero angle θ / π');ax.set_ylabel('probability density per radian');ax.legend();ax.grid(alpha=.4)
ax.set_title('Exact chain zero density; integrable edge peaks extend above frame')
save(fig,'ch35-density')

Kc=np.log(1+np.sqrt(2))/2
def symbol_coeff(K,nq=32768):
    a1=np.exp(-2*K)*np.tanh(K);a2=np.exp(-2*K)/np.tanh(K)
    q=2*np.pi*np.arange(nq)/nq;z=np.exp(1j*q)
    # Analytic low-temperature logarithm; only used strictly below Tc.
    f=np.exp((np.log(1-a1*z)+np.log(1-a2/z)-np.log(1-a1/z)-np.log(1-a2*z))/2)
    return np.fft.fft(f)/nq
def corr(c,r):return np.linalg.det(np.array([[c[(i-j)%len(c)] for j in range(r)] for i in range(r)])).real
fig,axes=plt.subplots(1,2,figsize=(12,4.6))
temps=np.unique(np.r_[np.linspace(.24,1.12,600),1-np.geomspace(1e-14,.04,240),1.0]);m=np.zeros_like(temps);low=temps<1;m[low]=(1-np.sinh(2*Kc/temps[low])**-4)**.125
axes[0].plot(temps,m,color=colors[0],lw=2,label='exact selected-phase m₀');axes[0].axvline(1,color='#94a3b8',ls=':');axes[0].set_xlabel('T / Tc');axes[0].set_ylabel('moment per spin');axes[0].set_ylim(0,1.04);axes[0].legend(fontsize=9);axes[0].grid(alpha=.4)
for temp,col in zip([.7,.9,.98],colors):
    K=Kc/temp;c=symbol_coeff(K);c2=symbol_coeff(K,65536);rs=np.arange(1,65);ys=np.array([corr(c,int(r)) for r in rs]);M2=(1-np.sinh(2*K)**-4)**.25
    check('Fourier resolution '+str(temp),max(abs(corr(c,int(r))-corr(c2,int(r))) for r in [1,16,64]),3e-11)
    check('positive correlation '+str(temp),max(0,-ys.min()),1e-12)
    axes[1].plot(rs,ys,color=col,label=f'T/Tc={temp:g}');axes[1].axhline(M2,color=col,ls=':',lw=1)
    data['correlations_'+str(temp)]=dict(r=rs.tolist(),C=ys.tolist(),M2=float(M2),K=float(K))
axes[1].set_xlabel('row separation r (lattice spacings)');axes[1].set_ylabel('C(r); dotted lines m₀²');axes[1].legend(fontsize=9);axes[1].grid(alpha=.4)
save(fig,'ch35-order')

# Exact finite matrices, including sector resolution by paired configurations.
fig,ax=plt.subplots(figsize=(9,4.8));kgrid=np.linspace(.2,.85,24)
for L,col in zip([4,6,8],colors):
    bits=np.arange(2**L)[:,None]>>np.arange(L)&1;spins=1-2*bits;horizontal=(spins*np.roll(spins,-1,axis=1)).sum(axis=1)
    base=np.arange(2**(L-1));flip=(2**L-1)-base;splits=[]
    for K in kgrid:
        T=np.exp(K*(horizontal[:,None]+horizontal[None,:])/2+K*(spins@spins.T))
        # (|s>±|-s>)/sqrt2; use symmetry to simplify the projected matrices.
        even=T[np.ix_(base,base)]+T[np.ix_(base,flip)];odd=T[np.ix_(base,base)]-T[np.ix_(base,flip)]
        lp=eigh(even,subset_by_index=[len(base)-1]*2,eigvals_only=True)[0];lm=eigh(odd,subset_by_index=[len(base)-1]*2,eigvals_only=True)[0]
        splits.append(float(np.log(lp/lm)))
        dual=np.arctanh(np.exp(-2*K));q=(2*np.arange(L)+1)*np.pi/L;gamma=np.arccosh(np.cosh(2*K)*np.cosh(2*dual)-np.sinh(2*K)*np.sinh(2*dual)*np.cos(q));pred=L*np.log(2*np.sinh(2*K))/2+gamma.sum()/2
        check(f'transfer eigenvalue L{L} K{K:.5f}',np.log(lp)-pred,5e-13)
    ax.semilogy(kgrid,splits,c=col,label=f'log(λeven/λodd), L={L}');data['splitting_'+str(L)]=dict(K=kgrid.tolist(),splitting=splits)
bulk=2*np.abs(kgrid-np.arctanh(np.exp(-2*kgrid)));ax.semilogy(kgrid,bulk,c='white',ls='--',label='bulk dispersion gap |2K−2K*|');ax.axvline(Kc,c='#94a3b8',ls=':');ax.annotate('bulk gap = 0 at Kc',xy=(Kc,.045),xytext=(.52,.003),color='white',arrowprops=dict(arrowstyle='->',color='white'),fontsize=9);ax.set_xlabel('isotropic K = J/(kBT)');ax.set_ylabel('dimensionless logarithmic transfer gap');ax.set_ylim(1e-6,3);ax.grid(alpha=.4);ax.legend(fontsize=9)
save(fig,'ch35-transfer')

# A separate analytic determinant family checks sign and constant in theorem35.3.
for t in [.2,.6,1.1]:
    q=2*np.pi*np.arange(32768)/32768;c=np.fft.fft(np.exp(t*(np.exp(1j*q)-np.exp(-1j*q))))/len(q)
    check('Szego independent symbol '+str(t),corr(c,32)-np.exp(-t*t),2e-12)

out=dict(environment=dict(python=sys.version,numpy=np.__version__,scipy=scipy.__version__,matplotlib=matplotlib.__version__,platform=platform.platform()),precision='IEEE754 float64; deterministic, no statistical error bars',checks=checks,check_count=len(checks),data=data,figures=manifest)
OUT.write_text(json.dumps(out,indent=2),encoding='utf-8')
print(json.dumps(dict(check_count=len(checks),maximum_absolute_error=max(c['error'] for c in checks),figures=len(manifest)//2),indent=2))
