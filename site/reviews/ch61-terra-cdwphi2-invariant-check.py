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

# Lorentz trace c and one W color with a scalar pair; one contracted derivative index.
E2=list(exponents(2)); W2=list(exponents(1,3)); basis=[(e,w,a) for e in E2 for w in W2 for a in range(3)]; ix={v:i for i,v in enumerate(basis)}
M=[]
for k in range(3):
 mat=S.zeros(len(basis),len(basis))
 for col,(e,w,a) in enumerate(basis):
  for i in range(4):
   if e[i]:
    for j in range(4):
     if J[k][i,j]:
      ee=list(e);ee[i]-=1;ee[j]+=1;mat[ix[(tuple(ee),w,a)],col]+=e[i]*J[k][i,j]
  for i in range(3):
   if w[i]:
    for j in range(3):
     if A[k][i,j]:
      ww=list(w);ww[i]-=1;ww[j]+=1;mat[ix[(e,tuple(ww),a)],col]+=w[i]*A[k][i,j]
  for j in range(3):
   if A[k][a,j]:mat[ix[(e,w,j)],col]+=A[k][a,j]
 M.append(mat)
stack=S.Matrix.vstack(*M); basis_inv=stack.nullspace();N=S.Matrix.hstack(*basis_inv) if basis_inv else S.zeros(len(basis),0)
assert stack*N==S.zeros(stack.rows,N.cols)
out={'scope':'c partial W phi squared or partial c W phi squared: one Lorentz contracted derivative and vector, two unshifted real-doublet scalars; no antifields or parameters; invariant polynomial space only','raw_dimension':len(basis),'matrix_dimensions':list(stack.shape),'rank':stack.rank(),'invariant_dimension':N.cols,'basis_labels':basis,'invariant_basis':N.tolist(),'note':'no BRST or total divergence quotient claimed'}
Path('book/reviews/ch61-terra-cdwphi2-invariant-certificate.json').write_text(json.dumps(out,indent=2,default=str)+'\n',encoding='utf8')
print('raw',len(basis),'rank',out['rank'],'invariants',N.cols,flush=True)
