"""Independent C34 finite probability and scalar integral checks.
No author computational code imported.
"""
from pathlib import Path
import itertools,json,math,hashlib
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import logsumexp,roots_hermitenorm
B=Path(__file__).resolve().parents[1]
out={'sha256':hashlib.sha256((B/'chapters/ch34.html').read_bytes()).hexdigest(),'noise':[],'vector':[],'SK':[],'hierarchy':[]}
for N,edges in [(3,[(0,1),(1,2),(2,0)]),(4,[(0,1),(1,2),(2,3)]),(4,[(0,1),(1,2),(2,3),(3,0)])]:
 S=np.array(list(itertools.product([-1,1],repeat=N)));J=np.array(list(itertools.product([-1,1],repeat=len(edges))))
 V=np.array([S[:,i]*S[:,j] for i,j in edges]).T
 for beta in [.0,.7,2.]:
  w=np.exp(beta*J@V.T-logsumexp(beta*J@V.T,axis=1)[:,None])
  C=np.einsum('as,si,sj->aij',w,S,S)
  dist=np.full((N,N),N);np.fill_diagonal(dist,0)
  for i,j in edges:dist[i,j]=dist[j,i]=1
  for k in range(N):dist=np.minimum(dist,dist[:,k,None]+dist[None,k,:])
  # Noise transition between sign configurations: a replacement has probability
  # p/2 of flipping a sign, not p. Include the unmodified value when redrawn equal.
  for p in [.2,.6,1.]:
   diff=(J[:,None,:]!=J[None,:,:]);T=np.prod(np.where(diff,p/2,1-p/2),axis=2)
   value=np.einsum('aij,ab,bij->',C,T,C)/(len(J)*N*N)
   rhs=np.mean((1-p)**dist)
   assert value<=rhs+1e-13
   out['noise'].append({'N':N,'edges':len(edges),'beta':beta,'p':p,'overlap2':float(value),'bound':float(rhs)})
def L(x):
 if x<.01:return x/3-x**3/45+2*x**5/945-x**7/4725
 return 1+2/np.expm1(2*x)-1/x if x<350 else 1-1/x
def Q(eta):return quad(lambda r:math.sqrt(2/math.pi)*r*r*math.exp(-r*r/2)*L(math.sqrt(eta)*r)**2,0,15,epsabs=2e-12)[0]
for w in [.1,.01,.001]:
 lam=3*(1+w);q=brentq(lambda q:Q(lam*q)/q-1,1e-9,1)
 pred=w/2-13*w*w/40
 out['vector'].append({'w':w,'q':q,'second_order':pred,'error_over_w3':(q-pred)/w**3})
def skq(b):
 def gap(q):
  y=b*math.sqrt(q)
  delta=quad(lambda x:1/math.cosh(x)**2*math.exp(-x*x/(2*y*y)),0,25,epsabs=2e-12)[0]*2/(math.sqrt(2*math.pi)*y)
  return 1-delta-q
 return brentq(gap,1e-9,1,xtol=2e-14)
for b in [1.05,1.2,2.,5.,20.,100.]:
 q=skq(b);y=b*math.sqrt(q)
 I4=quad(lambda x:math.cosh(x)**-4*math.exp(-x*x/(2*y*y)),0,25,epsabs=2e-12)[0]*2/(math.sqrt(2*math.pi)*y)
 entropy=quad(lambda x:(math.log1p(math.exp(-2*x))+2*x/(math.exp(2*x)+1))*math.exp(-x*x/(2*y*y)),0,25,epsabs=2e-12)[0]*2/(math.sqrt(2*math.pi)*y)-b*b*(1-q)**2/4
 assert b*b*I4>1
 out['SK'].append({'b':b,'q':q,'AT_factor':b*b*I4,'entropy':entropy})
# Direct two-level Gaussian integral, independently of author's interpolation.
g,wt=roots_hermitenorm(110);wt=wt/math.sqrt(2*math.pi)
def P1(b,q0,q1,u):
 x=b*(math.sqrt(q0)*g[:,None]+math.sqrt(q1-q0)*g[None,:])
 lc=np.logaddexp(x,-x)-math.log(2)
 return math.log(2)+np.dot(wt,logsumexp(u*lc+np.log(wt)[None,:],axis=1)/u)+b*b/4*((1-q1)**2-u*(q1*q1-q0*q0))
for b in [1.2,1.5,2.]:
 q=skq(b);at=next(x['AT_factor'] for x in out['SK'] if x['b']==b) if b in [1.2,2.] else None
 # Choose u close enough to1 and a small positive extra variance.
 u=.95;dq=.01
 initial=P1(b,q,q,u);new=P1(b,q,q+dq,u)
 out['hierarchy'].append({'b':b,'q':q,'u':u,'extra_variance':dq,'difference':new-initial})
 assert new<initial
out['status']='all assertions passed; quadratures numerical, not certified remainder bounds'
(B/'reviews/ch34-review-check-results.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
