# Exact scalar-only SU2 CE complex at scalar degree four, no derivatives/sources.
import sympy as S
from itertools import combinations,product
from pathlib import Path
from collections import defaultdict
import json
import sys
degree=int(sys.argv[1])
assert 0 <= degree <= 3
I=S.I
pauli=[S.Matrix([[0,1],[1,0]]),S.Matrix([[0,-I],[I,0]]),S.Matrix([[1,0],[0,-1]])]
def realify(M):
 # coordinates (Re z1, Im z1, Re z2, Im z2)
 R=S.zeros(4)
 for i,j in product(range(2),repeat=2):
  z=M[i,j];R[2*i,2*j]=S.re(z);R[2*i,2*j+1]=-S.im(z);R[2*i+1,2*j]=S.im(z);R[2*i+1,2*j+1]=S.re(z)
 return R
J=[realify(-I*p/2) for p in pauli];eps=lambda a,b,c:int(S.LeviCivita(a,b,c))
assert all(J[a]*J[b]-J[b]*J[a]==sum((eps(a,b,c)*J[c] for c in range(3)),S.zeros(4)) for a,b in product(range(3),repeat=2))
A=[S.Matrix(3,3,lambda b,c:-eps(a,b,c)) for a in range(3)]
def exponents(n,k=4):
 if k==1:yield (n,);return
 for i in range(n+1):
  for r in exponents(n-i,k-1):yield (i,)+r
def wedge(seq):
 if len(set(seq))<len(seq):return None,0
 inv=sum(seq[i]>seq[j] for i in range(len(seq)) for j in range(i+1,len(seq)))
 return tuple(sorted(seq)),(-1)**inv
basis={k:[(e,g) for e in exponents(degree) for g in combinations(range(3),k)] for k in range(4)}
index={k:{x:i for i,x in enumerate(v)} for k,v in basis.items()}
def scalar_action(e,g,gen):
 out=defaultdict(lambda:S.S.Zero)
 for i in range(4):
  if e[i]:
   for j in range(4):
    if gen[i,j]:
     ee=list(e);ee[i]-=1;ee[j]+=1;out[(tuple(ee),g)]+=e[i]*gen[i,j]
 return out
def global_action(e,ghost,a):
 out=scalar_action(e,ghost,J[a])
 for pos,old in enumerate(ghost):
  for new in range(3):
   if A[a][old,new]:
    seq=list(ghost);seq[pos]=new;w,sg=wedge(seq)
    if sg:out[(e,w)]+=A[a][old,new]*sg
 return out
def gamma_action(e,ghost):
 out=defaultdict(lambda:S.S.Zero)
 for a in range(3):
  w,sg=wedge((a,)+ghost)
  if sg:
   for (ee,_),v in scalar_action(e,(),J[a]).items():out[(ee,w)]-=sg*v
 for pos,a in enumerate(ghost):
  rest=ghost[:pos]+ghost[pos+1:]
  for b,c in combinations(range(3),2):
   coef=-eps(a,b,c)*((-1)**pos)
   if coef:
    w,sg=wedge((b,c)+rest)
    if sg:out[(e,w)]+=coef*sg
 return out
inv={};global_matrices={}
for k in range(4):
 B=basis[k];mats=[]
 for a in range(3):
  M=S.zeros(len(B),len(B))
  for col,(e,g) in enumerate(B):
   for key,v in global_action(e,g,a).items():M[index[k][key],col]+=v
  mats.append(M)
 stack=S.Matrix.vstack(*mats);ns=stack.nullspace();inv[k]=S.Matrix.hstack(*ns) if ns else S.zeros(len(B),0);global_matrices[k]=stack
 assert stack*inv[k]==S.zeros(stack.rows,inv[k].cols)

print('degree', degree, 'invariant dimensions', [inv[k].cols for k in range(4)], flush=True)
D=[]; raw_differentials=[]
for k in range(3):
 M=S.zeros(len(basis[k+1]),len(basis[k]))
 for col,(e,g) in enumerate(basis[k]):
  for key,v in gamma_action(e,g).items(): M[index[k+1][key],col]+=v
 raw_differentials.append(M)
 image=M*inv[k];T=inv[k+1];coords=(T.T*T).inv()*T.T*image if T.cols else S.zeros(0,image.cols)
 assert T*coords==image
 D.append(coords)
assert all(raw_differentials[k+1]*raw_differentials[k]==S.zeros(raw_differentials[k+1].rows,raw_differentials[k].cols) for k in range(2))
assert all(D[k+1]*D[k]==S.zeros(D[k+1].rows,D[k].cols) for k in range(2))
ranks=[x.rank() for x in D];dims=[inv[k].cols for k in range(4)]
h=[dims[k]-(ranks[k-1] if k else 0)-(ranks[k] if k<3 else 0) for k in range(4)]
print('ranks',ranks,'H',h,flush=True)
out={'scope':'scalar homogeneous degree '+str(degree)+', no derivatives/gauge fields/antifields/nonminimal variables, invariant component CE complex','raw_dimensions':[len(basis[k]) for k in range(4)],'invariant_dimensions':dims,'invariant_bases':[inv[k].tolist() for k in range(4)],'differential_matrices':[x.tolist() for x in D],'differential_ranks':ranks,'cohomology_dimensions':h,'gamma_squared_zero':True,'full_source_extended_claim':False}
Path('book/reviews/ch61-terra-scalar-degree'+str(degree)+'-ce-certificate.json').write_text(json.dumps(out,indent=2,default=str)+'\n',encoding='utf8')
