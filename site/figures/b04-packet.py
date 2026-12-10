"""Analytic free Gaussian packet; finite display interval is not normalization proof."""
from pathlib import Path
import csv,hashlib,json,math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

P=Path(__file__).resolve().parent
rows=[];fig,ax=plt.subplots(figsize=(8,4.4),layout='constrained')
grid=[-10+j/50 for j in range(1001)]
for tau,color in [(0,'#b34e18'),(1,'#287c87'),(3,'#6b5ca8')]:
    width=math.sqrt(1+tau*tau)
    density=[math.exp(-X*X/(width*width))/(math.sqrt(math.pi)*width) for X in grid]
    for X,value in zip(grid,density):rows.append({'X':X,'tau':tau,'dimensionless_density':value,'exact_dimensionless_variance':(1+tau*tau)/2})
    ax.plot(grid,density,lw=1.8,color=color,label=f'tau = {tau}')
ax.set(xlim=(-10,10),ylim=(0,.6),xlabel='X = x/b',ylabel='normalized density b |psi(bX,t)|²')
ax.spines[['top','right']].set_visible(False);ax.grid(alpha=.14);ax.legend(frameon=False)
fig.savefig(P/'b04-packet.svg',metadata={'Date':None,'Description':'Exact analytic free Gaussian packet density, not measured data. Normalization proven analytically in B04.'});plt.close(fig)
with (P/'b04-packet.csv').open('w',encoding='utf-8',newline='') as stream:
    writer=csv.DictWriter(stream,fieldnames=list(rows[0]));writer.writeheader();writer.writerows(rows)
data={'rows':len(rows),'formula':'exp(-X^2/(1+tau^2))/sqrt(pi*(1+tau^2))','normalization':'analytic integral over all real X equals one; finite plot is not used to assert it','hashes':{name:hashlib.sha256((P/name).read_bytes()).hexdigest() for name in ['b04-packet.svg','b04-packet.csv']}}
(P/'b04-packet-manifest.json').write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8');print(json.dumps(data))
