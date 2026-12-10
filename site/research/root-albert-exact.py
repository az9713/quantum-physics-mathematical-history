"""Independent exact-integer polarized Albert identity checker.
This is verification evidence, not a substitute for the author's explanatory proof.
Cayley-Dickson convention: (a,b)(c,d)=(ac-conj(d)b, da+b conj(c)).
J=AB+BA on Hermitian 3x3 octonionic matrices. No floating point.
"""
from pathlib import Path
from itertools import combinations_with_replacement,permutations
from collections import Counter
import hashlib,json,time
B=Path(__file__).resolve().parents[1]
def plus(a,b,scale=1):
 r=dict(a)
 for i,v in b.items():
  r[i]=r.get(i,0)+scale*v
  if not r[i]:del r[i]
 return r
def qmul(i,j):
 if i==0:return j,1
 if j==0:return i,1
 if i==j:return 0,-1
 for a,b,c in [(1,2,3),(2,3,1),(3,1,2)]:
  if (i,j)==(a,b):return c,1
  if (j,i)==(a,b):return c,-1
 raise AssertionError((i,j))
def omul(i,j):
 # Four cases of the explicitly stated pair rule.
 if i<4 and j<4:return qmul(i,j)
 if i<4 and j>=4:
  k,s=qmul(j-4,i);return k+4,s
 if i>=4 and j<4:
  k,s=qmul(i-4,j);return k+4,s*(1 if j==0 else -1)
 k,s=qmul(j-4,i-4);return k,-s*(1 if j==4 else -1)
OT=[[omul(i,j) for j in range(8)] for i in range(8)]
def octmul(a,b):
 r={}
 for i,x in a.items():
  for j,y in b.items():
   k,s=OT[i][j];r=plus(r,{k:s*x*y})
 return r
def mmul(a,b):
 r={}
 for (i,k),x in a.items():
  for (k1,j),y in b.items():
   if k1==k:
    z=plus(r.get((i,j),{}),octmul(x,y))
    if z:r[i,j]=z
    elif (i,j) in r:del r[i,j]
 return r
def madd(a,b):
 r={k:dict(v) for k,v in a.items()}
 for k,v in b.items():
  z=plus(r.get(k,{}),v)
  if z:r[k]=z
  elif k in r:del r[k]
 return r
edges=[(0,1),(0,2),(1,2)]
basis=[{(i,i):{0:1}} for i in range(3)]
for i,j in edges:
 for t in range(8):basis.append({(i,j):{t:1},(j,i):{t:1 if t==0 else -1}})
def coords(m):
 r={}
 for i in range(3):
  d=m.get((i,i),{});assert set(d)<={0}
  if d.get(0):r[i]=d[0]
 for e,(i,j) in enumerate(edges):
  a=m.get((i,j),{});c={t:v*(1 if t==0 else -1) for t,v in a.items()}
  assert m.get((j,i),{})==c
  for t,v in a.items():r[3+8*e+t]=v
 return r
T=[[coords(madd(mmul(a,b),mmul(b,a))) for b in basis] for a in basis]
def J(a,b):
 r={}
 for i,x in a.items():
  for j,y in b.items():r=plus(r,{k:x*y*v for k,v in T[i][j].items()})
 return r
U=[{i:1} for i in range(27)]
def polarized(a,b,c,y):
 r={}
 # Repeated permutations deliberately counted with multiplicity.
 for i,j,k in permutations((a,b,c)):
  xx=T[i][j]
  r=plus(r,J(J(xx,U[y]),U[k]))
  r=plus(r,J(xx,T[y][k]),-1)
 return r
start=time.time();counts=Counter()
for a,b,c in combinations_with_replacement(range(27),3):
 for y in range(27):
  z=polarized(a,b,c,y)
  if z:raise AssertionError({'basis':(a,b,c,y),'residual':z})
  counts['all_equal' if a==c else 'one_pair' if a==b or b==c else 'all_distinct']+=1
# Additional independent octonion witnesses and norm relations.
for i in range(1,8):assert OT[i][i]==(0,-1)
assoc=plus(octmul(octmul({1:1},{2:1}),{4:1}),octmul({1:1},octmul({2:1},{4:1})),-1)
assert assoc=={7:2}
out={'scope':'Exact-integer exhaustive basis verification of fully polarized Jordan identity; explanatory proof and source attribution are separate author obligations.','script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'basis_dimension':27,'jordan_scaling':'J(A,B)=AB+BA=2(A circle B)','ordered_polarization_terms_per_case':6,'basis_cases':sum(counts.values()),'cases_by_multiplicity':dict(counts),'nonzero_residuals':0,'octonion_associator_e1_e2_e4':assoc,'multiplication_table':OT,'seconds':time.time()-start,'passed':True}
(B/'research/root-albert-exact.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print(json.dumps({k:v for k,v in out.items() if k!='multiplication_table'}))
