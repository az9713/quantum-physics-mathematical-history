import math,json,sys
from pathlib import Path
from scipy.integrate import quad
import scipy
m=1.;q2=4.;mu2=1.;D=m*m+max(q2,mu2)/4
f=lambda x,z:m*m+x*(1-x)*z
limit=-quad(lambda x:math.log(f(x,q2)/f(x,mu2)),0,1,epsabs=1e-13,epsrel=1e-13)[0]/(16*math.pi**2)
def cut(z,L):
 def zterm(x):
  a=f(x,z);return math.log1p(L*L/a)+a/(L*L+a)-1
 return quad(zterm,0,1,epsabs=1e-13,epsrel=1e-13)[0]/(16*math.pi**2)
rows=[]
for L in [5.,10.,20.,50.]:
 value=cut(q2,L)-cut(mu2,L);err=abs(value-limit);bound=4*D/(16*math.pi**2*L*L);assert err<=bound
 rows.append({'Lambda':L,'difference':value,'absolute_error':err,'bound':bound})
r={'m':m,'Q_squared':q2,'mu_squared':mu2,'limit':limit,'integrator':'scipy.integrate.quad','epsabs':1e-13,'epsrel':1e-13,'python':sys.version.split()[0],'scipy':scipy.__version__,'rows':rows};Path('book/research/ch65-loop-check.json').write_text(json.dumps(r,indent=2),encoding='utf8');print(json.dumps(r,indent=2))
