"""Exact integer multiplicities and their entropy-per-label comparison."""
from pathlib import Path
import csv,hashlib,json,math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

P=Path(__file__).resolve().parent
rows=[]
def entropy(p):
    return sum(-x*math.log(x) for x in (p,1-p) if x)
fig,ax=plt.subplots(figsize=(8,4.4),layout='constrained')
grid=[j/1000 for j in range(1001)]
ax.plot(grid,[entropy(p) for p in grid],color='#232c34',lw=1.8,label='binary entropy H(p)')
for N,color,marker in [(10,'#b34e18','o'),(50,'#287c87','s'),(200,'#6b5ca8','.')]:
    x=[];y=[]
    for n in range(N+1):
        p=n/N;count=math.comb(N,n);value=math.log(count)/N;h=entropy(p)
        bound=3*(1+math.log(N+1))/N
        assert abs(value-h)<=bound+1e-13
        assert value<=h+1e-13
        rows.append({'N':N,'n':n,'p':p,'multiplicity':str(count),'log_count_per_label':value,'entropy':h,'absolute_gap':abs(value-h),'proved_uniform_error_bound':bound})
        x.append(p);y.append(value)
    ax.scatter(x,y,s=13 if N<200 else 10,marker=marker,color=color,label=f'exact counts, N={N}',alpha=.9)
ax.set(xlim=(0,1),ylim=(-.015,.73),xlabel='fraction p = n/N in state 1',ylabel='dimensionless entropy per label')
ax.spines[['top','right']].set_visible(False);ax.grid(alpha=.14);ax.legend(frameon=False,fontsize=9,loc='lower center')
fig.savefig(P/'b02-counting.svg',metadata={'Date':None,'Description':'Exact finite binomial counts, not experimental data. Mathematical error bound proven in B02.'})
plt.close(fig)
with (P/'b02-counting.csv').open('w',encoding='utf-8',newline='') as stream:
    writer=csv.DictWriter(stream,fieldnames=list(rows[0]));writer.writeheader();writer.writerows(rows)
data={'rows':len(rows),'source':'exact Python integer binomial coefficients; floating logarithms only for plotted coordinates','claim':'finite plotted values illustrate a separately proved uniform theorem; not a numerical proof of it','hashes':{name:hashlib.sha256((P/name).read_bytes()).hexdigest() for name in ['b02-counting.svg','b02-counting.csv']}}
(P/'b02-counting-manifest.json').write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8')
print(json.dumps(data))
