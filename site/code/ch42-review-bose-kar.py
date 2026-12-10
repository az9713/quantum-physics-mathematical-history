"""Check Bose-Kar source plus surface terms with independently manufactured smooth data."""
from pathlib import Path
import numpy as np, scipy, json, hashlib, math
from scipy.special import jv
from numpy.polynomial.legendre import leggauss
root=Path(__file__).resolve().parents[1]
R={'source':hashlib.sha256((root/'research/bose-corpus-audit-volume.pdf').read_bytes()).hexdigest(),'scipy':scipy.__version__}
c=1.7;radius=1.34;d=.26;b=.4;t=.26
def f(s):return np.exp(-(s-b)**2)
def exact(q,sign,n):
 # sign + for retarded integration; u measures time from the moving endpoint, into the tail.
 x,w=leggauss(n);r=(x[:,None]+1)*radius/2;dr=w[:,None]*radius/2
 u=(x+1)*5.;du=w*5
 def terms(r):
  h=t-sign*r/c;z=h-sign*u
  sigma=c*c*u*u+2*c*r*u
  Q=jv(1,q*np.sqrt(sigma))/np.sqrt(sigma)
  dQ=q*r*jv(2,q*np.sqrt(sigma))/sigma
  def src(l):return (((4*(l-b)**2-2)/c**2+q*q)*(1+d*r*r)-6*d)*f(l)
  cone=src(h)/r
  tail=-c*q*np.sum(du*Q*src(z),axis=-1,keepdims=True)
  Y=(1+d*r*r)*f(h)
  normal=2*d*r*f(h)/r+Y/r**2-sign*2*(h-b)*Y/(c*r)
  endpoint=-q*q*Y/2
  history=-c*q*np.sum(du*f(z)*(Q*2*d*r-(1+d*r*r)*dQ),axis=-1,keepdims=True)
  return cone,tail,normal,endpoint,history
 V=terms(r);S=terms(np.array([[radius]]))
 parts=[float(np.sum(r*r*dr*a))for a in V[:2]]+[float(radius**2*a.item())for a in S[2:]]
 return parts
for q in [0.,.003,.7,2.5]:
 for sign in [-1,1]:
  v=exact(q,sign,88);v2=exact(q,sign,140)
  R[str((q,sign))]={'volume cone, volume tail, boundary cone, endpoint, boundary history':v2,'abs residual':abs(sum(v2)-f(t)),'mesh change':max(abs(np.subtract(v,v2)))}
  assert abs(sum(v2)-f(t))<1e-10 and np.max(abs(np.subtract(v,v2)))<1e-10
# Finite differences at the cone of the *fixed* source-coordinate partials.
def Qt(th,r):
 sigma=(c*(th-t))**2-r**2
 return sum((-1.)**j*2.5**(2*j+1)*sigma**j/(2.**(2*j+1)*math.factorial(j)*math.factorial(j+1)) for j in range(6))
for sign in [-1,1]:
 eps=1e-5;h=t-sign*radius/c
 Dt=(Qt(h+eps,radius)-Qt(h-eps,radius))/(2*eps)
 Dr=(Qt(h,radius+eps)-Qt(h,radius-eps))/(2*eps)
 R['partials '+str(sign)]=[Dt,Dr,Dr-sign*Dt/c]
 assert abs(Dr-sign*Dt/c)<2e-8 and min(abs(Dt),abs(Dr))>1
print(R)
(root/'research/ch42-review-bose-kar.json').write_text(json.dumps(R,indent=2),'utf8')
