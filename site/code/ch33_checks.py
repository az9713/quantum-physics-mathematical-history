"""C33 quantitative reconstructions. t0=hbar=lattice spacing=1.
No finite calculation certifies an infinite-volume localization claim.
Run from any cwd; writes only ch33-prefixed assets.
"""
from pathlib import Path
import json, hashlib, platform, sys, math
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

B=Path(__file__).resolve().parents[1]
F=B/'figures'; R=B/'research'; F.mkdir(exist_ok=True)
plt.rcParams.update({'font.size':11,'axes.spines.top':False,'axes.spines.right':False,
                     'svg.fonttype':'none','figure.facecolor':'white','savefig.facecolor':'white'})
OUT={'environment':{'python':sys.version,'numpy':np.__version__,'matplotlib':matplotlib.__version__,
                    'platform':platform.platform()},'units':'t0=hbar=lattice spacing=1',
     'seeds':{'profiles':3301,'transmission':3302,'fractional':3303},'checks':{},'figures':{}}
def check(name,error,tol):
    OUT['checks'][name]={'error':float(error),'tolerance':tol,'pass':bool(error<=tol)}
    if error>tol: raise AssertionError((name,error,tol))
def save(fig,name,description,data):
    for ext in ['svg','png']:fig.savefig(F/f'ch33-{name}.{ext}',bbox_inches='tight',dpi=165)
    plt.close(fig)
    p=F/f'ch33-{name}.svg'
    OUT['figures'][name]={'description':description,'data':data,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}
def ham(v):
    return np.diag(v)-np.diag(np.ones(len(v)-1),1)-np.diag(np.ones(len(v)-1),-1)
def tridiag(diag,rhs):
    d=np.array(diag,dtype=complex).copy(); b=np.array(rhs,dtype=complex).copy()
    for j in range(1,len(d)):
        q=-1/d[j-1]; d[j]+=q; b[j]-=q*b[j-1]
    x=np.empty_like(b); x[-1]=b[-1]/d[-1]
    for j in range(len(d)-2,-1,-1): x[j]=(b[j]+x[j+1])/d[j]
    return x
def transfer(v,k):
    S=np.array([[np.exp(1j*k),np.exp(-1j*k)],[1,1]],complex)
    M=np.eye(2); scale=0.
    for w in v:
        M=np.array([[w+2*np.cos(k),-1],[1,0.]])@M
        norm=np.linalg.norm(M); M/=norm; scale+=np.log(norm)
    Q=np.linalg.solve(S,M@S)
    return -2*(scale+np.log(abs(Q[1,1])))
def greenT(v,k):
    d=np.asarray(v,dtype=complex)+2*np.cos(k)
    d[0]-=np.exp(1j*k);d[-1]-=np.exp(1j*k)
    rhs=np.zeros(len(v),complex);rhs[0]=1
    g=tridiag(d,rhs)
    return 4*np.sin(k)**2*abs(g[-1])**2,g

# Independent transfer, boundary Green and direct scattering residuals.
rng=np.random.default_rng(3330); err=0.; flux=0.; residual=0.
for N in [1,2,5,12]:
    for k in [.27,.9,1.57,2.7]:
        v=rng.uniform(-2,2,N); T,g=greenT(v,k)
        err=max(err,abs(np.exp(transfer(v,k))-T))
        psi=-2j*np.exp(1j*k)*np.sin(k)*g
        rr=np.exp(1j*k)*(psi[0]-np.exp(1j*k))
        flux=max(flux,abs(T+abs(rr)**2-1))
        left=1+rr; right=np.exp(1j*k)*psi[-1]
        allp=np.r_[left,psi,right]
        residual=max(residual,max(abs((v+2*np.cos(k))*psi-allp[:-2]-allp[2:])))
check('transfer_vs_lead_green',err,2e-12);check('scattering_flux_sum',flux,2e-12)
check('full_stationary_boundary_residual',residual,3e-12)
for V in [0.,.3,3.,-5.]:
    for k in [.3,1.2,2.5]:
        check(f'single_barrier_{V}_{k}',abs(np.exp(transfer([V],k))-1/(1+(V/(2*np.sin(k)))**2)),2e-13)

