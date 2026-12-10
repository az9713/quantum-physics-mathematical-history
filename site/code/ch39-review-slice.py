"""Independent layer transfer versus Volterra/effective range and oscillator-channel integrations."""
import mpmath as mp,numpy as np,scipy
from scipy.integrate import quad
from scipy.special import gammainc,gammaln,roots_hermite,eval_hermite
from pathlib import Path
import json
mp.mp.dps=48;R=mp.mpf(1)
def state(layer,k=0,r=R):
 u,v=0,1;l=0
 for b,V in layer:
  h=min(r,b)-l
  if h<=0:break
  p=mp.sqrt(k*k-V);c=mp.cos(h*p);d=h*mp.sinc(h*p)
  u,v=c*u+d*v,-p*p*d*u+c*v
  l=b
 return mp.re(u),mp.re(v)
rows=[]
for layer in [[(1,-1)],[(1,4)],[(.25,-8),(.5,3),(1,-2)],[(.5,13),(1,-12)],[(1,-2.46)]]:
 a,b=state(layer);length=1-a/b
 def K(k):
  u,v=state(layer,k);c=mp.cos(k);s=mp.sinc(k)
  return (c*v+k*k*s*u)/(c*u-s*v)
 re=mp.diff(K,mp.mpf(0),2)
 integral=2*mp.quad(lambda x:(1-x/length)**2-(state(layer,r=x)[0]/(a-b))**2,[0]+[i[0] for i in layer])
 assert abs(re-integral)<1e-34
 rows.append([float(length),float(re),float(abs(integral-re))])
osc=[]
for x in [.2,1,1.1,3.4,20.5,100.]:
 total=0
 for n in range(int(np.ceil(x))):
  z=np.sqrt(x*(x-n));l=2*x-n-2*z;u=l+4*z
  def f(t):
   eta=2*x-n-2*z*t
   return 2*z/x*np.exp(-eta+n*np.log(eta)-gammaln(1+n))
  p=quad(f,-1,1,epsabs=1e-13)[0]
  assert abs(p-(gammainc(n+1,u)-gammainc(n+1,l))/x)<2e-13
  total+=p
 osc.append([x,total])
for x in [1000.5,10000.5]:
 n=np.arange(x);z=np.sqrt(x*(x-n));total=np.sum(gammainc(n+1,2*x-n+2*z)-gammainc(n+1,2*x-n-2*z))/x
 osc.append([x,total])
nodes,ws=roots_hermite(96)
herr=max(abs(np.sum(ws*eval_hermite(n,nodes)*np.exp(1j*q*nodes))-np.sqrt(np.pi)*(1j*q)**n*np.exp(-q*q/4))/np.sqrt(2**n*float(mp.factorial(n))*np.pi) for n in range(10) for q in [0,.5,1.3,4])
assert herr<1e-13
for A in [1,1.1,2,10,100]:
 alpha=((A-1)/(A+1))**2
 direction=quad(lambda t:(1+A*t)/np.sqrt(1+A*A+2*A*t)/2,-1,1)[0]
 assert abs(direction-2/(3*A))<1e-11
 for j in (1,2):
  a=quad(lambda t:(-np.log(t))**j/(1-alpha),alpha,1)[0]
  L=0 if not alpha else np.log(alpha)
  b=1+alpha*L/(1-alpha) if j==1 else 2-alpha*(L**2-2*L)/(1-alpha)
  assert abs(a-b)<1e-10
out=dict(mpmath=mp.__version__,scipy=scipy.__version__,layers=rows,oscillator=osc,hermite_max=herr)
print(out);(Path(__file__).resolve().parents[1]/'research/ch39-review-slice.json').write_text(json.dumps(out,indent=2),'utf8')
