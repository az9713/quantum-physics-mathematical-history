"""Executed C21 numerical checks and original quantitative illustrations.

Run from any directory: python book/code/ch21_checks.py.
SI geometry; momentum results in MeV/c and mass energies in MeV.
Historical table is a transcription, not generated or fitted raw data.
Synthetic finite-population enumeration is solely a check of the local error model.
"""
from pathlib import Path
import sys,platform,json,hashlib
from itertools import product
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

ROOT=Path(__file__).resolve().parents[1]
FIG=ROOT/'figures'; RES=ROOT/'research'
FIG.mkdir(exist_ok=True)
plt.rcParams.update({'font.size':11,'svg.fonttype':'none','figure.facecolor':'#f7f9fc','axes.facecolor':'#ffffff','axes.grid':True,'grid.alpha':.2,'savefig.facecolor':'#f7f9fc'})
C=299792458.; CONV=C/1e6 # MeV/c per T m for unit charge
ME=.51099895069 # 2022 CODATA MeV; a reference conversion, not historical fit
blue='#1965a6'; orange='#c45919'; gold='#c19600'
out={'environment':{'python':sys.version,'platform':platform.platform(),'numpy':np.__version__,'matplotlib':matplotlib.__version__},'random_sampling':False,'constants':{'c_m_s':C,'electron_rest_energy_MeV':ME,'electron_reference':'2022 CODATA'},'checks':{}}
def check(name,actual,expected,atol=1e-10,rtol=1e-10):
 actual=np.asarray(actual);expected=np.asarray(expected)
 err=float(np.max(np.abs(actual-expected)))
 assert np.allclose(actual,expected,atol=atol,rtol=rtol),(name,actual,expected)
 out['checks'][name]={'max_abs_error':err,'atol':atol,'rtol':rtol}
def save(fig,name):
 fig.savefig(FIG/f'ch21-{name}.svg',bbox_inches='tight');fig.savefig(FIG/f'ch21-{name}.png',dpi=160,bbox_inches='tight');plt.close(fig)

# Exact Lorentz solution in dimensionless time with gamma*m=1, qB=1.
t=np.linspace(0,8,1001); pp=.14; pz=.04
p=np.column_stack((pp*np.cos(t),-pp*np.sin(t),np.full_like(t,pz)))
dp=np.column_stack((-pp*np.sin(t),-pp*np.cos(t),np.zeros_like(t)))
check('analytic_Lorentz_force',dp,np.cross(p,[0,0,1]))
x=np.column_stack((pp*np.sin(t),pp*(np.cos(t)-1),pz*t))
check('transverse_radius',x[:,0]**2+(x[:,1]+pp)**2,pp**2)
check('constant_p_squared',np.sum(p*p,axis=1),pp**2+pz**2)

# Camera-plane singular values for arbitrary field and sight direction.
b=np.array([.3,.4,np.sqrt(.75)]); P=np.array([[1.,0,0],[0,1.,0]])
e1=np.cross(b,[1,0,0]);e1/=np.linalg.norm(e1);e2=np.cross(b,e1)
A=P@np.column_stack([e1,e2]);sv=np.linalg.svd(A,compute_uv=False)
check('projected_circle_singular_values',sv,[1,abs(b[2])])

# Exact sagitta and analytic Jacobian versus central differences.
B=1.5;L=.08;R=.14;s=R-np.sqrt(R*R-(L/2)**2);alpha=1.3
def infer(a):
 bb,ll,ss,aa=np.asarray(a).T
 rr=ll*ll/(8*ss)+ss/2
 return CONV*bb*rr/np.sin(aa)
