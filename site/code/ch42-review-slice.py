"""Independent numerical diagnostics for Chapter 42 free fields."""
import numpy as np, scipy, platform, hashlib,json
from scipy.linalg import expm
from scipy.integrate import quad
from scipy.special import k1
from pathlib import Path
root=Path(__file__).resolve().parents[1]
html=root/'chapters/ch42.html'
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
R=dict(html=sha(html),numpy=np.__version__,scipy=scipy.__version__,python=platform.python_version())
def test(k,v,w,tol=2e-10):
 e=float(np.max(abs(np.asarray(v)-np.asarray(w))))
 assert e<tol,(k,e);R[k]=max(e,R.get(k,0))
rng=np.random.default_rng(420413)
p=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
I=np.eye(2);J=np.eye(4);B=np.diag([1.,-1.,-1.,-1.]);beta=np.diag([1.,1.,-1.,-1.]);a=np.array([np.kron(p[0],s) for s in p])
gamma=np.array([beta,*[beta@u for u in a]])
def frames(q,m):
 w=q[0];K=np.einsum('i,ijk->jk',q[1:],p)/(w+m)
 return [np.sqrt(w+m)*np.vstack(pair) for pair in [(I,K),(K,I)]]
def boost(v):
 l=np.linalg.norm(v);A=np.zeros((4,4));A[0,1:]=v;A[1:,0]=v
 return expm(A),expm(np.einsum('i,ijk->jk',v,a)/2)
def pol(q,m):
 k=q[1:];n=k/np.linalg.norm(k)
 if m:
  return np.vstack([k/m,np.eye(3)+np.outer(k,k)/m/(q[0]+m)])
 # Independent transverse frame, obtained by SVD
 return np.vstack([np.zeros(2),np.linalg.svd(n[None])[2][1:].T])
def exterior(q,F):
 V=(B@q)[:,None,None]*(B@F)[None,:,:]
 return (V-V.transpose(1,0,2)).reshape(16,-1)
def compensate(q,F):return F-np.outer(q,F[0]/q[0])
for m in (0.,.35,2.):
 for trial in range(12):
  k=rng.normal(size=3);w=np.hypot(np.linalg.norm(k),m);q=np.r_[w,k]
  L,S=boost(rng.normal(size=3)*.28);M,T=boost(rng.normal(size=3)*.27)
  r=L@q;u=M@r
  test('Lorentz metric',L.T@B@L,B)
  test('shell Jacobian',np.linalg.det(L[1:,1:]+np.outer(L[1:,0],k/w)),r[0]/w)
  U,V=frames(q,m);slash=np.einsum('i,ijk->jk',B@q,gamma)
  test('Dirac resolution',([email omitted]().T+frames(q*np.diag(B),m)[1]@frames(q*np.diag(B),m)[1].conj().T)/(2*w),J)
  for j,sign in enumerate([1,-1]):
   F,G,H=[frames(z,m)[j] for z in [q,r,u]]
   test('Dirac equation',(slash-sign*m*J)@F,0)
   test('spin sum',[email omitted]().T@beta,slash+sign*m*J)
   test('current',np.array([F.conj().T@beta@g@F for g in gamma]),2*q[:,None,None]*I)
   D=G.conj().T@S@F/(2*r[0]);D2=H.conj().T@T@G/(2*u[0])
   test('spin cocycle',D2@D,H.conj().T@T@S@F/(2*u[0]))
   test('spin unitarity',D.conj().T@D,I)
   test('active pullback',[email omitted]().T,np.linalg.solve(S,G))
  P=pol(q,m);P1=pol(r,m);P2=pol(u,m)
  D=-P1.T@B@L@P;D2=-P2.T@B@M@P1
  test('polarization metric',P.T@B@P,-np.eye(P.shape[1]))
  test('vector cocycle',D2@D,-P2.T@B@M@L@P)
  test('vector unitarity',D.T@D,np.eye(D.shape[0]))
  test('vector covariance',P1@D,L@P if m else compensate(r,L@P))
  A=exterior(q,P);K=exterior(q,J)
  test('curvature polynomial',A@A.T,-K@B@K.T)
  if m:
   test('Proca sum',P@P.T,-B+np.outer(q,q)/m**2)
   C=w*P[1:]-np.outer(k,P[0]);test('canonical frame',P[1:]@C.T,w*np.eye(3))
   test('longitudinal suppression',C@k,m*k)
   v=np.r_[w+.4,k];z=v@B@v-m*m
   test('off shell inverse',(-z*J+np.outer(v,B@v))@(-B+np.outer(v,v)/m**2)/z,B)
   test('contact coefficient',(-1+v[0]**2/m**2)/z,np.dot(k,k)/m**2/z+1/m**2)
  else:
   test('Maxwell projection',P[1:]@P[1:].T,np.eye(3)-np.outer(k,k)/w**2)
for m in (0.,.2,1.4):
 for r in (.4,1.,2.4):
  val=quad(lambda t:np.exp(-t-.25*(r*m)**2/t),0,np.inf,epsabs=1e-13,epsrel=1e-13)[0]
  test('spacelike correlation',val,m*r*k1(m*r) if m else 1.)
for r,s in [(2,.3),(1,.9),(3,-2)]:
 test('spherical mean',quad(lambda x:.5/np.sqrt(r*r+s*s-2*r*s*x),-1,1)[0],1/r)
for w in [.04,.7,3]:
 for z in [-1.3,0,2.4]:
  eps=.3
  t=quad(lambda x:np.exp(-eps*x)*np.cos(z*x)*np.exp(-1j*w*x)/w,0,np.inf,complex_func=True,epsabs=1e-12,epsrel=1e-12,limit=1000)[0]
  test('root prescription',t,1j/(2*w)*(1/(z-w+1j*eps)-1/(z+w-1j*eps)))
assert sha(html)==R['html']
(root/'research'/('ch42-review-slice-'+R['html'][:8]+'.json')).write_text(json.dumps(R,indent=2),'utf8')
print(R)
