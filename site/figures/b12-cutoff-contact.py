"""Reproducible dimensionless illustrations; analytic proofs are in the reader."""
from pathlib import Path
import hashlib,json,math
import numpy as np
from scipy.integrate import quad
from scipy.special import exp1
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

P=Path(__file__).resolve().parent
def difference(u):
    return -math.exp(-u)*math.expm1(-u)
def g(u,a):
    if u==0:return 1.0 if a==0 else 0.0
    return u*difference(u)/(u+a)**2
def finite(a):
    cuts=sorted(set([0.0,min(a,1.0),max(a,1.0)]))
    value=0.0
    for lo,hi in zip(cuts,cuts[1:]):
        value+=quad(lambda u:g(u,a),lo,hi,epsabs=2e-13,epsrel=2e-13)[0]
    return value+quad(lambda u:g(u,a),cuts[-1],np.inf,epsabs=2e-13,epsrel=2e-13)[0]

a_values=np.logspace(-6,2,161)
rows=[{'a':float(a),'F':finite(float(a))} for a in a_values]
closed=[(1+r['a'])*math.exp(r['a'])*exp1(r['a'])-
        (1+2*r['a'])*math.exp(2*r['a'])*exp1(2*r['a']) for r in rows]
max_error=max(abs(r['F']-c) for r,c in zip(rows,closed))
assert max_error<2e-12
assert all(0<r['F']<=min(math.log(2),.75/r['a']**2)*(1+1e-11) for r in rows)
assert all(x['F']>y['F'] for x,y in zip(rows,rows[1:]))
u_values=np.linspace(0,6,301)
profiles=[{'a':a,'points':[[float(u),g(float(u),a)] for u in u_values]}
          for a in [0.0,.01,.1,1.0]]
data={'definitions':{'a':'delta*m^2','u':'delta*k^2','F':'16*pi^2*I_delta',
                    'g':'u*(exp(-u)-exp(-2*u))/(u+a)^2'},
      'integral_rows':rows,'integrand_profiles':profiles}
(P/'b12-cutoff-contact-data.json').write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8')

plt.rcParams.update({'font.size':16,'axes.titlesize':14.5,'svg.fonttype':'none','axes.spines.top':False,
                     'axes.spines.right':False})
fig,axes=plt.subplots(1,2,figsize=(10.8,4.25),layout='constrained')
ax=axes[0]
ax.semilogx(a_values,[r['F'] for r in rows],color='#12649b',lw=2.4,label=r'$F(a)$')
ax.axhline(math.log(2),color='#555555',lw=1.2,ls='--',label=r'limit $\log 2$')
tail=np.logspace(.5,2,80)
ax.semilogx(tail,.75/tail**2,color='#bd6429',lw=1.4,ls=':',label=r'$3/(4a^2)$')
ax.set(xlabel=r'$a=\delta m^2$',ylabel=r'$16\pi^2 I_\delta$',ylim=(0,.76),
       title='A finite ultraviolet remainder')
ax.legend(loc='lower left',frameon=False,fontsize=14)
ax.grid(alpha=.15)
ax=axes[1]
colors=['#111111','#12649b','#bd6429','#6f4a91']
for profile,color in zip(profiles,colors):
    points=np.array(profile['points'])
    label='0 (limiting curve)' if profile['a']==0 else str(profile['a'])
    ax.plot(points[:,0],points[:,1],color=color,lw=2,label='a = '+label)
ax.set(xlabel=r'$u=\delta |k|^2$',ylabel=r'$g_a(u)$',xlim=(0,6),ylim=(0,1.05),
       title='The rescaled integrable weight')
ax.legend(frameon=False,fontsize=14)
ax.grid(alpha=.15)
fig.savefig(P/'b12-cutoff-contact.svg')
fig.savefig(P/'b12-cutoff-contact.png',dpi=160)
plt.close(fig)

def digest(path):return hashlib.sha256(path.read_bytes()).hexdigest()
manifest={'scope':'Theoretical dimensionless illustration, not experimental data or proof by numerics',
 'method':'SciPy adaptive quadrature in split positive-u intervals; independent closed E1 expression compared',
 'closed_expression_max_absolute_discrepancy':float(max_error),
 'rows':len(rows),'profile_points':len(u_values),
 'assets':{name:digest(P/name) for name in ['b12-cutoff-contact.py','b12-cutoff-contact.svg',
   'b12-cutoff-contact.png','b12-cutoff-contact-data.json']}}
(P/'b12-cutoff-contact-manifest.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'rows':len(rows),'closed_expression_max_absolute_discrepancy':float(max_error)}))
