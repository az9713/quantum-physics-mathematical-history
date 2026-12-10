"""Finite-time resolution and finite-level coherent scattering teaching models."""
from pathlib import Path
import json,platform
import numpy as np
import scipy
from scipy.special import sici
from scipy.linalg import expm,eigvalsh
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
B=Path(__file__).resolve().parents[1]
plt.rcParams.update({'figure.facecolor':'#101419','axes.facecolor':'#101419',
 'axes.edgecolor':'#adbdcb','text.color':'#edf1f5','axes.labelcolor':'#edf1f5',
 'xtick.color':'#adbdcb','ytick.color':'#adbdcb','grid.color':'#354452',
 'font.family':'DejaVu Sans','font.size':11,'svg.fonttype':'none'})
COL=['#9ed4f2','#e9c68b','#c5a9ee']
def save(fig,name):
 for ext in ['svg','png']:fig.savefig(B/'figures'/f'ch11s01-{name}.{ext}',bbox_inches='tight',**({'dpi':160}if ext=='png'else{}))
 plt.close(fig)
es=np.linspace(-2,2,2401);times=[5.,20.,80.]
profiles=np.array([t/(2*np.pi)*np.sinc(es*t/(2*np.pi))**2 for t in times])
ts=np.geomspace(1,1000,500);d=.2;x=d*ts
tails=1-2/np.pi*(sici(x)[0]+(np.cos(x)-1)/x)
bounds=np.minimum(1.,4/(np.pi*ts*d))
fig,ax=plt.subplots(1,2,figsize=(11.4,4.0))
for i,t in enumerate(times):ax[0].plot(es,profiles[i],color=COL[i],label=f'τ = {t:g}')
ax[0].set(xlabel='energy mismatch E / E*',ylabel='normalized density E* δT(E)',title='Finite time resolves a band of energies')
ax[1].loglog(ts,tails,color=COL[0],label='exact tail mass')
ax[1].loglog(ts,bounds,'--',color=COL[1],label='min(1, proved upper bound)')
ax[1].set(xlabel='τ = T E* / ℏ',ylabel='mass outside |E| > 0.2 E*',title='A window misses algebraic tails')
for z in ax:z.grid(alpha=.6);z.legend(fontsize=9)
fig.tight_layout();save(fig,'energy-resolution')
us=np.unique(np.r_[np.linspace(1.2,2.65,600),2.])
G=lambda u,D:1/(u-D)-1/(u-1+D)
p1=G(us,3);p2=-2.5*G(us,5);total=p1+p2
scale=us*(us-1)**3
coherent=scale*total**2;separate=scale*(p1**2+p2**2)
fig,ax=plt.subplots(1,2,figsize=(11.4,4.0))
for y,c,l in zip([p1,p2,total],COL,['level 2 route sum','level 3 route sum','coherent total']):ax[0].plot(us,y,color=c,label=l)
ax[0].axhline(0,color='#718799',lw=.7);ax[0].set(xlabel='incoming energy u = ℏωa / E*',ylabel='matrix sum in units d*² / E*',title='Two intermediate levels cancel at u = 2')
ax[1].plot(us,coherent,color=COL[2],label='square of coherent total')
ax[1].plot(us,separate,'--',color=COL[1],label='sum of separate squared terms')
ax[1].set(xlabel='incoming energy u',ylabel='reduced differential cross section',title='The order of summing and squaring matters')
for z in ax:z.axvline(2,color='#718799',ls=':',lw=1);z.grid(alpha=.6);z.legend(fontsize=9)
fig.tight_layout();save(fig,'interference')

# Independent finite-matrix time evolution in the same effective four-level model.
occupations=[(a,b)for a in range(3)for b in range(3-a)]
nf=len(occupations);al=[]
for mode in [0,1]:
 A=np.zeros((nf,nf),complex)
 for j,v in enumerate(occupations):
  if v[mode]:
   w=list(v);w[mode]-=1;A[occupations.index(tuple(w)),j]=np.sqrt(v[mode])
 al.append(A)
D=np.zeros((4,4));D[0,2]=D[2,0]=D[1,2]=D[2,1]=D[0,3]=D[3,0]=1;D[1,3]=D[3,1]=-2.5
wa,wb=2.,1.
energies=np.array([v+wa*a+wb*b for v in [0.,1.,3.,5.]for a,b in occupations])
H0=np.diag(energies);V=np.kron(D,-1j*np.sqrt(wa)*(al[0]-al[0].conj().T)-1j*np.sqrt(wb)*(al[1]-al[1].conj().T))
II=occupations.index((1,0));FF=nf+occupations.index((0,1));xi=.005;T=.4
ST=lambda E:T if abs(E)<1e-14 else np.expm1(1j*E*T)/(1j*E)
b2=0j;tm=0j;paths=[]
for j,Ej in enumerate(energies):
 v=V[FF,j]*V[j,II]
 if abs(v)>1e-14:
  gap=Ej-energies[II];assert gap!=0
  b2+=1j*v/gap*(ST(energies[FF]-energies[II])-ST(energies[FF]-Ej));tm-=v/gap
  paths.append({'index':j,'atomic_label':j//nf,'occupation':occupations[j%nf],'gap':float(gap),'product':[float(v.real),float(v.imag)]})
U=expm(1j*H0*T)@expm(-1j*(H0+xi*V)*T)
exact=U[FF,II];normV=float(np.max(abs(eigvalsh(V))));r4=(abs(xi)*normV*T)**4/24
assert np.max(abs(V-V.conj().T))<1e-14
assert abs(tm)<1e-13
assert abs(exact-xi*xi*b2)<=r4
out={'environment':{'python':platform.python_version(),'numpy':np.__version__,'scipy':scipy.__version__,'matplotlib':matplotlib.__version__},
 'energy_resolution':{'energy':es.tolist(),'times':times,'profiles':profiles.tolist(),'tail_times':ts.tolist(),'window_halfwidth':d,'tails':tails.tolist(),'upper_bounds':bounds.tolist(),'normalization':'Unit integral on whole real axis, not finite displayed range.'},
 'interference':{'incoming_energy':us.tolist(),'level2':p1.tolist(),'level3':p2.tolist(),'total':total.tolist(),'reduced_coherent':coherent.tolist(),'separate_squares':separate.tolist(),'exact_u2_total':float(G(2.,3)-2.5*G(2.,5)),'exact_u2_separate_squares':float(G(2.,3)**2+(-2.5*G(2.,5))**2),'status':'Effective Hermitian finite-level model, not measured atomic data or a complete all-frequency atom.'},
 'finite_time':{'occupation_basis':occupations,'paths':paths,'xi':xi,'time':T,'norm_V':normV,'on_shell_T2':[float(tm.real),float(tm.imag)],'second_order_coefficient':[float(b2.real),float(b2.imag)],'exact_amplitude':[float(exact.real),float(exact.imag)],'absolute_amplitude_error':float(abs(exact-xi*xi*b2)),'proved_remainder_bound':r4,'units':'Dimensionless model ℏ=1, E*=1, field factor ℏ/(2epsilon0V)=1.'}}
(B/'code'/'ch11s01-results.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print(json.dumps(out['finite_time'],indent=2))
