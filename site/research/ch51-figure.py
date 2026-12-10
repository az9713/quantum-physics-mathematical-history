import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
# Natural units: mu=1, M=0, g_R=5, cutoff is in units of mu.
mu=1.; M=0.; gr=5.
def integ(k):
    w=np.hypot(k,mu)
    return k*k/(w*(w-M)**2)/(4*np.pi**2)
def integral(cut): return quad(integ,0,cut,epsabs=1e-11,epsrel=1e-11)[0]
root=brentq(lambda z:gr**2*integral(z)-1,1,1000,xtol=1e-11)
x=np.linspace(0,1,501); spec=2*x*x*(3-2*x)
cuts=np.geomspace(.1,100,301); z=np.array([1-gr**2*integral(t) for t in cuts])
fig,axs=plt.subplots(1,2,figsize=(11,4.5),constrained_layout=True)
fig.patch.set_facecolor('#101820')
for a in axs:
 a.set_facecolor('#101820');a.tick_params(colors='white');a.xaxis.label.set_color('white');a.yaxis.label.set_color('white');a.grid(alpha=.25)
 for spine in a.spines.values(): spine.set_color('white')
axs[0].plot(x,spec,color='#73daca',lw=2.5);axs[0].set(xlabel='x = 2 electron energy / muon mass',ylabel='normalized density',xlim=(0,1),ylim=(0,2.1))
axs[1].semilogx(cuts,z,color='#f3c66d',lw=2.5);axs[1].axhline(0,color='white',lw=1);axs[1].axvline(root,color='#73daca',ls='--');axs[1].set(xlabel='cutoff / boson mass',ylabel='formal Z at fixed renormalized coupling')
fig.savefig('book/research/ch51-figure.svg',facecolor=fig.get_facecolor())
print('numpy',np.__version__,'matplotlib',matplotlib.__version__)
print('integral spectrum',quad(lambda v:2*v*v*(3-2*v),0,1)[0])
print('threshold cutoff/mu',format(root,'.10f'),'I',format(integral(root),'.12f'))
print('I(1)',format(integral(1),'.12f'),'I(100)',format(integral(100),'.12f'))
