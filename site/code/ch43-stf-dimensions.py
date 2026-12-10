from pathlib import Path
from math import comb
import json,sys,platform,hashlib
import matplotlib,matplotlib.pyplot as plt
root=Path(__file__).resolve().parents[1]
f=list(range(9));total=[comb(n+2,2) for n in f];physical=[2*n+1 for n in f];trace=[comb(n,2) if n>=2 else 0 for n in f]
assert all(a+b==c for a,b,c in zip(physical,trace,total))
plt.rcParams.update({'svg.fonttype':'none','font.size':11})
fig,ax=plt.subplots(figsize=(7,4));fig.patch.set_facecolor('#101a2a');ax.set_facecolor('#101a2a')
ax.bar(f,physical,color='#7dd3fc',label='trace-free spin f');ax.bar(f,trace,bottom=physical,color='#c4b5fd',label='trace sector')
ax.set_xlabel('integer spin f',color='white');ax.set_ylabel('complex polarization components',color='white');ax.set_xticks(f);ax.tick_params(colors='white');ax.grid(axis='y',alpha=.2);ax.legend(facecolor='#17243a',labelcolor='white');fig.tight_layout()
out=root/'figures/ch43-stf-dimensions.svg';fig.savefig(out,facecolor=fig.get_facecolor());plt.close(fig)
data={'f':f,'total':total,'physical':physical,'trace':trace,'definition':'total=(f+2 choose 2), physical=2f+1, trace=(f choose 2), exact integer arithmetic','units':'component counts','environment':{'python':sys.version,'matplotlib':matplotlib.__version__,'platform':platform.platform()},'svg_sha256':hashlib.sha256(out.read_bytes()).hexdigest()}
(root/'research/ch43-stf-dimensions-data.json').write_text(json.dumps(data,indent=2),encoding='utf-8');print(data['svg_sha256'])
