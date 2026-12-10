import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
x=np.geomspace(10,100000,400)
fig,ax=plt.subplots(figsize=(7,4.3),layout='constrained')
for nf in [3,5,8]:
 b=(33-2*nf)/3
 y=2*np.pi/(b*np.log(x))
 ax.plot(x,y,label=fr'$n_f={nf}$')
 print(f'n_f={nf}: b0={b:.12g}, alpha(10)={y[0]:.12g}, alpha(100000)={y[-1]:.12g}')
ax.set_xscale('log');ax.set(xlabel=r'$Q/\Lambda$ (dimensionless)',ylabel=r'One-loop $\alpha(Q)$',ylim=(0,None));ax.grid(alpha=.25);ax.legend();fig.savefig('book/research/ch63-running.svg');fig.savefig('book/research/ch63-running.png',dpi=150)
