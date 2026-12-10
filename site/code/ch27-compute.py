"""C27 author calculations and quantitative SVGs. No empirical fit of TF slope.

Atomic units throughout. BVP finite outer Robin condition is a numerical
approximation, not an interval certificate. Separate coarse certified slope
bracket is produced by ch27-certified-shoot.py.
"""
from pathlib import Path
import numpy as np, scipy, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.integrate import solve_bvp, solve_ivp, quad
from scipy.special import jv,yv
from scipy.optimize import minimize_scalar, brentq
import math,json,hashlib,platform
from types import SimpleNamespace
BASE=Path(__file__).resolve().parents[1]
b=(9*np.pi**2/128)**(1/3); c=(3*np.pi**2)**(2/3)/2
plt.rcParams.update({'figure.facecolor':'#11161c','axes.facecolor':'#11161c','axes.edgecolor':'#b7c4d2','text.color':'#e9eef4','axes.labelcolor':'#e9eef4','xtick.color':'#b7c4d2','ytick.color':'#b7c4d2','svg.fonttype':'none','font.size':10,'savefig.facecolor':'#11161c'})
blue,gold,red='#91d4ff','#efcf84','#f19184'
res={'environment':{'python':platform.python_version(),'scipy':scipy.__version__,'numpy':np.__version__,'matplotlib':matplotlib.__version__},'units':'atomic units, explicitly dimensionless plotted radius xi','constants':{'b':b,'c':c},'bvp':[],'figures':[]}
def bvp(R):
    # Review exposed fixed-absolute error in unscaled tiny y. Keep both
    # unknowns order one on log radius. F is only a conditioning factor.
    aa=144**(1/3);eps=1e-6
    F=lambda x:(aa/(x+aa))**3
    def ode(t,U):
        x=np.exp(t);z=3*x/(x+aa)
        return np.array([U[1]+z*U[0],(1+z)*U[1]+(x*F(x)**(1/3)*np.maximum(U[0],0))**1.5])
    tt=np.linspace(np.log(eps),np.log(R),1400)
    raw=solve_bvp(ode,lambda l,r:np.array([(l[0]-l[1])*F(eps)-1+2*eps**1.5/3,r[1]+3*r[0]]),tt,np.array([np.ones_like(tt),-3/(1+np.exp(-tt))]),tol=1e-10,max_nodes=40000)
    def prof(x):return raw.sol(np.log(x))*F(x)
    x0=3e-5;yy=prof(x0)[0]
    slope=(1+4*x0**1.5/3+x0**3/3-yy)/(x0+.4*x0**2.5)
    def qstate(q):
        xx=np.asarray(q)**2;x=np.maximum(xx,eps);u,v=prof(x)
        u=np.where(xx<eps,1-slope*xx+4/3*xx**1.5,u)
        v=np.where(xx<eps,-slope*xx+2*xx**1.5,v)
        return np.array([u,2*v/np.sqrt(np.maximum(xx,1e-300))])
    result=SimpleNamespace(sol=qstate,p=np.array([slope]))
    res['bvp'].append({'R':R,'success':bool(raw.success),'message':raw.message,'slope_estimate':float(slope),'max_rms_residual':float(np.max(raw.rms_residuals)),'nodes':raw.x.size,'method':'log radius; scaled y/F and xi*yprime/F, F=(a/(xi+a))^3,a=cuberoot144; Robin outer endpoint; left y-xi*yprime expansion'})
    assert raw.success
    return result
solutions=[bvp(R) for R in [10000,1000000,100000000]]
sol=solutions[-1];s=float(sol.p[0]);res['energy_coefficient_estimate']=3*s/(7*b)
def state(x):
    v=sol.sol(np.sqrt(x));return v[0],np.sqrt(x)*v[1]/2
def defect(Z,R):
    scale=b*(Z-1)**(-1/3);eps=1e-7
    def ode(r,u):
        screening=sol.sol(np.sqrt(r/scale))[0]
        return [u[1],-2*(1+(Z-1)*screening)*u[0]/r]
    rr=np.geomspace(eps,R,18000)
    wave=solve_ivp(ode,(eps,R),[eps-Z*eps*eps,1-2*Z*eps],method='DOP853',rtol=2e-11,atol=2e-13,t_eval=rr,dense_output=True)
    assert wave.success
    z=np.sqrt(8*rr);f=np.sqrt(rr/2)*jv(1,z);g=np.sqrt(rr/2)*yv(1,z)
    aa=2*np.pi*(wave.y[0]*yv(0,z)-wave.y[1]*g)
    bb=2*np.pi*(f*wave.y[1]-jv(0,z)*wave.y[0])
    delta=np.unwrap(np.arctan2(bb,aa))
    cuts=np.where(wave.y[0][:-1]*wave.y[0][1:]<0)[0]
    nodes=[brentq(lambda r:wave.sol(r)[0],rr[j],rr[j+1]) for j in cuts[:7]]
    return {'unwrapped_phase_defect':float(-delta[-1]/np.pi),'first7nodes_atomic':nodes}
