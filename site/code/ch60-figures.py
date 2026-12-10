from pathlib import Path
import json,sys,hashlib
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
root=Path(__file__).resolve().parents[1]
t=np.linspace(0,3,301);s=np.linspace(0,1,301)
w=np.ones_like(t);z=np.sqrt(1+t*t);photon=np.zeros_like(t)
assert np.allclose((z*z-1),t*t)
fig,ax=plt.subplots(figsize=(7.2,4.3),constrained_layout=True)
ax.plot(t,z,label=r'$M_Z/(gv/2)=\sqrt{1+t^2}$',lw=2.5,color='#528cbd')
ax.plot(t,w,label=r'$M_W/(gv/2)=1$',lw=2,color='#d18b43')
ax.plot(t,photon,label=r'$M_A=0$',lw=2,ls='--',color='#5b9b70')
ax.set(xlabel=r'$t=g\prime/g$',ylabel=r'mass / $(gv/2)$',title='Vector masses in the tree-level doublet model',xlim=(0,3),ylim=(-.12,3.3));ax.grid(alpha=.2);ax.legend(loc='upper left')
for ext in ('svg','png'):fig.savefig(root/'figures'/f'ch60-masses.{ext}',dpi=160)
plt.close(fig)
fig,ax=plt.subplots(figsize=(7.2,4.3),constrained_layout=True)
ax.plot(s,s-.5,label=r'$e_L: -1/2+s_W^2$',lw=2.5,color='#528cbd')
ax.plot(s,s,label=r'$e_R: s_W^2$',lw=2.5,color='#d18b43')
ax.axhline(.5,color='#5b9b70',ls='--',label=r'$\nu_L: 1/2$')
ax.axhline(0,color='black',lw=.7);ax.set(xlabel=r'$s_W^2$',ylabel=r'$Z$ coefficient / $g_Z$',xlim=(0,1),title='Neutral-current coefficients');ax.grid(alpha=.2);ax.legend(loc='upper left')
for ext in ('svg','png'):fig.savefig(root/'figures'/f'ch60-currents.{ext}',dpi=160)
plt.close(fig)
files={f'{name}.{ext}':hashlib.sha256((root/'figures'/f'{name}.{ext}').read_bytes()).hexdigest() for name in ('ch60-masses','ch60-currents') for ext in ('svg','png')}
data={'mass_definition':'t=gprime/g; MZ/(gv/2)=sqrt(1+t^2), MW/(gv/2)=1, photon=0','current_definition':'Z/gZ: eL=-1/2+s²,eR=s²,νL=1/2','domain_and_samples':{'t':[0,3,301],'s²':[0,1,301]},'checks':{'t1_MZ_over_MW':float(np.sqrt(2)),'s2_quarter_eL':-.25,'s2_quarter_eR':.25},'python':sys.version,'numpy':np.__version__,'matplotlib':matplotlib.__version__,'files':files,'scope':'tree-level algebra, not experimental measurement'}
(root/'research'/'ch60-figures-data.json').write_text(json.dumps(data,indent=2),encoding='utf-8');print(json.dumps(data,indent=2))
