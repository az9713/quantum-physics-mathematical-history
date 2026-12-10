import json,sys,hashlib
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
root=Path(__file__).resolve().parents[1]
k=np.linspace(0,3,301); massless=k; massive=np.sqrt(1+k*k)
assert np.isclose(massive[0],1) and np.all(massive>massless)
fig,ax=plt.subplots(figsize=(7.2,4.2),constrained_layout=True)
ax.plot(k,massive,color='#74c7ec',lw=2.5,label=r'massive vector: $\omega/ m_A=\sqrt{1+(k/m_A)^2}$')
ax.plot(k,massless,color='#efaf6d',lw=2,ls='--',label=r'massless comparison: $\omega/m_A=k/m_A$')
ax.set(xlabel=r'$k/m_A$',ylabel=r'$\omega/m_A$',xlim=(0,3),ylim=(0,3.3),title='Free dispersion in the quadratic model')
ax.grid(alpha=.22);ax.legend(loc='upper left',fontsize=9)
for ext in ('svg','png'): fig.savefig(root/'figures'/f'ch55-dispersion.{ext}',dpi=160)
plt.close(fig)
data={'definition':'omega/mA = sqrt(1+(k/mA)^2), comparison omega/mA=k/mA','units':'natural units, k and omega measured in mA','domain':[0,3],'samples':301,'selected':{str(x):{'massive':float(np.sqrt(1+x*x)),'massless':float(x)} for x in (0,1,2,3)},'mode_count':'three Proca polarizations; massless Maxwell comparison has two','python':sys.version,'numpy':np.__version__,'matplotlib':matplotlib.__version__,'files':{ext:hashlib.sha256((root/'figures'/f'ch55-dispersion.{ext}').read_bytes()).hexdigest() for ext in ('svg','png')}}
(root/'research'/'ch55-dispersion-data.json').write_text(json.dumps(data,indent=2),encoding='utf-8')
print(json.dumps(data,indent=2))
