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

# Raw scalar/gauge coefficient representations of ghost-zero mixed operators.
configs={'WW_phi2':[(e,w) for e in exponents(2) for w in exponents(2,3)],'divW_phi2':[(e,w) for e in exponents(2) for w in exponents(1,3)],'W_phi_dphi':[(i,j,b) for i in range(4) for j in range(4) for b in range(3)]}
for name,basis in configs.items():
 ix={x:i for i,x in enumerate(basis)}; mats=[]
 for a in range(3):
  M=S.zeros(len(basis),len(basis))
  for col,key in enumerate(basis):
   if name!='W_phi_dphi':
    e,w=key
    for i in range(4):
     if e[i]:
      for j in range(4):
       if J[a][i,j]:
        ee=list(e);ee[i]-=1;ee[j]+=1;M[ix[(tuple(ee),w)],col]+=e[i]*J[a][i,j]
    for i in range(3):
     if w[i]:
      for j in range(3):
       if A[a][i,j]:
        ww=list(w);ww[i]-=1;ww[j]+=1;M[ix[(e,tuple(ww))],col]+=w[i]*A[a][i,j]
   else:
    i,j,b=key
    for t in range(4):
     if J[a][i,t]:M[ix[(t,j,b)],col]+=J[a][i,t]
     if J[a][j,t]:M[ix[(i,t,b)],col]+=J[a][j,t]
    for t in range(3):
     if A[a][b,t]:M[ix[(i,j,t)],col]+=A[a][b,t]
  mats.append(M)
 stack=S.Matrix.vstack(*mats);ns=stack.nullspace();N=S.Matrix.hstack(*ns) if ns else S.zeros(len(basis),0);assert stack*N==S.zeros(stack.rows,N.cols)
 out={'scope':'ghost zero, unshifted scalar/gauge coefficient invariants, no parameters or antifields, pre-quotient','block':name,'raw_dimension':len(basis),'rank':stack.rank(),'invariant_dimension':N.cols,'basis_labels':basis,'invariant_basis':N.tolist(),'cohomology_claim':False}
 Path('book/reviews/ch61-terra-'+name+'-ghost0-invariant-certificate.json').write_text(json.dumps(out,indent=2,default=str)+'\n',encoding='utf8')
 print('PASS',name,'raw',len(basis),'rank',out['rank'],'invariants',N.cols,flush=True)
