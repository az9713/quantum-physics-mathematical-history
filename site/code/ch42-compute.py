"""C42 author checks and equation-derived figures; independent review is separate.
Coordinates/plots dimensionless as specified in chapter42.21. Binary64 data.
Run: python book/code/ch42-compute.py. No empirical data or random seed needed.
"""
from pathlib import Path
import json,hashlib,platform,math
import numpy as np
import scipy
from scipy.integrate import quad
from scipy.special import jv
from numpy.polynomial.legendre import leggauss
import sympy as sy
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
R=Path(__file__).resolve().parents[1]
checks={};data={}
# Exact distributional-cone recurrence (49), including the required jump.
z,k=sy.symbols('z k',real=True)
Q=sum((-1)**j*k**(2*j+1)*z**j/(2**(2*j+1)*sy.factorial(j)*sy.factorial(j+1))for j in range(9))
res=sy.expand(4*z*sy.diff(Q,z,2)+8*sy.diff(Q,z)+k*k*Q)
assert all(res.coeff(z,j)==0 for j in range(8))
assert Q.subs(z,0)==k/2 and sy.diff(Q,z).subs(z,0)==-k**3/16
checks['bessel_recurrence']='exact coefficients0..7; cone Q0=k/2 and Qprime0=-k^3/16'
# Dirac frame/spin sums and Proca canonical/polarization identities.
pauli=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])]
I=np.eye(2);Z=np.zeros((2,2));beta=np.diag([1,1,-1,-1]);eta=np.diag([1,-1,-1,-1]);worst=0.
for mass in [0.,.17,1.3]:
 for p in [np.array([.2,-.7,1.1]),np.array([-2.,.1,.4]),np.array([0.,0.,.8])]:
  w=np.sqrt(p@p+mass*mass);P=sum(x*s for x,s in zip(p,pauli));K=P/(w+mass)
  U=np.sqrt(w+mass)*np.vstack([I,K]);V=np.sqrt(w+mass)*np.vstack([K,I]);slash=np.block([[w*I,-P],[P,-w*I]])
  errs=[np.max(abs(U.conj().T@U-2*w*I)),np.max(abs(V.conj().T@V-2*w*I)),np.max(abs([email omitted]().T@beta-slash-mass*np.eye(4))),np.max(abs([email omitted]().T@beta-slash+mass*np.eye(4)))]
  if mass:
   E=np.eye(3)+np.outer(p,p)/(mass*(w+mass));C=w*np.eye(3)-np.outer(p,p)/(w+mass)
   eps=np.vstack([p/mass,E]);four=np.r_[w,p]
   errs.extend([np.max(abs(eps.T@eta@eps+np.eye(3))),np.max(abs(eps@eps.T+eta-np.outer(four,four)/mass**2)),np.max(abs(E@C-w*np.eye(3)))])
  worst=max(worst,*errs)
assert worst<2e-12;checks['frames_polarizations_max_abs_residual']=worst
# Full source+surface test (51), finite numerical truncation of Gaussian history.
# phi=(1+d*r^2)*exp(-(theta-b)^2); source computed from Dphi=-4pi*rho.
c=1.3;radius=1.2;d=.17;b=.2;t=-.1
def manufactured(mass,sign,n):
 x,w=leggauss(n);rr=(x[:,None]+1)*radius/2;dr=w[:,None]*radius/2
 u=(x+1)*5;du=w*5 # tail depth0..10, exponentially negligible omitted Gaussian
 def pieces(r):
  h=t-sign*r/c;theta=h-sign*u;sigma=c*c*u*u+2*c*r*u
  if mass:
   q=jv(1,mass*np.sqrt(sigma))/np.sqrt(sigma)
   qr=mass*r*jv(2,mass*np.sqrt(sigma))/sigma
  else:q=np.zeros_like(sigma);qr=q
  f=lambda a:np.exp(-(a-b)**2)
  source=lambda a:(((4*(a-b)**2-2)/c**2+mass**2)*(1+d*r*r)-6*d)*f(a)
  cone=source(h)/r
  tail=-c*mass*np.sum(du*q*source(theta),axis=-1,keepdims=True)
  v=(1+d*r*r)*f(h)
  bc=2*d*f(h)+v/r**2-sign*2*(h-b)*v/(c*r)
  be=-mass*mass*v/2
  bt=-c*mass*np.sum(du*f(theta)*(q*2*d*r-(1+d*r*r)*qr),axis=-1,keepdims=True)
  return cone,tail,bc,be,bt
 a=pieces(rr);s=pieces(np.array([[radius]]))
 return [float(np.sum(rr*rr*dr*v))for v in a[:2]]+[float(radius**2*v.item())for v in s[2:]]