a=np.array([B,L,s,alpha]);mom=infer(a)
J=np.array([mom/B,mom/R*L/(4*s),mom/R*(.5-L*L/(8*s*s)),-mom/np.tan(alpha)])
h=np.array([1e-5,1e-6,1e-7,1e-6]);fd=np.array([(infer(a+np.eye(4)[i]*h[i])-infer(a-np.eye(4)[i]*h[i]))/(2*h[i]) for i in range(4)])
check('sagitta_radius_inverse',L*L/(8*s)+s/2,R)
check('momentum_Jacobian_central_difference',J,fd,atol=2e-4,rtol=2e-8)
sigma=np.array([.01,.0005,.0002,.01]);cov=np.diag(sigma*sigma)
cov[1,2]=cov[2,1]=.2*sigma[1]*sigma[2]
assert np.min(np.linalg.eigvalsh(cov))>0
pred=J@cov@J
# Bounded errors with exactly the stated population covariance: four independent
# equiprobable signs have mean0/variance1; enumerate all16 outcomes.
chol=np.linalg.cholesky(cov)
extent=np.sum(np.abs(chol),axis=1)
lower=a-extent;upper=a+extent
assert lower[0]>0 and lower[1]>0 and lower[2]>0 and lower[3]>0 and upper[3]<np.pi
assert upper[2]<lower[1]/2
signs=np.array(list(product([-1.,1.],repeat=4)))
draw=a+signs@chol.T
vals=infer(draw);emp=vals.var(ddof=0)
check('bounded_sign_input_population_covariance',(draw-a).T@(draw-a)/16,cov,atol=1e-16,rtol=1e-12)
# Entrywise Hessian majorant on the full compact support box; consistent units
# are the numerical B[T], L[m], s[m], alpha[rad] coordinates used by infer().
bm,lm,sm,am=upper;sp=lower[2]
sinmin=min(np.sin(lower[3]),np.sin(upper[3]));cs=1/sinmin
ct=max(abs(np.cos(lower[3])),abs(np.cos(upper[3])))/sinmin
rm=lm*lm/(8*sp)+sm/2;rl=lm/(4*sp);rs=.5+lm*lm/(8*sp*sp)
Hm=np.zeros((4,4))
Hm[0,1]=CONV*rl*cs;Hm[0,2]=CONV*rs*cs;Hm[0,3]=CONV*rm*cs*ct
Hm[1,1]=CONV*bm*cs/(4*sp);Hm[1,2]=CONV*bm*cs*lm/(4*sp*sp)
Hm[1,3]=CONV*bm*rl*cs*ct;Hm[2,2]=CONV*bm*cs*lm*lm/(4*sp**3)
Hm[2,3]=CONV*bm*rs*cs*ct;Hm[3,3]=CONV*bm*rm*cs*(ct*ct+cs*cs)
Hm=Hm+np.triu(Hm,1).T
rbound=float(.5*extent@Hm@extent)
variance_error_bound=float(2*np.sqrt(pred)*rbound+rbound*rbound)
fourth_products=np.diag(cov)[:,None]*np.diag(cov)[None,:]+2*cov*cov-2*((chol*chol)@(chol*chol).T)
assert np.min(fourth_products)>0
rms_remainder_bound=float(.5*np.sum(Hm*np.sqrt(fourth_products)))
rms_variance_error_bound=float(2*np.sqrt(pred)*rms_remainder_bound+rms_remainder_bound**2)
assert abs(emp-pred)<variance_error_bound
out['synthetic_uncertainty']={'distribution':'a+chol(cov) epsilon; four independent equiprobable signs','inputs_B_T_L_m_s_m_alpha_rad':a.tolist(),'sigma_inputs':sigma.tolist(),'corr_L_s':.2,'support_lower':lower.tolist(),'support_upper':upper.tolist(),'p_MeV_c':float(mom),'J':J.tolist(),'linear_variance':float(pred),'linear_sd':float(np.sqrt(pred)),'finite_population_variance':float(emp),'finite_to_linear_variance':float(emp/pred),'enumerated_states':len(draw),'Hessian_entrywise_majorant':Hm.tolist(),'uniform_Taylor_remainder_bound_MeV_c':rbound,'population_variance_absolute_error_bound':variance_error_bound,'rms_Taylor_remainder_bound_MeV_c':rms_remainder_bound,'rms_population_variance_absolute_error_bound':rms_variance_error_bound,'historical_measurement':False}

# Energy-difference inverse for several positive synthetic masses.
P1=150.;P2=100.
for M in [.01,1.,100.,1000.]:
 delta=np.hypot(P1,M)-np.hypot(P2,M)
 e2=(P1*P1-P2*P2-delta*delta)/(2*delta)
 recovered=np.sqrt(max(0,e2*e2-P2*P2))
 check(f'deposit_inverse_mass_{M}',recovered,M,atol=5e-7,rtol=1e-8)
