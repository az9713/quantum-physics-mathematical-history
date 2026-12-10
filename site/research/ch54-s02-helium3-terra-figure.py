import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
E=np.linspace(.002,3,4000); a=np.sqrt(1.5); x=E/a
abm=np.where(x<1,x*np.arctanh(np.minimum(x,1-1e-14)),x*np.arctanh(np.minimum(1/x,1-1e-14)))
bw=np.full_like(E,np.nan); bw[E<1]=0; mask=E>1;bw[mask]=E[mask]/np.sqrt(E[mask]**2-1)
fig,ax=plt.subplots(figsize=(7.2,4.2));ax.plot(E,abm,label='ABM: point nodes',color='#aa7130');ax.plot(E[E<1],bw[E<1],label='BW: full gap',color='#326399');ax.plot(E[E>1],bw[E>1],color='#326399');ax.axhline(1,color='gray',lw=.8,ls='--');ax.axvline(a,color='#aa7130',lw=.7,ls=':');ax.set(xlim=(0,3),ylim=(0,3.5),xlabel='Energy E / Δ',ylabel='N(E) / N normal(0)',title='Mean-field density of states at equal RMS gap');ax.legend(frameon=False);fig.tight_layout();out=Path('book/research/ch54-s02-helium3-terra-dos.svg');fig.savefig(out);print(out)

