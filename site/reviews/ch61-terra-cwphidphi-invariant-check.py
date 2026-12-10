# Exact scalar-only SU2 CE complex at scalar degree four, no derivatives/sources.
import sympy as S
from itertools import combinations,product
from pathlib import Path
from collections import defaultdict
import json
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

# c W_mu phi^i (partial^mu phi^j): no exchange symmetry between scalar jets.
basis=list(product(range(3),range(3),range(4),range(4)));ix={v:i for i,v in enumerate(basis)}; mats=[]
for k in range(3):
 M=S.zeros(len(basis),len(basis))
 for col,(a,b,i,j) in enumerate(basis):
  for x in range(3):
   if A[k][a,x]: M[ix[(x,b,i,j)],col]+=A[k][a,x]
   if A[k][b,x]: M[ix[(a,x,i,j)],col]+=A[k][b,x]
  for x in range(4):
   if J[k][i,x]: M[ix[(a,b,x,j)],col]+=J[k][i,x]
   if J[k][j,x]: M[ix[(a,b,i,x)],col]+=J[k][j,x]
 mats.append(M)
stack=S.Matrix.vstack(*mats);ns=stack.nullspace();N=S.Matrix.hstack(*ns) if ns else S.zeros(len(basis),0);assert stack*N==S.zeros(stack.rows,N.cols)
out={'scope':'c W_mu phi partial_mu phi, unshifted real doublet, no antifields or parameters, pre-quotient invariants','raw_dimension':len(basis),'matrix_dimensions':list(stack.shape),'rank':stack.rank(),'invariant_dimension':N.cols,'basis_labels':basis,'invariant_basis':N.tolist(),'no_cohomology_claim':True}
Path('book/reviews/ch61-terra-cwphidphi-invariant-certificate.json').write_text(json.dumps(out,indent=2,default=str)+'\n',encoding='utf8')
print('raw',len(basis),'rank',out['rank'],'invariants',N.cols,flush=True)