res['zero_energy_phase_estimates']=[{'Z':Z,'R':R,**defect(Z,R),'status':'ordinary numerical zero-energy phase offset, not a proved Rydberg-spectrum expansion'} for Z,R in [(11,300),(19,300),(37,300),(55,300),(55,1000)]]
def save(fig,name,definition):
    fig.tight_layout(pad=1.4)
    for ext in ['svg','png']:fig.savefig(BASE/f'figures/ch27-{name}.{ext}',dpi=160)
    p=BASE/f'figures/ch27-{name}.svg';res['figures'].append({'path':str(p.relative_to(BASE)),'definition':definition,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()});plt.close(fig)
x=np.geomspace(.0001,1000,600);y,xyprime=state(x);Q=1-y+xyprime
fig,ax=plt.subplots(1,3,figsize=(13,3.8))
ax[0].loglog(x,y,color=blue,label='Numerical screening y')
sel=x>8;ax[0].loglog(x[sel],144/x[sel]**3,'--',color=gold,label='Singular 144 / xi cubed')
ax[0].set(xlabel='Radius xi',ylabel='Screening y');ax[0].legend(fontsize=8)
ax[1].semilogx(x,Q,color=blue);ax[1].set(xlabel='Radius xi',ylabel='Enclosed fraction Q / Z',ylim=(0,1.02))
ax[2].semilogx(x,x**3*y/144,color=blue);ax[2].axhline(1,color=gold,ls='--');ax[2].set(xlabel='Radius xi',ylabel='Tail ratio xi cubed y / 144',ylim=(0,1.02))
save(fig,'screening','Numerical neutral scaled log-radius BVP at R=100000000 with explicitly approximate outer Robin condition; analytic universal bound and tail limit')
res['profile_samples']=[{'xi':float(t),'y':float(state(t)[0]),'QoverZ':float(1-state(t)[0]+state(t)[1]),'tail_ratio':float(t**3*state(t)[0]/144)} for t in [.001,.01,.1,1,10,100,1000]]
# Classical angular-momentum envelope from the actual occupied momentum sphere.
def phi(A):
    def f(q):
        if q==0:return 2.
        val=q*q*sol.sol(q)[0]-A
        return 2*np.sqrt(max(0,val))/q
    if A==0:
        eps=1e-6
        return 2*np.sqrt(eps)-s/3*eps**1.5+quad(lambda t:np.sqrt(np.exp(t)*state(np.exp(t))[0]),np.log(eps),np.log(1e8),epsabs=2e-10,limit=500)[0]
    peakq=minimize_scalar(lambda q:-q*q*sol.sol(q)[0],bounds=(.2,3),method='bounded').x
    if A>=peakq*peakq*sol.sol(peakq)[0]:return 0.
    left=brentq(lambda q:q*q*sol.sol(q)[0]-A,1e-10,peakq)
    right=brentq(lambda q:q*q*sol.sol(q)[0]-A,peakq,100)
    def transformed(t):
        q=left+(right-left)*np.sin(t)**2
        return f(q)*(right-left)*np.sin(2*t)
    return quad(transformed,0,np.pi/2,epsabs=2e-9,limit=500)[0]
