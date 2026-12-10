from pathlib import Path
import json, hashlib
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
n=list(range(6)); up=[x+1 for x in n]; down=[-x for x in n]; total=[a+b for a,b in zip(up,down)]
fig,ax=plt.subplots(figsize=(7,4)); ax.bar([x-.18 for x in n],up,width=.36,label='upward'); ax.bar([x+.18 for x in n],down,width=.36,label='downward'); ax.plot(n,total,'ko-',label='signed sum');ax.axhline(0,color='black',linewidth=.7); ax.set(xlabel='initial oscillator level n',ylabel='dimensionless signed strength',xticks=n); ax.legend(); fig.tight_layout(); out=Path('book/figures/ch11-s02-strengths.svg');fig.savefig(out);fig.savefig(out.with_suffix('.png'),dpi=160);plt.close(fig)
r={'model':'one-dimensional harmonic oscillator','n':n,'up':up,'down':down,'sum':total,'check_all_unity':all(x==1 for x in total),'figure_sha256':hashlib.sha256(out.read_bytes()).hexdigest(),'matplotlib':matplotlib.__version__};Path('book/research/ch11-s02-figure-results.json').write_text(json.dumps(r,indent=2),encoding='utf8');print(json.dumps(r))
