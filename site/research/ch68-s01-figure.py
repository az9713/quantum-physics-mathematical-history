import numpy as np, matplotlib.pyplot as plt
from scipy.integrate import quad
g=.2; nf=2.; omega=np.logspace(-9,-2,120); A=nf*g*g/(8*np.pi)*omega
exact=np.array([quad(lambda q:2*q*q/(q**3+a),0,2,epsabs=1e-9,epsrel=1e-9)[0] for a in A]);analytic=2/3*np.log1p(8/A)
fig,ax=plt.subplots(figsize=(7,4));ax.semilogx(omega,exact,label='quadrature',lw=2);ax.semilogx(omega,analytic,'--',label='analytic',lw=1.4);ax.set(xlabel=r'$|\omega|/\mu$',ylabel='angular integral',title=r'HDL magnetic angular integral ($g=0.2$, $N_f=2$)');ax.legend();ax.grid(alpha=.2);fig.tight_layout();fig.savefig('book/research/ch68-s01-kernel.svg');np.savetxt('book/research/ch68-s01-kernel.csv',np.c_[omega,exact,analytic],delimiter=',',header='omega_over_mu,quadrature,analytic',comments='');print('max abs difference',max(abs(exact-analytic)));print('endpoints',omega[0],exact[0],omega[-1],exact[-1])
