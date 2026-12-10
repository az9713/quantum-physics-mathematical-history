import numpy as np
from scipy.optimize import brentq
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
x=np.linspace(.1,1.,300); bcs=1/np.sinh(1/x)
def rhs(m):
 if m==0:return 1.
 return np.sqrt(1+m*m)-m*m*np.arcsinh(1/m)
y=np.linspace(1,3,250)
njl=np.array([0. if z==1 else brentq(lambda m:rhs(m)-1/z,1e-14,10,xtol=1e-12) for z in y])
fig,ax=plt.subplots(1,2,figsize=(11,4.5),constrained_layout=True);fig.patch.set_facecolor('#101820')
for a in ax:
 a.set_facecolor('#101820');a.tick_params(colors='white');a.xaxis.label.set_color('white');a.yaxis.label.set_color('white');a.grid(alpha=.25)
 for sp in a.spines.values():sp.set_color('white')
ax[0].plot(x,bcs,color='#73daca',lw=2.5);ax[0].set(xlabel='pairing strength g ν',ylabel='BCS gap Δ / ω',xlim=(.1,1))
ax[1].plot(y,njl,color='#f3c66d',lw=2.5);ax[1].set(xlabel='chiral coupling λ / λc',ylabel='dynamical mass M / Λ',xlim=(1,3))
fig.savefig('book/research/ch52-gaps.svg',facecolor=fig.get_facecolor())
print('numpy',np.__version__,'matplotlib',matplotlib.__version__,'brentq xtol=1e-12')
for z in (.2,.5,1.):print(f'BCS gnu={z:.1f} Delta/omega={1/np.sinh(1/z):.10f}')
for z in (1.1,2.,3.):
 m=brentq(lambda v:rhs(v)-1/z,1e-14,10,xtol=1e-12)
 print(f'NJL lambda/lambdac={z:.1f} M/Lambda={m:.10f} residual={rhs(m)-1/z:.3e}')

