import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
z=np.linspace(0,4,801)
f,ax=plt.subplots(1,2,figsize=(9,3.8),layout='constrained')
ax[0].plot(z,np.sqrt(1+z*z),lw=2.3,color='#146aba',label='Charged longitudinal')
ax[0].plot(z,z,lw=2,color='#ba4c18',ls='--',label='Neutral comparison')
ax[0].set(xlabel='uk / ωₚ',ylabel='ω / ωₚ',xlim=(0,4),ylim=(0,4.4));ax[0].legend(fontsize=8)
ax[1].plot(z,np.exp(-z),lw=2.3,color='#146aba');ax[1].set(xlabel='x / λL',ylabel='B / B₀',xlim=(0,4),ylim=(0,1.05))
for a in ax:a.grid(alpha=.2)
f.savefig('book/research/ch54-figure.svg');f.savefig('book/research/ch54-figure.png',dpi=160)
print('points=801; charged at x=0:',np.sqrt(1+z[0]**2),'at x=1:',np.sqrt(2),'neutral at x=1:',1,'field at x=1:',np.exp(-1))
