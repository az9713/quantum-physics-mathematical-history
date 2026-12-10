import json,sys,hashlib
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
root=Path(__file__).resolve().parents[1]
t=np.linspace(0,3,301);upper=(2+t*t+np.sqrt(4+t**4))/2;lower=(2+t*t-np.sqrt(4+t**4))/2
assert np.allclose(lower*upper,t*t) and np.allclose(lower+upper,2+t*t)
fig,ax=plt.subplots(figsize=(7.2,4.2),constrained_layout=True)
ax.plot(t,upper,color='#528cbd',lw=2.5,label=r'$m_+^2/(g^2v_1^2)$')
ax.plot(t,lower,color='#d18b43',lw=2.5,label=r'$m_-^2/(g^2v_1^2)$')
ax.set(xlabel=r'$t=v_2/v_1$',ylabel=r'vector mass squared / $(g^2v_1^2)$',title='Two gauge fields, two independent charged scalars',xlim=(0,3));ax.grid(alpha=.22);ax.legend(loc='upper left')
for ext in ('svg','png'):fig.savefig(root/'figures'/f'ch55-rank.{ext}',dpi=160)
plt.close(fig)
data={'matrix':'[[1,1],[1,1+t^2]]; v1>0, t=v2/v1>=0','domain':[0,3],'samples':301,'formula':'lambda±=(2+t²±sqrt(4+t⁴))/2','points':{str(x):[float((2+x*x-np.sqrt(4+x**4))/2),float((2+x*x+np.sqrt(4+x**4))/2)] for x in (0,1,2,3)},'python':sys.version,'numpy':np.__version__,'matplotlib':matplotlib.__version__,'files':{ext:hashlib.sha256((root/'figures'/f'ch55-rank.{ext}').read_bytes()).hexdigest() for ext in ('svg','png')}}
(root/'research'/'ch55-rank-data.json').write_text(json.dumps(data,indent=2),encoding='utf-8');print(json.dumps(data,indent=2))