# Eigenvector profiles, exact clean sine basis.
N=160;j=np.arange(1,N+1);m=80
clean=np.sqrt(2/(N+1))*np.sin(np.pi*m*j/(N+1)); Ec=-2*np.cos(np.pi*m/(N+1))
v=np.random.default_rng(3301).uniform(-8,8,N);H=ham(v);E,P=np.linalg.eigh(H);idx=np.argmin(abs(E));phi=P[:,idx]
check('clean_sine_eigenpair',np.linalg.norm(ham(np.zeros(N))@clean-Ec*clean),2e-13)
check('disorder_eigenpair',np.linalg.norm(H@phi-E[idx]*phi),2e-13)
check('profile_normalization',max(abs(np.sum(clean**2)-1),abs(np.sum(phi**2)-1)),2e-13)
check('clean_IPR_exact',abs(np.sum(clean**4)-3/(2*(N+1))),2e-14)
fig,ax=plt.subplots(2,1,figsize=(9,6),sharex=True)
ax[0].plot(j,clean**2,color='#1765a5');ax[0].set(ylabel='Probability',title=f'Clean open chain: N={N}, mode {m}, E={Ec:.4f}')
ax[1].semilogy(j,np.maximum(phi**2,1e-30),color='#9b3b16');ax[1].set(xlabel='Site j',ylabel='Probability (log scale)',title=f'One iid realization: half-width 8, E={E[idx]:.4f}; display floor 10⁻³⁰')
fig.tight_layout(); save(fig,'profiles','Exact normalized finite eigenvectors; floor is display-only',
 {'N':N,'lambda':8,'clean_energy':Ec,'random_energy':E[idx],'clean_IPR':sum(clean**4),'random_IPR':sum(phi**4),'onsite':v.tolist(),'clean_probability':(clean**2).tolist(),'random_probability':(phi**2).tolist()})