M=100.;beta=P1/np.hypot(P1,M)
check('mass_from_speed',P1*np.sqrt(beta**-2-1),M)
out['numbers']={'plate_rigidity_Tm':[.21,.075],'plate_radii_m':[.14,.05],'plate_transverse_pc_MeV':[CONV*.21,CONV*.075],'lowest_penetrating_pc_MeV':CONV*.45,'street_pc_MeV':CONV*.096,'street_inverse_square_mass_over_me':CONV*.096/ME*np.sqrt(5),'ideal_thick_plate_mean_fraction':2**(-1.96/.35),'ideal_Markov_bound_retaining_half':2*2**(-1.96/.35),'synthetic_beta_P150_M100':float(beta),'synthetic_deposit_P150_P100_M100':float(np.hypot(150,100)-np.hypot(100,100))}

# Finite-kick sagitta variance converges to D L^3/48.
for n in [100,1000,10000]:
 ell=.08;u=(np.arange(n)+.5)*ell/n;w=-np.minimum(u,ell-u)/2
 discrete=np.sum(w*w)*ell/n;exact=ell**3/48
 check(f'sagitta_kick_variance_n{n}',discrete,exact,atol=exact*1.01/n**2,rtol=1e-12)

# Two illustrative track arcs; tangent and circle coordinates saved exactly.
d=.006;ri=.14;ro=.05
f,ax=plt.subplots(figsize=(8.4,6.2))
ax.add_patch(Rectangle((-15.5,-d*50),19,d*100,color='#9ca3af',alpha=.6))
for rr,y0,lo,hi,col in [(ri,-d/2,-.06/ri,0,blue),(ro,d/2,0,1.2,orange)]:
 ph=np.linspace(lo,hi,200);xx=-rr+rr*np.cos(ph);yy=y0+rr*np.sin(ph)
 ax.plot(xx*100,yy*100,color=col,lw=2.7)
 ax.plot([-rr*100,0],[y0*100,y0*100],ls='--',color=col,alpha=.7)
 ax.plot(-rr*100,y0*100,'+',color=col,ms=9)
 mid=(lo+hi)/2;x0=-rr+rr*np.cos(mid);y1=y0+rr*np.sin(mid)
 tangent=np.array([-np.sin(mid),np.cos(mid)])*.012
 ax.annotate('',xy=(100*(x0+tangent[0]),100*(y1+tangent[1])),xytext=(100*x0,100*y1),arrowprops={'arrowstyle':'-|>','color':gold,'lw':2.5,'mutation_scale':19})
 check(f'plate_circle_R{rr}',(xx+rr)**2+(yy-y0)**2,rr*rr)
ax.plot([0,0],[-d*50,d*50],color='#334155',lw=2)
ax.text(-13.5,-1.2,'R = 14 cm',color=blue);ax.text(-5.4,1.0,'R = 5 cm',color=orange)
ax.text(-14.5,5.2,'B = 1.5 T into page\nq = +e, zero pitch')
ax.text(-14.5,-5.7,'6 mm absorber; arc lengths illustrative\nNo digitization; plate scattering omitted',fontsize=10)
ax.text(1.0,.2,'plate',fontsize=10,rotation=90,va='bottom')
ax.set(xlabel='x (cm)',ylabel='y (cm)',xlim=(-15.5,3.5),ylim=(-6.9,6.9),title='Rigidity scales of the 1933 track: computed illustration')
ax.set_aspect('equal',adjustable='box');save(f,'plate')

