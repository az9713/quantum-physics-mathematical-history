"""Additional direct checks; no models, subagents, or browser rendering."""
from pathlib import Path
from itertools import permutations
import json,sympy as s
B=Path(__file__).resolve().parents[1]
out={}
# Harmonic projection on every homogeneous monomial through rank six.
x,y,z=s.symbols('x y z');coords=[x,y,z];r2=x*x+y*y+z*z
lap=lambda p:s.expand(sum(s.diff(p,v,2) for v in coords))
count=0
for ell in range(7):
 def proj(p):
  total=p;term=p;a=s.Rational(1)
  for k in range(1,ell//2+1):
   term=lap(term);a=-a/(4*k*(ell-k+s.Rational(1,2)));total+=a*r2**k*term
  return s.expand(total)
 for i in range(ell+1):
  for j in range(ell-i+1):
   p=x**i*y**j*z**(ell-i-j);hp=proj(p)
   assert lap(hp)==0 and s.expand(proj(hp)-hp)==0;count+=1
 if ell==4:assert proj(r2*r2)==0
out['harmonic_monomials']=count
# Unique SU(2) intertwiner.
a,b,c,d=s.symbols('a b c d');M=s.Matrix([[a,b],[c,d]])
pauli=[s.Matrix([[0,1],[1,0]]),s.Matrix([[0,-s.I],[s.I,0]]),s.diag(1,-1)]
sol=next(iter(s.linsolve(sum((list(M*s.conjugate(p)+p*M) for p in pauli),[]),(a,b,c,d))))
assert sol[0]==sol[3]==0 and s.simplify(sol[1]+sol[2])==0
assert len(set().union(*(v.free_symbols for v in sol)))==1
out['Yukawa_intertwiner_dimension']=1
# Lorentz compact-form Casimir primitive.
G=[]
for i,j in [(1,2),(1,3),(2,3)]:
 m=s.zeros(4);m[i,j]=1;m[j,i]=-1;G.append(m)
for i in [1,2,3]:
 m=s.zeros(4);m[0,i]=s.I;m[i,0]=s.I;G.append(m)
C=-sum((m*m for m in G),s.zeros(4));assert C==3*s.eye(4)
v=s.Matrix([1,2,3,4]);cs=[m*v for m in G]
assert -C.inv()*sum((m*c for m,c in zip(G,cs)),s.zeros(4,1))==v
for i in range(6):
 for j in range(6):assert G[i]*cs[j]-G[j]*cs[i]==(G[i]*G[j]-G[j]*G[i])*v
out['Lorentz_cocycle_checks']=36
# Noncommuting formal inverse and first nonzero insertion.
h=s.symbols('h');ms=[s.eye(2),s.Matrix([[1,2],[3,4]]),s.Matrix([[0,1],[-1,2]]),s.Matrix([[2,0],[1,-1]])]
qs=[s.eye(2)]
for n in range(1,4):qs.append(-sum((ms[k]*qs[n-k] for k in range(1,n+1)),s.zeros(2)))
pr=s.expand(sum((h**k*m for k,m in enumerate(ms)),s.zeros(2))*sum((h**k*q for k,q in enumerate(qs)),s.zeros(2)))
for i in range(2):
 for j in range(2):
  for n in range(4):assert s.expand(pr[i,j]).coeff(h,n)==int(i==j and n==0)
out['formal_inverse_orders']=3
# Every pair of linear extensions of four-label DAGs.
edges=[(i,j) for i in range(4) for j in range(i+1,4)];pairs=0
for mask in range(64):
 reach=[[False]*4 for _ in range(4)]
 for k,(i,j) in enumerate(edges):
  if mask&(1<<k):reach[i][j]=True
 for k in range(4):
  for i in range(4):
   for j in range(4):reach[i][j]|=reach[i][k] and reach[k][j]
 orders=[]
 for p in permutations(range(4)):
  pos={a:i for i,a in enumerate(p)}
  if all(not reach[i][j] or pos[i]<pos[j] for i in range(4) for j in range(4)):orders.append(p)
 for p in orders:
  for q in orders:
   work=list(p)
   for k,a in enumerate(q):
    j=work.index(a)
    while j>k:
     crossed=work[j-1];assert not reach[a][crossed] and not reach[crossed][a]
     work[j-1],work[j]=work[j],work[j-1];j-=1
   assert tuple(work)==q;pairs+=1
out['causal_order_extension_pairs']=pairs
out['result']='PASS'
out['scope']='exact finite regressions supporting the separately written analytic proofs'
(B/'reviews/root-six-chapter-exact-checks.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out))