# Closed finite-chain evolution and clean infinite-chain ballistic benchmark.
times=np.linspace(0,45,91);N=301;x=np.arange(N)-N//2
def evolve(v):
    H=ham(v);e,p=np.linalg.eigh(H);coef=p[len(v)//2,:]
    wave=p@(coef[:,None]*np.exp(-1j*e[:,None]*times[None,:]))
    return H,e,p,wave
H0,e0,p0,w0=evolve(np.zeros(N)); vd=np.random.default_rng(3301).uniform(-8,8,N)
Hd,ed,pd,wd=evolve(vd)
prob0=abs(w0)**2;probd=abs(wd)**2;msd0=(x*x)@prob0;msdd=(x*x)@probd
check('evolution_norm_all_frames',max(np.max(abs(prob0.sum(0)-1)),np.max(abs(probd.sum(0)-1))),2e-13)
check('evolution_energy_conservation',max(np.max(abs(np.sum(w0.conj()*(H0@w0),axis=0)-H0[N//2,N//2])),np.max(abs(np.sum(wd.conj()*(Hd@wd),axis=0)-Hd[N//2,N//2]))),2e-12)
check('clean_ballistic_MSD',np.max(abs(msd0-2*times**2)),2e-8)
_,_,_,wbig=evolve(np.zeros(401));check('clean_box_size_comparison',np.max(abs(w0-wbig[50:351,:])),2e-12)
fig=plt.figure(figsize=(10,7));gs=fig.add_gridspec(2,2,height_ratios=[1,1.05]);a=fig.add_subplot(gs[0,0]);b=fig.add_subplot(gs[0,1]);c=fig.add_subplot(gs[1,:])
for ax,prob,title in [(a,prob0,'Clean'),(b,probd,'One strong-disorder sample')]:
    im=ax.imshow(prob,origin='lower',aspect='auto',extent=[-.25,45.25,-150.5,150.5],interpolation='nearest',vmin=0,vmax=.10,cmap='magma');ax.set(title=title,xlabel='Time ℏ/t₀',ylabel='Site displacement',xlim=(0,45));fig.colorbar(im,ax=ax,label='Site probability (saturates at 0.10)')
c.plot(times,msd0,label='Clean finite N=301');c.plot(times,2*times**2,'--',label='Infinite clean exact 2τ²');c.plot(times,msdd,label='Disorder half-width 8');c.set(xlabel='Time ℏ/t₀',ylabel='Mean-square displacement (sites²)');c.legend();fig.tight_layout()
save(fig,'spreading','Finite unitary evolution, not an infinite-system diagnostic by itself',{'N':N,'times':times.tolist(),'clean_MSD':msd0.tolist(),'disorder_MSD':msdd.tolist(),'disorder':vd.tolist()})

# Ensemble log transmission. Same realization prefixes correlate length points.
lengths=[1,5,10,20,40,80,120];samples=500;k=np.pi/2;rng=np.random.default_rng(3302)
fig,ax=plt.subplots(figsize=(9,5));trans={}
for lam,col in [(1,'#1765a5'),(8,'#9b3b16')]:
    raw=np.empty((samples,len(lengths)))
    for a in range(samples):
        v=rng.uniform(-lam,lam,max(lengths))
        for b,n in enumerate(lengths):raw[a,b]=transfer(v[:n],k)
    avg=raw.mean(0);se=raw.std(0,ddof=1)/np.sqrt(samples)
    logmean=[]
    for colu in raw.T:
        mx=colu.max();logmean.append(mx+np.log(np.exp(colu-mx).mean()))
    ax.errorbar(lengths,avg,yerr=se,marker='o',color=col,label=f'λ={lam}: sample mean log T ± one SE')
    ax.plot(lengths,logmean,'--',color=col,label=f'λ={lam}: log(sample mean T)')
    check(f'Jensen_transmission_lambda{lam}',max(0,float(np.max(avg-np.array(logmean)))),2e-13)
    check(f'T_bounds_lambda{lam}',max(0,float(raw.max())),3e-12)
    trans[str(lam)]={'mean_log_T':avg.tolist(),'SE_log_T':se.tolist(),'log_mean_T':logmean,'raw_log_T':raw.tolist()}
ax.set(xlabel='Sample length N (sites)',ylabel='Natural logarithmic transmission',title='Open chain, E=0, 500 iid samples per disorder strength');ax.legend(fontsize=9);fig.tight_layout()
save(fig,'transmission','Stable rescaled transfer products; ensemble means differ; SE is descriptive',{'lengths':lengths,'samples':samples,'k':k,'results':trans})

# Fractional moment comparison at fixed nonzero eta; samples cannot prove bound.
N=61;c=N//2;s=.5;lam=8;eta=.15;ns=1500;rng=np.random.default_rng(3303)
vals=np.empty((ns,c+1));rhs=np.zeros(N);rhs[c]=1
for j in range(ns):
    vv=rng.uniform(-lam,lam,N);g=tridiag(vv-1j*eta,rhs);vals[j]=abs(g[c:])**s
    if j<4:check(f'tridiagonal_dense_crosscheck_{j}',np.max(abs(g-np.linalg.solve(ham(vv)-1j*eta*np.eye(N),rhs))),2e-13)
mean=vals.mean(0);se=vals.std(0,ddof=1)/np.sqrt(ns);As=lam**(-s)/(1-s);a=1/((1-s)*lam**s);bound=As*a**np.arange(c+1)
fig,ax=plt.subplots(figsize=(9,5));ax.semilogy(np.arange(c+1),bound,'--',color='#9b3b16',label='Proved upper bound Aₛ aₛʳ');ax.errorbar(np.arange(c+1),mean,yerr=se,fmt='o',markersize=3,color='#1765a5',label='Sample mean ± one SE (not a uniform confidence bound)');ax.set(xlabel='Distance r (sites)',ylabel='Fractional moment |G|¹ᐟ² (energy⁻¹ᐟ²)',title='E=0, η=0.15, λ=8, N=61, 1500 samples');ax.legend(fontsize=9);fig.tight_layout()
save(fig,'fractional','Uniform theorem compared with one finite-energy sample experiment',{'N':N,'E':0,'eta':eta,'s':s,'lambda':lam,'samples':ns,'mean':mean.tolist(),'SE':se.tolist(),'bound':bound.tolist(),'A_s':As,'a_s':a})

# Source density normalization and product-balance roots by elementary quadrature/bisection.
u=np.linspace(1e-7,12,200000)
# Substitute x=a²/(4u²), a=1. Correct density integral = 2/sqrt(pi) int exp(-u²)du.
norm=np.trapezoid(2/np.sqrt(np.pi)*np.exp(-u*u),u)
check('Levy_density_normalization',abs(norm-1),1.2e-7)
printed_norm=np.trapezoid(2/np.sqrt(np.pi)*np.exp(-4*u*u),u)
check('printed_A58_eq33_literal_integral',abs(printed_norm-.5),1.2e-7)
OUT['printed_A58_eq33_literal_integral']=float(printed_norm)
def bisect(fun,lo,hi):
    for _ in range(100):
        mid=(lo+hi)/2
        if fun(lo)*fun(mid)<=0:hi=mid
        else:lo=mid
    return (lo+hi)/2
roots=[bisect(lambda w:w-math.e*4.5*math.log(w),10,80),bisect(lambda w:w-9*math.log(w)/(1-w**-2),10,80)]
OUT['A58_equation84_85_roots_K4.5']=roots
check('A58_balance_root_residual',max(abs(roots[0]-math.e*4.5*math.log(roots[0])),abs(roots[1]-9*math.log(roots[1])/(1-roots[1]**-2))),2e-13)
OUT['all_pass']=all(v['pass'] for v in OUT['checks'].values())
(R/'ch33-check-results.json').write_text(json.dumps(OUT,indent=2),encoding='utf-8')
print(json.dumps({'checks':len(OUT['checks']),'all_pass':OUT['all_pass'],'figures':list(OUT['figures']),'roots':roots,'profile_IPR':[sum(clean**4),sum(phi**4)],'final_MSD':[msd0[-1],msdd[-1]]},indent=2))
