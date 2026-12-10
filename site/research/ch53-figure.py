import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
x=np.linspace(-np.pi,np.pi,1201)
y=2*np.sin(x/2)**2; q=x*x/2
fig, ax=plt.subplots(figsize=(8,4.2),layout='constrained')
ax.plot(x,y,label='Exact: 1 − cos(ka)',color='#146aba',lw=2.3)
ax.plot(x,q,label='Quadratic: (ka)²/2',color='#ba4c18',ls='--',lw=2)
ax.set(xlabel='ka (dimensionless)',ylabel='Energy / J',xlim=(-np.pi,np.pi),ylim=(0,5.2))
ax.set_xticks([-np.pi,-np.pi/2,0,np.pi/2,np.pi],['−π','−π/2','0','π/2','π'])
ax.grid(alpha=.2);ax.legend();fig.savefig('book/research/ch53-figure.svg');fig.savefig('book/research/ch53-figure.png',dpi=140)
print('N=',len(x),'endpoint exact=',y[-1],'approx=',q[-1], 'maximum residual bound ratio=', np.max(np.divide(np.abs(y-q),x**4/24,out=np.zeros_like(x),where=np.abs(x)>0.01)))
