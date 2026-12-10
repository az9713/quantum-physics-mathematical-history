import numpy as np, matplotlib, matplotlib.pyplot as plt, math,hashlib,json,platform
from pathlib import Path
b=Path(__file__).resolve().parents[1];N=3;x=np.linspace(-1,1,601);density=np.array([(N+1)/2*math.comb(N,k)*((1-x)/2)**k*((1+x)/2)**(N-k) for k in range(N+1)]);summed=density.sum(axis=0)
plt.style.use('dark_background');fig,ax=plt.subplots(figsize=(8,4.6));colors=['#6dd4e8','#eebc6b','#e895be','#a3dd89']
for k in range(N+1):ax.plot(x,density[k],label=f'm = {k-1.5:g}',color=colors[k]);
ax.plot(x,summed,'--',color='white',label='sum = 2');ax.set(xlabel=r'$x=\cos\theta$',ylabel=r'$2\pi |Y_{s,j,m}|^2$',title=r'Lowest multiplet: $s=j=3/2$');ax.legend(ncol=2,fontsize=9);fig.tight_layout();files=[]
for ext in ('svg','png'):
 p=b/'figures'/('ch47-s01-density.'+ext);fig.savefig(p,dpi=160);files.append({'file':p.name,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
out={'coupling_s':1.5,'j':1.5,'x_min':-1,'x_max':1,'samples':601,'density':'2π|Y|² per unit x; integral of each curve = 1','sum_exact':2,'max_sum_error':float(np.max(abs(summed-2))),'python':platform.python_version(),'numpy':np.__version__,'matplotlib':matplotlib.__version__,'files':files};(b/'research'/'ch47-s01-figure-data.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
