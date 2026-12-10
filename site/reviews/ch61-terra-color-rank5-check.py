import sympy as S
from itertools import product,combinations,permutations
from pathlib import Path
import json
N=5;inds=list(product(range(3),repeat=N));at={x:i for i,x in enumerate(inds)}
def eps(a,b,c):return int(S.LeviCivita(a,b,c))
T=[]
for a in range(3):
 M=S.MutableSparseMatrix(3**N,3**N,{})
 for col,v in enumerate(inds):
  for slot in range(N):
   for b in range(3):
    val=-eps(a,b,v[slot])
    if val:
     u=list(v);u[slot]=b;M[at[tuple(u)],col]+=val
 T.append(M)
G=sum((x.T*x for x in T),S.zeros(3**N));G=S.SparseMatrix(G)
# Integer Gram rank over rationals; preserve RREF pivot certificate.
R,piv=G.rref();print('gram rank',len(piv),'nullity',3**N-len(piv),flush=True)
cols=[]
for tri in combinations(range(N),3):
 other=[i for i in range(N) if i not in tri]
 cols.append(S.Matrix([eps(v[tri[0]],v[tri[1]],v[tri[2]])*int(v[other[0]]==v[other[1]]) for v in inds]))
C=S.Matrix.hstack(*cols);assert all(x*C==S.zeros(3**N,10) for x in T);assert C.rank()==3**N-len(piv)==6
out={'scope':'SO3 invariant rank-five adjoint tensors','tensor_dimension':3**N,'lie_generator_gram_rank':len(piv),'nullity':3**N-len(piv),'gram_rref_pivots':list(piv),'epsilon_delta_column_rank':C.rank(),'generator_annihilation_exact':True,'completeness':'six independent epsilon-delta tensors span the six-dimensional exact invariant kernel'}
Path('book/reviews/ch61-terra-color-rank5-certificate.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf8')
print('PASS rank-five SO3 invariant kernel is spanned by epsilon-delta tensors')
