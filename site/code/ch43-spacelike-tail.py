from pathlib import Path
import json, sys, platform, hashlib
import numpy as np, matplotlib, matplotlib.pyplot as plt
import mpmath as mp
root=Path(__file__).resolve().parents[1]
mp.mp.dps=40
r=np.linspace(.2,5,180)
def f(m,x):
 return float(1/(4*mp.pi**2*x*x) if m==0 else m*mp.besselk(1,m*x)/(4*mp.pi**2*x))
values={str(m):[f(m,float(x)) for x in r] for m in [0,1,2]}
checks=[]
for m,x in [(1,0.5),(1,2),(2,1)]:
 a=mp.quad(lambda u:mp.exp(-m*m*u-x*x/(4*u))/u**2,[0,1,mp.inf])/(16*mp.pi**2)
 b=mp.mpf(str(f(m,x)));err=abs((a-b)/a);assert err<mp.mpf('1e-14');checks.append({'kappa':m,'r':x,'relative_error':float(err)})
plt.rcParams.update({'svg.fonttype':'none','font.size':11})
fig,ax=plt.subplots(figsize=(7,4.2));fig.patch.set_facecolor('#101a2a');ax.set_facecolor('#101a2a')
for m,color in [(0,'#f5c26b'),(1,'#7dd3fc'),(2,'#c4b5fd')]:ax.plot(r,values[str(m)],color=color,lw=2,label=f'κ = {m}')
ax.set_yscale('log');ax.set_xlabel('separation r (arbitrary length unit)',color='white');ax.set_ylabel('Fκ(r²) (inverse length²)',color='white');ax.tick_params(colors='white');ax.grid(alpha=.2);ax.legend(facecolor='#17243a',labelcolor='white');fig.tight_layout()
out=root/'figures/ch43-spacelike-tail.svg';fig.savefig(out,facecolor=fig.get_facecolor());plt.close(fig)
data={'definition':'F_kappa(r^2) = kappa K_1(kappa r)/(4 pi^2 r), F_0=1/(4 pi^2 r^2); hbar=c=1','units':'arbitrary consistent inverse length and length','r':r.tolist(),'values':values,'precision':'mpmath 40 decimal digits then float64','checks':checks,'environment':{'python':sys.version,'numpy':np.__version__,'matplotlib':matplotlib.__version__,'mpmath':mp.__version__,'platform':platform.platform()},'svg_sha256':hashlib.sha256(out.read_bytes()).hexdigest()}
(root/'research/ch43-spacelike-tail-data.json').write_text(json.dumps(data,indent=2),encoding='utf-8')
print(json.dumps({'checks':checks,'svg_sha256':data['svg_sha256']},indent=2))
