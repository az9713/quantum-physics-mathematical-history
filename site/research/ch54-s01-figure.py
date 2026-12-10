import numpy as np, matplotlib.pyplot as plt
from scipy.integrate import quad
from scipy.optimize import brentq
from pathlib import Path
x=np.linspace(.15,.9,110)
def integ(t): return quad(lambda e: np.tanh(e/(2*t))/e, 0,1,epsabs=1e-11)[0]
y=np.array([brentq(lambda t: a*integ(t)-1,1e-6,2) for a in x])
fig,ax=plt.subplots(figsize=(7,4.2));ax.plot(x,y,color='#266b99',lw=2);ax.set(xlabel='dimensionless coupling λ',ylabel=r'$k_B T_c/\Omega$',title='Constant density of states: numerical gap equation');ax.grid(alpha=.25);fig.tight_layout();fig.savefig('book/research/ch54-s01-tc.svg');np.savetxt('book/research/ch54-s01-tc.csv',np.c_[x,y],delimiter=',',header='lambda,kBTc_over_Omega',comments='');print('lambda endpoints and Tc',x[0],y[0],x[-1],y[-1]);print('max residual',max(abs(a*integ(t)-1) for a,t in zip(x,y)))
