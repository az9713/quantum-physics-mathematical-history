import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
x=np.linspace(0,4,801);a=np.sqrt(1+x*x);h=np.sqrt(1.6**2+x*x)
f,ax=plt.subplots(figsize=(7,4.1),layout='constrained');ax.plot(x,a,lw=2.4,color='#146aba',label='Three vector polarizations');ax.plot(x,h,lw=2.3,color='#ba4c18',ls='--',label='Radial scalar, M / |m| = 1.6');ax.set(xlabel='k / |m|',ylabel='ω / |m|',xlim=(0,4),ylim=(0,4.5));ax.grid(alpha=.2);ax.legend();f.savefig('book/research/ch56-figure.svg');f.savefig('book/research/ch56-figure.png',dpi=160);print('samples=801; vector gap=',a[0],'; scalar gap=',h[0],'; vector at x=1=',np.sqrt(2),'; scalar at x=1=',np.sqrt(3.56))
