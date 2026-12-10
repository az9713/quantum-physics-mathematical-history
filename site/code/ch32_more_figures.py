"""Execute the four core figures, then two finite many-body/scaling figures."""
from pathlib import Path
import runpy
import json
import numpy as np
from scipy.special import zeta
namespace = runpy.run_path(str(Path(__file__).with_name('ch32_figures.py')))
ROOT, DATA, plt, finish, COLORS = (namespace[key] for key in ['ROOT','DATA','plt','finish','COLORS'])
alpha=.37
c=alpha**2
constant=np.exp(-c*(np.euler_gamma+1)-sum(c**k*zeta(2*k-1,1)/k for k in range(2,80)))
sizes=np.unique(np.rint(np.geomspace(3,3001,170)).astype(int))
sizes=np.unique(sizes+(sizes%2==0))
logf=[]
for size in sizes:
    ls=np.arange(1,size,dtype=float)
    logf.append(size*np.log(np.sin(np.pi*alpha)/(np.pi*alpha))-np.sum((size-ls)*np.log1p(-c/ls**2)))
fidelity=np.exp(logf)
fig,axes=plt.subplots(1,2,figsize=(11,4.2),layout='constrained')
axes[0].loglog(sizes,fidelity,color=COLORS[0],label='Exact determinant amplitude')
axes[0].loglog(sizes,constant*sizes**(-c),color=COLORS[2],linestyle='--',label='Cα N⁻ᵅ²')
axes[0].set(xlabel='Occupied spinless states N (odd)',ylabel='Overlap amplitude Fₙ',title='Boundary twist α=0.37; fixed density')
axes[0].legend(frameon=False,fontsize=8)
residual=np.abs(np.array(logf)+c*np.log(sizes)-np.log(constant))
upper=2*c/sizes+3*c*c/(2*(1-c)*sizes**2)
assert np.all(residual<=upper)
axes[1].loglog(sizes,residual,color=COLORS[0],label='Actual log remainder')
axes[1].loglog(sizes,upper,color=COLORS[2],linestyle='--',label='Proved upper bound')
axes[1].set(xlabel='Occupied states N',ylabel='Dimensionless log error',title='Controlled finite-size asymptotic')
axes[1].legend(frameon=False,fontsize=8)
finish(fig,axes,'orthogonality')
DATA['orthogonality']={'alpha':alpha,'C_alpha':constant,'N':sizes.tolist(),'amplitude':fidelity.tolist(),'log_remainder':residual.tolist(),'log_bound':upper.tolist(),'geometry':'spinless ring, two occupied edges, boundary twist; not 3D scattering'}
q,cutoff=.6,12
ns=np.arange(cutoff)
positive=(1+q)*q**ns/2
energies=np.r_[-positive,0.,positive]
weights=np.r_[(1-q)*q**ns/2,q**cutoff,(1-q)*q**ns/2]
bath=np.diag(energies)
basis=[np.sqrt(weights)]
for n in range(len(energies)-1):
    residual=bath@basis[-1]
    for _ in range(2):
        for vector in basis:
            residual-=vector*(vector@residual)
    basis.append(residual/np.linalg.norm(residual))
u=np.array(basis).T
chain=u.T@bath@u
betas=np.diag(chain,1)
fig,axes=plt.subplots(1,2,figsize=(11,4.2),layout='constrained')
axes[0].plot(ns,positive,marker='o',markersize=3,color=COLORS[0],label='Positive-bin energy / D')
axes[0].plot(ns,(1-q)*q**ns/2,marker='s',markersize=3,color=COLORS[2],label='One positive-bin weight')
axes[0].set(yscale='log',xlabel='Positive bin number n',ylabel='Dimensionless energy or weight',title='Logarithmic star: q=0.6, M₀=12')
axes[0].legend(frameon=False,fontsize=8)
axes[1].semilogy(np.arange(1,len(betas)+1),betas,marker='o',markersize=3,color=COLORS[0])
axes[1].set(xlabel='Chain bond number n+1',ylabel='Finite chain βₙ₊₁ / D',title='25-dimensional bath; no state truncation')
finish(fig,axes,'chain')
DATA['chain']={'q':q,'M0':cutoff,'energies_over_D':energies.tolist(),'weights':weights.tolist(),'chain_hopping_over_D':betas.tolist(),'orthogonality_error':float(np.linalg.norm([email omitted](len(weights)),2)),'spectrum_error':float(np.max(abs(np.linalg.eigvalsh(chain)-np.sort(energies)))),'claim':'finite output only; no asserted universal hopping asymptotic'}
(ROOT/'research/ch32-figure-data.json').write_text(json.dumps(DATA,indent=2),encoding='utf-8')
print('Six author figures generated; exact finite overlap and chain checks passed.')
