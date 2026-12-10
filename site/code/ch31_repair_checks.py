"""Focused verification for independent C31 mathematics review findings."""
from pathlib import Path
import json,itertools
import numpy as np
ROOT=Path(__file__).resolve().parents[1]
out={}
# The counterexample proves the newly explicit Hermiticity hypothesis is substantive.
H0=np.array([[0.,-2.],[0.,1.]])
V=np.array([[0.,1.],[1.,0.]])
out["nonhermitian_counterexample_eigenvalues"]=np.linalg.eigvals(H0+.1*V).tolist()
assert min(out["nonhermitian_counterexample_eigenvalues"])>0
# Arbitrary magnetic-zone representatives, including self-inverse classes.
rng=np.random.default_rng(310032)
rows=[]
for lengths in [(4,),(6,),(4,4),(4,6),(4,4,4)]:
 sites=list(itertools.product(*[range(L) for L in lengths]))
 A=[r for r in sites if sum(r)%2==0];B=[r for r in sites if sum(r)%2]
 full=list(itertools.product(*[range(L) for L in lengths]))
 def plusQ(k):return tuple((x+L//2)%L for x,L in zip(k,lengths))
 seen=set();reps=[]
 for k in full:
  if k not in seen:
   pair=[k,plusQ(k)]
   reps.append(pair[int(rng.integers(2))]);seen.update(pair)
 mom=np.array([[2*np.pi*x/L for x,L in zip(k,lengths)] for k in reps])
 FA=np.exp(-1j*[email omitted](A).T)/np.sqrt(len(A))
 FB=np.exp(-1j*[email omitted](B).T)/np.sqrt(len(B))
 orth=max(np.linalg.norm([email omitted]().T-np.eye(len(A))),np.linalg.norm([email omitted]().T-np.eye(len(A))))
 # Bond anomalous coefficient in representative modes, no operator approximation.
 K=np.zeros((len(A),len(B)))
 bindex={b:i for i,b in enumerate(B)}
 for i,r in enumerate(A):
  for d,L in enumerate(lengths):
   for sign in [-1,1]:
    z=list(r);z[d]=(z[d]+sign)%L;K[i,bindex[tuple(z)]]+=1
 exact=FA.conj()@[email omitted]().T
 expected=np.zeros_like(exact)
 self_minus=0
 for i,k in enumerate(reps):
  neg=tuple((-x)%L for x,L in zip(k,lengths))
  if neg in reps:j=reps.index(neg);sgn=1
  else:j=reps.index(plusQ(neg));sgn=-1
  gamma=np.cos(mom[i]).mean()
  expected[i,j]=2*len(lengths)*gamma*sgn
  if j==i and sgn==-1:
   self_minus+=1;assert abs(gamma)<1e-13
 err=np.linalg.norm(exact-expected)
 assert max(orth,err)<1e-12
 rows.append(dict(lengths=lengths,unitarity=orth,bond_transform_error=err,self_inverse_Q_classes=self_minus))
out["arbitrary_magnetic_representatives"]=rows
# Distinct-channel hopping: independent CAR matrices and tensor comparison.
def ann(m,j):
 a=np.zeros((1<<m,1<<m))
 for b in range(1<<m):
  if b>>j&1:a[b^(1<<j),b]=(-1)**((b&((1<<j)-1)).bit_count())
 return a
c=[ann(8,j) for j in range(8)]
T=np.zeros((256,256))
for i,j in [(0,2),(1,3),(4,6),(5,7)]:
 T-=c[j].T@c[i]+c[i].T@c[j]
# Sector tensor basis left one-hole mode first, right mode second.
ids=[(1<<i)|(1<<j) for i in range(4) for j in range(4,8)]
one=np.zeros((4,4))
one[0,2]=one[2,0]=one[1,3]=one[3,1]=-1
err=np.linalg.norm(T[np.ix_(ids,ids)]-np.kron(one,np.eye(4))-np.kron(np.eye(4),one))
assert err==0
out["distinct_channel_tensor_sign_residual"]=err
# Source 1950 contractions, with literal displayed factors.
pauli=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.diag([1.,-1.])]
I=np.eye(2)
def slot(a,n):return np.kron(np.kron(np.kron(a if n==0 else I,a if n==1 else I),a if n==2 else I),a if n==3 else I)
X=sum(slot(a,0)@slot(a,2) for a in pauli)
Y=sum(slot(a,3)@slot(a,1) for a in pauli)
Z=sum(np.kron(a,a) for a in pauli)
sing=np.array([0.,1.,-1.,0.])/np.sqrt(2)
embed=np.kron(np.eye(4),sing[:,None])
source=[]
for x in [0.,.2,.7,1.]:
 val=embed.conj().T@(((3+x*x)*np.eye(16)+(1-x*x)*X)@(np.eye(16)+Y))@embed/4
 target=((3+x*x)*np.eye(4)-(1-x*x)*Z)/4
 err=np.linalg.norm(val-target);assert err<1e-13
 source.append(dict(x=x,residual=err))
out["A50_finite_denominator_contraction"]=source
# Exact dimer identity avoiding subtraction in the error figure.
t=np.geomspace(1e-12,.35,200)
gap=8*t*t/(np.sqrt(1+16*t*t)+1)
assert np.max(abs((gap+gap*gap)-4*t*t))<1e-15
out["dimer_stable_identity_max"]=float(np.max(abs((gap+gap*gap)-4*t*t)))
# SU2 tensor weight count, including half-integer labels.
for L2 in range(7):
 for S2 in range(7):
  L,S=L2/2,S2/2
  for m2 in range(-(L2+S2),L2+S2+1,2):
   m=m2/2
   actual=sum(abs((m-x)*2-round((m-x)*2))<1e-12 and -S<=m-x<=S and abs(((m-x)+S)-round((m-x)+S))<1e-12 for x in np.arange(-L,L+1))
   formula=max(0,min(L,m+S)-max(-L,m-S)+1)
   assert actual==formula
out["weight_count_pairs"]=49
out["status"]="All focused author checks passed; independent recheck still required"
(ROOT/"research"/"ch31-math-repair-checks.json").write_text(json.dumps(out,indent=2),encoding="utf-8")
print(json.dumps(out,indent=2))