checks['source_surface']=[]
for mass in [0.,.2,1.4]:
 for sign in [1,-1]:
  a=manufactured(mass,sign,88);bigger=manufactured(mass,sign,140)
  err=abs(sum(bigger)-math.exp(-(t-b)**2));change=max(abs(np.array(a)-bigger))
  assert err<3e-11 and change<3e-11
  checks['source_surface'].append({'kappa':mass,'retarded':sign==1,'five_terms':bigger,'abs_residual':err,'mesh_change':change})
# Quantitative SVGs; all samples retained.
plt.rcParams.update({'figure.facecolor':'#0c1220','axes.facecolor':'#0c1220','axes.edgecolor':'#94a3b8','text.color':'#e2e8f0','axes.labelcolor':'#e2e8f0','xtick.color':'#cbd5e1','ytick.color':'#cbd5e1','font.size':11,'svg.fonttype':'none','savefig.facecolor':'#0c1220'})
colors=['#67e8f9','#fbbf24','#c4b5fd','#86efac']
def finish(ax,name):
 ax.grid(alpha=.18);ax.legend(frameon=False);ax.figure.tight_layout();ax.figure.savefig(R/f'figures/ch42-{name}.svg',metadata={'Date':None});plt.close(ax.figure)
def bump(x):return math.exp(1-1/(1-x*x))if 0<=x<1 else 0.
def radial(tau,r):
 if r==0:return tau*bump(tau)
 lo=abs(r-tau);hi=min(1.,r+tau)
 return 0. if lo>=hi else quad(lambda v:v*bump(v),lo,hi,epsabs=2e-13,epsrel=2e-13)[0]/(2*r)
rs=np.linspace(0,4.4,441);fig,ax=plt.subplots(figsize=(8.8,4.3));data['radial']={'rho':rs.tolist(),'curves':[],'quadrature_abs_rel_tolerance':2e-13}
for tau,col in zip([.5,1.,2.,3.],colors):
 vals=np.array([radial(tau,r)for r in rs]);ax.plot(rs,vals,color=col,label=f'ct/R = {tau:g}')
 assert all(v==0 for r,v in zip(rs,vals)if abs(r-tau)>=1 and r>0)
 data['radial']['curves'].append({'tau':tau,'u':vals.tolist()})
ax.set(xlabel='r/R',ylabel='dimensionless field u',xlim=(0,4.4),ylim=(-.005,.47));finish(ax,'radial')
zs=np.linspace(0,7,141);corr=[]
for zz in zs:
 val,err=(1.,0.)if zz==0 else quad(lambda v:math.exp(-v-zz*zz/(4*v)),0,np.inf,epsabs=3e-12,epsrel=3e-12)
 assert val>0 and err<2e-10;corr.append(val)
assert all(a>b for a,b in zip(corr,corr[1:]))
fig,ax=plt.subplots(figsize=(8.8,4.3));ax.plot(zs,corr,color=colors[0],label='positive spacelike correlation');ax.axhline(0,color=colors[1],ls='--',label='causal commutator = 0');ax.set(xlabel='κr',ylabel='4π²r² Wκ(0,r)',xlim=(0,7),ylim=(-.03,1.04));finish(ax,'correlation');data['correlation']={'kappa_r':zs.tolist(),'normalized_W':corr,'quadrature_abs_rel_tolerance':3e-12}
zetas=np.geomspace(.03,3,181);potential=np.sqrt(1+2/zetas**2)
fig,ax=plt.subplots(figsize=(8.8,4.3));ax.loglog(zetas,potential,color=colors[2],label='Euclidean potential polarization');ax.loglog(zetas,zetas,color=colors[3],label='field-strength amplitude / k*');ax.set(xlabel='ζ = κ/k*',ylabel='dimensionless amplitude');finish(ax,'longitudinal');data['longitudinal']={'kappa_over_kstar':zetas.tolist(),'potential':potential.tolist(),'field_strength_over_kstar':zetas.tolist()}
checks['radial_origin_limit']=max(abs(radial(tau,1e-5)-radial(tau,0))for tau in [.2,.5,.8,1.2])
assert checks['radial_origin_limit']<2e-8
(R/'research/ch42-figure-data.json').write_text(json.dumps(data,indent=2),encoding='utf-8')
manifest=[{'file':f'figures/ch42-{n}.svg','sha256':hashlib.sha256((R/f'figures/ch42-{n}.svg').read_bytes()).hexdigest(),'equation':eq,'empirical_data':False}for n,eq in [('radial','42.62'),('correlation','42.21'),('longitudinal','42.17 explicit polarizations')]]
out={'author_checks_only':True,'environment':{'python':platform.python_version(),'numpy':np.__version__,'scipy':scipy.__version__,'sympy':sy.__version__,'matplotlib':matplotlib.__version__},'checks':checks,'figures':manifest,'code_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'data_sha256':hashlib.sha256((R/'research/ch42-figure-data.json').read_bytes()).hexdigest()}
(R/'research/ch42-computation.json').write_text(json.dumps(out,indent=2),encoding='utf-8');print(json.dumps(out,indent=2))
