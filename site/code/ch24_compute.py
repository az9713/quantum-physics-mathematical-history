"""C24 exact-model quantitative figures and bounded author checks (not proofs)."""
from pathlib import Path
import numpy as np
from scipy.integrate import quad
from scipy.special import ndtr,ndtri,erfc
from scipy.optimize import brentq
import scipy,matplotlib,matplotlib.pyplot as plt
import json,hashlib,sys
B=Path(__file__).resolve().parents[1]; F=B/'figures'; R=B/'research'
np.random.seed(2401)
plt.rcParams.update({'svg.fonttype':'none','font.size':11,'axes.labelsize':12,'figure.facecolor':'#101822','axes.facecolor':'#101822','text.color':'#e6edf5','axes.labelcolor':'#e6edf5','xtick.color':'#c9d5e2','ytick.color':'#c9d5e2','axes.edgecolor':'#8796a6','grid.color':'#405064','legend.facecolor':'#172332','legend.edgecolor':'#637489'})
p=.35
def density(y,g): return (p*np.exp(-(y-g)**2/2)+(1-p)*np.exp(-(y+g)**2/2))/np.sqrt(2*np.pi)
def cdf(y,g): return p*ndtr(y-g)+(1-p)*ndtr(y+g)
def quantile(u,g): return brentq(lambda y:cdf(y,g)-u,ndtri(u)-abs(g)-1,ndtri(u)+abs(g)+1,xtol=2e-14)
gs=np.linspace(0,4,241); us=np.array([.03,.1,.2,.35,.5,.6,.64,.66,.7,.8,.9,.97])
ys=np.array([[quantile(u,g) for g in gs] for u in us])
max_cdf=float(max(abs(cdf(y,g)-u) for u,row in zip(us,ys) for g,y in zip(gs,row)))
fig,ax=plt.subplots(1,2,figsize=(11,4.8),layout='constrained')
for u,row in zip(us,ys): ax[0].plot(gs,row,color='#f5bd6c' if u>1-p else '#6acfe3',lw=1.5)
ax[0].plot(gs,gs,'--',color='#f5bd6c',alpha=.5); ax[0].plot(gs,-gs,'--',color='#6acfe3',alpha=.5)
ax[0].set(xlabel='Half-separation g / σ',ylabel='Pointer coordinate Y / σ',title='Conserved quantile trajectories; p = 0.35',xlim=(0,4));ax[0].grid(alpha=.4)
y=np.linspace(-8,8,1601)
ax[1].plot(y,density(y,3),color='#e9edf4',label='Total density, g / σ = 3')
ax[1].plot(y,(1-p)*np.exp(-(y+3)**2/2)/np.sqrt(2*np.pi),color='#6acfe3',label='Minus component, weight 0.65')
ax[1].plot(y,p*np.exp(-(y-3)**2/2)/np.sqrt(2*np.pi),color='#f5bd6c',label='Plus component, weight 0.35')
ax[1].axvline(0,color='#98a4b2',ls=':'); ax[1].set(xlabel='Pointer coordinate y / σ',ylabel='Dimensionless density σ ρ(y)',title='Finite Gaussian tails remain',xlim=(-8,8)); ax[1].legend(fontsize=9);ax[1].grid(alpha=.4)
fig.savefig(F/'ch24-pointer.svg',metadata={'Date':None});fig.savefig(R/'ch24-pointer.png',dpi=170);plt.close(fig)
t=np.linspace(0,12,2401)
fig,ax=plt.subplots(1,2,figsize=(11,4.8),layout='constrained')
colors=['#f5bd6c','#6acfe3','#b89df2']
for N,c in zip([4,16,64],colors):
 ga=np.cos(2*t/np.sqrt(N))**N
 ax[0].plot(t,ga,color=c,label=f'N = {N}')
 ax[1].plot(t[t<=2],ga[t<=2],color=c,label=f'N = {N}')
for a in ax:
 a.plot(t,np.exp(-2*t*t),'--',color='#e9edf4',label='Fixed-time Gaussian limit');a.grid(alpha=.4);a.set(xlabel='Dimensionless time g t / ℏ',ylabel='Coherence factor γ')
