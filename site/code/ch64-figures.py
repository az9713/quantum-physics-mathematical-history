import numpy as np, matplotlib, matplotlib.pyplot as plt, scipy
from scipy.special import ive
from pathlib import Path
import hashlib,json,platform
root=Path(__file__).resolve().parents[1]
b=np.linspace(.05,8,400); k=-np.log(ive(1,b)/ive(0,b)); R=np.linspace(0,3,401); sigma=1.; em=2.; v=.15; es=sigma*R; gap=np.sqrt(((es-em)/2)**2+v*v); low=(es+em)/2-gap; high=(es+em)/2+gap
plt.style.use('dark_background'); fig,ax=plt.subplots(1,2,figsize=(11,4.2)); ax[0].plot(b,k,color='#67d5eb'); ax[0].set(xlabel=r'$\beta$',ylabel=r'$-\log[I_1(\beta)/I_0(\beta)]$',title='Exact two-dimensional U(1) area coefficient'); ax[1].plot(R,es,'--',color='#aaa',label='unmixed string'); ax[1].axhline(em,ls=':',color='#ccc',label='unmixed pair'); ax[1].plot(R,low,color='#f0bc70',label='lower mixed'); ax[1].plot(R,high,color='#76cbf1',label='upper mixed'); ax[1].set(xlabel='separation R (model units)',ylabel='energy (model units)',title='String–meson two-state illustration'); ax[1].legend(fontsize=8); fig.tight_layout()
files=[]
for ext in ('svg','png'):
 p=root/'figures'/('ch64-controlled-models.'+ext); fig.savefig(p,dpi=160); files.append({'file':str(p.name),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
out={'equations':'64.6 and 64.10','beta_range':[.05,8,400],'R_range':[0,3,401],'sigma':sigma,'pair_energy':em,'mixing':v,'crossing_gap':float(high[np.argmin(abs(R-2))]-low[np.argmin(abs(R-2))]),'models':'dimensionless illustrative; not measured QCD data','python':platform.python_version(),'numpy':np.__version__,'scipy':scipy.__version__,'matplotlib':matplotlib.__version__,'files':files}; (root/'research'/'ch64-figure-data.json').write_text(json.dumps(out,indent=2)); print(json.dumps(out,indent=2))
