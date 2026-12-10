import math, json, sys
from scipy.integrate import quad, dblquad
import scipy
items=[]
for q in (0.2,1.,3.):
 def f(phi,r):
  a=r*math.cos(phi);b=r*math.sin(phi);d=r*r+1;d2=(a-q)**2+b*b+1
  return r*((a/d-(a-q)/d2)**2+(b/d-b/d2)**2)
 direct=dblquad(f,0,math.inf,lambda r:0,lambda r:2*math.pi,epsabs=1e-8)[0]
 formula=2*math.pi*quad(lambda t:math.log1p(t*(1-t)*q*q)+t*(1-t)*q*q/(1+t*(1-t)*q*q),0,1)[0]
 assert abs(direct-formula)<1e-7
 items.append({'q_over_m':q,'direct':direct,'feynman':formula,'difference':direct-formula})
matched=[]
for w in (1000.,10000.,100000.):
 x=.3;X=x*(1-x);cut=1/math.sqrt(w)
 def low(t):
  delta=(1+t)/(2*w*X);z=(cut/delta)**2
  return (1+t*t)/(1+t)**4*(math.log1p(z)-z/(1+z))
 il=math.pi**2*quad(low,0,math.inf,epsabs=1e-9)[0]
 def high(t):
  u=t*(1-t)
  return math.log1p(u*cut*cut)/(cut*cut)+2*u*math.log1p(1/(u*cut*cut)) if u else 0.
 ih=2*math.pi**2*quad(high,0,1,epsabs=1e-9)[0]
 asym=4*math.pi**2/3*(math.log(2*w*X)-.5)
 matched.append({'omega_over_m':w,'x':x,'cutoff_over_m':cut,'matched':il+ih,'asymptotic':asym,'difference':il+ih-asym})
assert abs(matched[-1]['difference']) < abs(matched[0]['difference'])
out={'matched_cases':matched,'python':sys.version,'scipy':scipy.__version__,'m':1,'cases':items,'scope':'numerical checks of transverse convolution; not exact all-angle validation'}
with open('book/research/ch43-matched-numerics.json','w',encoding='utf-8') as f:json.dump(out,f,indent=2)
print(json.dumps(out,indent=2))