# Historical means exactly from AN36 Table III, no error bars inferred.
samples=[{'field_G':7900,'E_MeV':[31,75,123,177,272],'N':[29,65,18,13,21],'observed_MeV_cm':[42,82,178,191,358],'theory_MeV_cm':[50,110,175,248,378]}, {'field_G':4500,'E_MeV':[26,71,117,170],'N':[22,28,15,16],'observed_MeV_cm':[37,84,124,207],'theory_MeV_cm':[43,105,167,240]}]
assert sum(sum(a['N']) for a in samples)==227 # AN36 p267 text cross-check
f,ax=plt.subplots(figsize=(9,5.7))
for j,(a,col) in enumerate(zip(samples,[blue,orange])):
 E=np.array(a['E_MeV']);obs=np.array(a['observed_MeV_cm']);the=np.array(a['theory_MeV_cm'])
 ax.plot(E,obs,'o',color=col,label=f"Observed, {a['field_G']:,} G")
 ax.plot(E,the,'s',mfc='none',mec=col,label=f"Calculated, {a['field_G']:,} G")
 for xx,yy,nn in zip(E,obs,a['N']):
  offset=(-38,-12) if xx==177 and j==0 else ((-34,6) if xx==170 and j==1 else (4,7 if j==0 else -16))
  ax.annotate(f'n={nn}',(xx,yy),xytext=offset,textcoords='offset points',color=col,fontsize=9)
ax.set(xlim=(0,305),ylim=(0,425),xlabel='Mean electron-energy assignment (MeV)',ylabel='Mean energy loss in lead (MeV/cm)',title='1936 thin-plate data: means and contemporary calculation')
ax.legend(loc='upper left',fontsize=10);f.tight_layout();save(f,'loss')
out['historical_table_III']=samples

# Two unequal-pitch helices have an identical camera-along-field projection.
f=plt.figure(figsize=(12.2,5.6));ax=f.add_subplot(121,projection='3d');ax.set_proj_type('ortho');cam=f.add_subplot(122)
phi=np.linspace(0,2*np.pi,500);rr=.14
for hh,col,label in [(.02,blue,'pitch 2 cm/rad'),(.05,orange,'pitch 5 cm/rad')]:
 xx=rr*np.sin(phi);yy=rr*(np.cos(phi)-1);zz=hh*phi
 ax.plot(xx,yy,zz,color=col,label=label,lw=2)
 cam.plot(xx*100,yy*100,color=col,lw=2,ls='-' if hh==.02 else '--')
 check(f'helix_projection_pitch{hh}',xx*xx+(yy+rr)**2,rr*rr)
ax.set(xlim=(-.35,.35),ylim=(-.35,.35),zlim=(-.35,.35),xlabel='x (m)',ylabel='y (m)',zlabel='z (m)',title='True helices; B along +z')
ax.set_box_aspect((1,1,1));ax.view_init(elev=22,azim=-48);ax.legend(loc='upper left',fontsize=9)
cam.set(xlim=(-17,17),ylim=(-31,3),xlabel='camera x (cm)',ylabel='camera y (cm)',title='Camera along B: identical circle')
cam.set_aspect('equal',adjustable='box');f.subplots_adjust(left=.02,right=.98,bottom=.12,top=.9,wspace=.35);save(f,'helix')

# Distinguish the forward loss-versus-mass curve from independent calorimetry.
f,ax=plt.subplots(figsize=(8.5,5.0));mass=np.linspace(0,500,600)
loss=np.hypot(150,mass)-np.hypot(100,mass)
assert np.all(np.diff(loss)<0)
ax.plot(mass,loss,color=blue);syn=float(np.hypot(150,100)-np.hypot(100,100))
ax.plot([100],[syn],'o',color=orange);ax.axvline(100,color=orange,ls='--',alpha=.5);ax.axhline(syn,color=orange,ls='--',alpha=.5)
ax.annotate(f'Synthetic M = 100 MeV\nindependent loss = {syn:.4f} MeV',(100,syn),xytext=(195,36),arrowprops={'arrowstyle':'->'})
ax.set(xlabel='Assumed rest energy M = mc² (MeV)',ylabel='Predicted energy difference (MeV)',title='Fixed momenta p₁c = 150 MeV, p₂c = 100 MeV')
f.tight_layout();save(f,'mass')
out['figures']={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(FIG.glob('ch21-*.svg'))}
(RES/'ch21-checks.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
print(json.dumps({'checks':len(out['checks']),'numbers':out['numbers'],'synthetic_uncertainty':out['synthetic_uncertainty'],'figures':list(out['figures'])},indent=2))
