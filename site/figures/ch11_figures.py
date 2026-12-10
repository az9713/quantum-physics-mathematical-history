"""Executed teaching figures; all numerical spectra are finite projections."""
from pathlib import Path
import json, platform
import numpy as np
import scipy
from scipy.linalg import eigh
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
 fig.savefig(B/'figures'/f'ch11-{name}.svg',bbox_inches='tight')
 fig.savefig(B/'figures'/f'ch11-{name}.png',dpi=160,bbox_inches='tight')
 plt.close(fig)

# Exact rank-one products, in ordinary row/column convention.
E=lambda a,b:np.eye(3)[:,a,None]@np.eye(3)[None,b,:]
A=E(0,1); C=E(1,2); AC=A@C; CA=C@A
fig,ax=plt.subplots(1,4,figsize=(11.4,3.2))
for z,M,title in zip(ax,[A,C,AC,CA],['A = E01','B = E12','AB = E02','BA = 0']):
 z.imshow(M,vmin=0,vmax=1,cmap='Blues');z.set_title(title)
 z.set_xticks([0,1,2]);z.set_yticks([0,1,2]);z.set_xlabel('column / input label')
 for i in range(3):
  for j in range(3):z.text(j,i,str(int(M[i,j])),ha='center',va='center',color='white' if M[i,j] else '#10202b')
ax[0].set_ylabel('row / output label');fig.tight_layout();save(fig,'products')

def q4_matrix(N):
 """P_N Q_infinite^4 P_N, not the fourth power of P_N Q P_N."""
 n=np.arange(N+1,dtype=float);Q4=np.diag(6*n*n+6*n+3)
 for j in range(N-1):
  v=(4*j+6)*np.sqrt((j+1)*(j+2));Q4[j+2,j]=Q4[j,j+2]=v
 for j in range(N-3):
  v=np.sqrt((j+1)*(j+2)*(j+3)*(j+4));Q4[j+4,j]=Q4[j,j+4]=v
 return Q4
def spectrum(g,N):
 return eigh(np.diag(np.arange(N+1)+.5)+g*q4_matrix(N)/16,
             subset_by_index=[0,2],eigvals_only=True)
def perturb(g,n):
 return n+.5+3*g*(n*n+n+.5)/8-g*g*(34*n**3+51*n*n+59*n+21)/128
gs=np.linspace(.001,.08,81)
spec60=np.array([spectrum(g,60)for g in gs]);spec100=np.array([spectrum(g,100)for g in gs])
err=np.column_stack([abs(spec100[:,n]-perturb(gs,n))for n in range(3)])
fig,ax=plt.subplots(1,2,figsize=(11.4,4.1))
ax[0].plot(gs,spec100[:,0],color=COL[0],label='finite projection, N=100')
ax[0].plot(gs,perturb(gs,0),'--',color=COL[1],label='second-order polynomial')
ax[0].set(xlabel='g = λℏ/(mω₀³)',ylabel='ground energy / (ℏω₀)',title='Ground energy: a small correction')
for n in range(3):ax[1].loglog(gs,err[:,n],color=COL[n],label=f'n = {n}')
ax[1].set(xlabel='dimensionless coupling g',ylabel='absolute difference / (ℏω₀)',title='Difference from second-order polynomial')
for z in ax:z.grid(alpha=.6);z.legend(fontsize=9)
fig.tight_layout();save(fig,'quartic')

# Exact literal original normalization residual, independent of the precession label.
ns=np.arange(1,101);res=.5/(ns+1)
fig,ax=plt.subplots(1,2,figsize=(11.4,3.8))
ax[0].plot(ns,1+res,color=COL[0]);ax[0].axhline(1,color=COL[1],ls='--',label='printed radius condition')
ax[0].set(xlabel='original radial label n',ylabel='literal six-term sum / R²',title='Printed expressions under literal substitution')
ax[1].loglog(ns,res,color=COL[2]);ax[1].set(xlabel='original radial label n',ylabel='relative residual = 1/[2(n+1)]',title='Small at large n does not mean identically zero')
for z in ax:z.grid(alpha=.6)
ax[0].legend(fontsize=9);fig.tight_layout();save(fig,'rotator-residual')

output={'environment':{'python':platform.python_version(),'numpy':np.__version__,
 'scipy':scipy.__version__,'matplotlib':matplotlib.__version__},
 'products':{'A':A.tolist(),'B':C.tolist(),'AB':AC.tolist(),'BA':CA.tolist()},
 'quartic':{'g':gs.tolist(),'basis_max_labels':[60,100],
 'energy_N100':spec100.tolist(),'perturbation_absolute_differences':err.tolist(),
 'max_N60_N100_change':float(np.max(abs(spec60-spec100))),
 'limits':'Finite Hermitian projections compared; agreement is not a certified infinite-operator spectral error bound.'},
 'rotator':{'n':ns.tolist(),'relative_normalization_residual':res.tolist(),
 'n2_u0_normalization_ratio':7/6,
 'interpretation':'Literal original formula substitution only; cause of discrepancy unresolved.'}}
(B/'code'/'ch11-results.json').write_text(json.dumps(output,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'max_projection_change':output['quartic']['max_N60_N100_change'],
 'ground_g008_N100':float(spec100[-1,0]),'ground_g008_poly':float(perturb(gs[-1],0)),
 'figures':3}))