peak=minimize_scalar(lambda q:-q*q*sol.sol(q)[0],bounds=(.2,3),method='bounded')
Amax=-float(peak.fun);res['angular']={'max_xi_y_estimate':Amax,'xi_at_max':float(peak.x**2),'Phi0_estimate':phi(0),'definition':'Phi(A)=integral sqrt((xi*y-A)+)/xi dxi; A0 log-radius to1e8, analytic omitted-tail upper12/1e8; positive A between turning radii'}
res['angular']['original_table_comparison']=[{'A':A,'original_printed':F,'recomputed':phi(A)} for A,F in [(0,3.2),(.1,2.2),(.2,1.48),(.3,.88),(.4,.36),(.49,0)]]
As=np.linspace(0,Amax,90);phis=np.array([phi(A) for A in As])
fig,ax=plt.subplots(1,2,figsize=(10,3.8));ax[0].plot(As,phis,color=blue);ax[0].set(xlabel='Angular parameter A',ylabel='Phase integral Phi(A)')
Zs=np.arange(1,101)
for ell,col in zip(range(4),[blue,gold,red,'#b4dca0']):
    k=ell+.5;AA=k*k/(2*b*Zs**(2/3));pp=np.array([phi(a) for a in AA])
    count=4/np.pi*np.sqrt(2*b)*Zs**(1/3)*k*pp
    ax[1].plot(Zs,count,color=col,label=f'l = {ell}, k = l+1/2')
ax[1].set(xlabel='Nuclear charge Z',ylabel='Historical angular envelope per dk=1');ax[1].legend(fontsize=8)
save(fig,'angular','Original Fermi angular integral independently recomputed with modern screening; half-integer k selection remains an approximation, not exact shell populations')
# Historical comparison, printed table, not raw measurements or fitted fields.
rr=np.array([1.517,1.205,.9572,.7603,.6040,.4800,.3811,.3027,.2404,.1910])
thomas=np.array([7.6,10.4,13.7,17.5,21.6,25.8,30.1,34.2,38.0,41.3])
hartree=np.array([9.9,12.5,16.0,19.7,24.3,29.0,33.4,36.6,39.5,42.2])
xi=rr*55**(1/3)/b;yy,dd=state(xi);modern=55*(yy-dd)
res['historical_Cs']={'source':'Thomas1927 p548; Z0 theory, Z1 Hartree unpublished inference from observed levels, no uncertainty supplied','r_over_a0':rr.tolist(),'Thomas_Z0':thomas.tolist(),'Hartree_Z1':hartree.tolist(),'modern_TF_estimate':modern.tolist()}
fig,ax=plt.subplots(figsize=(7,4));order=np.argsort(rr);ax.plot(rr[order],modern[order],color=blue,label='Modern numerical TF');ax.plot(rr,thomas,'o',color=gold,label='Thomas printed Z0');ax.plot(rr,hartree,'s',color=red,label='Hartree inferred Z1 (as printed)');ax.set(xlabel='Cs radius r / a0',ylabel='Effective enclosed nuclear charge');ax.legend(fontsize=8)
save(fig,'historical-cs','Thomas1927 table p548, first10rows; observations enter through Hartree inferred Z1, not direct electric-field measurements')
# Finite spectral count for a cube: enumerate exact squared lattice coordinates.
hs=np.geomspace(.018,.16,70);counts=[];lower=[];upper=[]
for hh in hs:
    R=1/(np.pi*hh);M=math.floor(R);cnt=sum(i*i+j*j+k*k<=R*R for i in range(1,M+1) for j in range(1,M+1) for k in range(1,M+1))
    counts.append(2*cnt*hh**3);lower.append(2*np.pi/6*max(R-np.sqrt(3),0)**3*hh**3);upper.append(1/(3*np.pi*np.pi))
fig,ax=plt.subplots(figsize=(7,4));ax.semilogx(hs,counts,color=blue,label='h cubed times exact Dirichlet count');ax.semilogx(hs,lower,'--',color=red,label='Cube-volume lower bound');ax.axhline(1/(3*np.pi*np.pi),color=gold,ls='--',label='Phase volume = upper bound');ax.set(xlabel='Semiclassical h (dimensionless)',ylabel='h cubed N(E=1), g=2, L=1');ax.legend(fontsize=8)
save(fig,'spectral','Constant potential zero, Dirichlet unit cube, g2; direct positive-integer lattice count and proved geometric lower/upper bounds')
res['spectral']={'h':hs.tolist(),'scaled_counts':counts,'lower':lower,'upper':upper,'all_bounds_pass':bool(np.all(np.array(counts)>=np.array(lower)) and np.all(np.array(counts)<=np.array(upper)))}
assert res['spectral']['all_bounds_pass']
res['certified_energy_coefficient_bracket']=[3*1.58/(7*b),3*1.60/(7*b)]
(BASE/'code/ch27-results.json').write_text(json.dumps(res,indent=2))
print(json.dumps({k:res[k] for k in ['bvp','energy_coefficient_estimate','angular','certified_energy_coefficient_bracket']},indent=2))
