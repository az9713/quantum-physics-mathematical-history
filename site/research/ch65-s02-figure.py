from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
matplotlib.rcParams['svg.hashsalt']='ch65-s02-bubble'
import matplotlib.pyplot as plt
z=np.linspace(0,8,801); re=np.zeros_like(z);im=np.zeros_like(z)
for i,x in enumerate(z):
 if x==0:continue
 if x<4:
  a=np.sqrt(4/x-1);re[i]=2-2*a*np.arctan(1/a)
 elif x==4:re[i]=2
 else:
  v=np.sqrt(1-4/x);re[i]=2+v*np.log((1-v)/(1+v));im[i]=np.pi*v
assert abs(re[400]-2)<1e-12 and abs(im[400])<1e-12
fig,ax=plt.subplots(figsize=(7.2,4.1));fig.patch.set_facecolor('#101923');ax.set_facecolor('#101923');ax.plot(z,re,color='#63e6cb',lw=2.7,label='Real part');ax.plot(z,im,color='#ffbc78',lw=2.7,label='Imaginary part');ax.axvline(4,color='#aab9c7',ls='--',lw=1);ax.text(4.1,0.25,'two-pion threshold',color='#dbe6ec',fontsize=9);ax.set(xlabel=r'$s/M_\pi^2$',ylabel=r'$16\pi^2\,\overline{J}(s)$',xlim=(0,8));ax.tick_params(colors='#dbe6ec');ax.xaxis.label.set_color('#dbe6ec');ax.yaxis.label.set_color('#dbe6ec');[sp.set_color('#66788a') for sp in ax.spines.values()];ax.grid(alpha=.15);ax.legend(facecolor='#101923',labelcolor='#edf4f7',edgecolor='#66788a');fig.tight_layout();fig.savefig('book/research/ch65-s02-bubble.svg',metadata={'Date':None});plt.close(fig)
print('PASS threshold: real=2, imaginary=0; figure saved')