fig.legend(*ax[0].get_legend_handles_labels(),loc='outside lower center',ncol=4,fontsize=9)
ax[0].set(title='Finite environments recur',xlim=(0,12),ylim=(-.04,1.04));ax[1].set(title='Convergence on a fixed time interval',xlim=(0,2),ylim=(-.04,1.04))
fig.savefig(F/'ch24-environment.svg',metadata={'Date':None});fig.savefig(R/'ch24-environment.png',dpi=170);plt.close(fig)
checks={}
overlap=[]
for a,b,g in [(1,-1,.3),(1,-1,3),(.2,1.4,2)]:
 val,err=quad(lambda y:np.exp(-((y-g*a)**2+(y-g*b)**2)/4)/np.sqrt(2*np.pi),-np.inf,np.inf,epsabs=1e-13)
 overlap.append({'a':a,'b':b,'g_over_sigma':g,'quadrature':val,'analytic':float(np.exp(-g*g*(a-b)**2/8)),'error':float(abs(val-np.exp(-g*g*(a-b)**2/8)))})
checks['overlaps']=overlap;checks['quantile_max_cdf_error']=max_cdf
checks['pointer_density_normalization']=quad(lambda y:density(y,3),-np.inf,np.inf,epsabs=1e-12)[0]
checks['finite_readout_g3']={'error':float(.5*erfc(3/np.sqrt(2))),'positive_probability':float(p*(1-.5*erfc(3/np.sqrt(2)))+(1-p)*.5*erfc(3/np.sqrt(2))),'coherence_factor':float(np.exp(-4.5))}
checks['environment_compact_errors']=[{'N':N,'interval':[0,2],'max_error':float(np.max(abs(np.cos(2*t[t<=2]/np.sqrt(N))**N-np.exp(-2*t[t<=2]**2))))} for N in [4,16,64,256,1024]]
checks['gaussian_momentum_fourth']=quad(lambda z:z**4*np.exp(-z*z/2)/np.sqrt(2*np.pi),-np.inf,np.inf)[0]
checks['free_entangled_jacobian_errors']=[]
for time in [-3,-1,0,.4,2,5]:
 lam=.8; A=np.array([.25-1j*lam/2,.25+1j*lam/2]);D=1+2j*A*time;J=np.prod(abs(D));q=np.array([.7,-1.3]);out=abs(D)*q
 rho0=np.exp(-np.sum(q*q)/2)/(2*np.pi);rho=np.exp(-np.sum(out*out/(2*abs(D)**2)))/(2*np.pi*J)
 checks['free_entangled_jacobian_errors'].append(float(abs(rho*J-rho0)))
z=np.random.randn(8,8)+1j*np.random.randn(8,8); U,_=np.linalg.qr(z);K=[U[j*2:(j+1)*2,:2] for j in range(4)]
checks['finite_kraus_completeness_error']=float(np.max(abs(sum(k.conj().T@k for k in K)-np.eye(2))))
assert max_cdf<2e-13
assert max(x['error'] for x in overlap)<2e-12
assert abs(checks['pointer_density_normalization']-1)<2e-12
assert checks['finite_kraus_completeness_error']<2e-12
manifest=[]
for name in ['ch24-pointer.svg','ch24-environment.svg']:
 fp=F/name;manifest.append({'file':'figures/'+name,'sha256':hashlib.sha256(fp.read_bytes()).hexdigest(),'units':'dimensionless; σ=1, energy g and ℏ set the environment time scale','status':'author computation; actual visual and independent scientific review pending'})
out={'chapter':'C24','category':'author numerical support, not analytic proof','environment':{'python':sys.version,'numpy':np.__version__,'scipy':scipy.__version__,'matplotlib':matplotlib.__version__},'seed':2401,'tolerance':2e-12,'checks':checks,'figures':manifest,'figure_inputs':{'pointer':{'p':p,'sigma':1,'g_grid':[0,4,241],'quantiles':us.tolist(),'density_g':3,'y_grid':[-8,8,1601]},'environment':{'N':[4,16,64],'time_grid':[0,12,2401],'coupling':'g_k=g/sqrt(N)','limit':'exp(-2(g t/hbar)^2)'}}}
(R/'ch24-computation-results.json').write_text(json.dumps(out,indent=2),encoding='utf8')
print(json.dumps(checks,indent=2))
