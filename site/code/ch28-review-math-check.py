"""Independent C28 finite-matrix checks; no author module imports."""
from pathlib import Path
import itertools,json,hashlib,math
from fractions import Fraction
import numpy as np
from scipy.linalg import null_space
base=Path(__file__).resolve().parents[1]
out={'chapter_sha256':hashlib.sha256((base/'chapters/ch28.html').read_bytes()).hexdigest(),'sector_tests':[],'dimer_tests':[]}
for N in [4,6,8]:
 for downs in range(N//2+1):
  words=[sum(1<<j for j in c) for c in itertools.combinations(range(N),downs)]
  upper=[sum(1<<j for j in c) for c in itertools.combinations(range(N),downs-1)] if downs else []
  R=np.zeros((len(upper),len(words)))
  for j,w in enumerate(words):
   for k in range(N):
    if w>>k&1:R[upper.index(w^(1<<k)),j]=1
  Q=null_space(R) if upper else np.eye(len(words)); s=N/2-downs
  fs=math.comb(N,downs)-(math.comb(N,downs-1) if downs else 0)
  assert Q.shape[1]==fs
  def swap(i,j):
   P=np.zeros((len(words),len(words)))
   for k,w in enumerate(words):
    v=w^((1<<i)|(1<<j)) if ((w>>i)^(w>>j))&1 else w
    P[words.index(v),k]=1
   return P
  n=N/2;r=(s*(s+1)+n*n-2*n)/(n*(2*n-1));v=1-r*r;c=(3*r-1)/2-r*r
  dd=-(v+2*(N-2)*c)/math.comb(N-2,2)
  errors=[]
  for name,edges in [('cycle',[(i,(i+1)%N) for i in range(N)]),('complete',list(itertools.combinations(range(N),2)))]:
   z=2 if name=='cycle' else N-1;L=len(edges)
   H=-sum((swap(i,j) for i,j in edges),start=np.zeros((len(words),len(words))))
   A=Q.T@H@Q;mu=np.trace(A)/fs;var=np.trace(A@A)/fs-mu*mu
   claimed=L*(v+2*(z-1)*c+(L-2*z+1)*dd)
   err=max(abs(mu+L*r),abs(var-claimed));errors.append(err)
   out['sector_tests'].append({'N':N,'spin':s,'graph':name,'dimension':fs,'mean':float(mu),'variance':float(var),'error':float(err)})
  assert max(errors)<2e-11
# Build antisymmetric states inside the tensor product, independently of signs
# in a fermionic hopping implementation.
wedges=[]
for i,j in itertools.combinations(range(4),2):
 a=np.zeros((4,4));a[i,j]=1/np.sqrt(2);a[j,i]=-1/np.sqrt(2);wedges.append(a.ravel())
W=np.array(wedges).T
for t in [-1.,0.,.2,2.]:
 U=3.;h=np.zeros((4,4));h[0,2]=h[2,0]=h[1,3]=h[3,1]=-t
 H=np.kron(h,np.eye(4))+np.kron(np.eye(4),h)
 for i in range(4):
  for j in range(4):
   if i//2==j//2:H[4*i+j,4*i+j]+=U
 vals=np.linalg.eigvalsh(W.T@H@W);J=(math.sqrt(U*U+16*t*t)-U)/2
 err=np.max(abs(vals-np.array([-J,0,0,0,U,U+J])))
 assert err<1e-12
 out['dimer_tests'].append({'t':t,'spectrum':vals.tolist(),'error':float(err)})
out['max_sector_error']=max(a['error'] for a in out['sector_tests'])
out['original_HF13_exact_tests']=0
def char(n,s,cycles):
 p=[1]
 for k in cycles:
  q=p+[0]*k
  for j,a in enumerate(p):q[j+k]+=a
  p=q
 j=n-s
 return p[j]-(p[j-1] if j else 0)
for n in range(2,13):
 for s in range(n+1):
  den=math.factorial(n-s)*math.factorial(n+s+1)
  printed=[Fraction(math.factorial(2*n-2)*2*(2*s+1)*(s*s+s+n*n-2*n),den),
   Fraction(math.factorial(2*n-3)*2*(n-1)*(6*s**3+9*s*s+s*(2*n*n-10*n+3)+n*(n-5)),den),
   Fraction(4*math.factorial(2*n-4)*(2*s**5+5*s**4+4*s**3*(n*n-5*n+4)+s*s*(6*n*n-30*n+19)+2*s*(n**4-6*n**3+15*n*n-14*n+3)+n**4-6*n**3+14*n*n-9*n),den)]
  exact=[char(n,s,c+[1]*(2*n-sum(c))) for c in [[2],[3],[2,2]]]
  assert printed==exact,(n,s,printed,exact)
  out['original_HF13_exact_tests']+=3
(base/'reviews/ch28-review-math-results.json').write_text(json.dumps(out,indent=2))
print(json.dumps({'sha256':out['chapter_sha256'],'max_sector_error':out['max_sector_error'],'tests':len(out['sector_tests'])+len(out['dimer_tests'])},indent=2))
