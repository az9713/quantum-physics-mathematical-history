from itertools import permutations,product
from collections import defaultdict
import sympy as S,json
from pathlib import Path

def sign(p):return (-1)**sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))
pairings=[((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2))]
def delta_assign(n,pairs):
 for a,b in product(range(n),repeat=2):
  v=[None]*4
  for ix in pairs[0]:v[ix]=a
  for ix in pairs[1]:v[ix]=b
  yield v,1
def lorentz(k):
 if k<3:yield from delta_assign(4,pairings[k])
 else:
  for p in permutations(range(4)):yield p,sign(p)
columns=[];keys=set()
for cp in pairings:
 for k in range(4):
  poly=defaultdict(int)
  for a,sc in delta_assign(3,cp):
   for mu,sl in lorentz(k):
    w=tuple(sorted(((a[1],mu[0]),(a[2],mu[1]))));derivative=(a[3],mu[2],mu[3]);poly[(a[0],w,derivative)]+=sc*sl
  poly={key:v for key,v in poly.items() if v};columns.append(poly);keys.update(poly)
keys=sorted(keys);M=S.Matrix([[col.get(k,0) for col in columns] for k in keys]);G=M.T*M;R,piv=G.rref();rank=len(piv); null=[list(v) for v in G.nullspace()]
assert rank==M.rank()
out={'scope':'one undifferentiated adjoint ghost, two identical undifferentiated gauge fields, one first gauge-field derivative; dimension 4, ghost 1; no antifields or parameters','raw_component_dimension':3*78*48,'spanning_contractions':12,'color_invariants':'three delta pairings','lorentz_invariants':'three metric pairings and one epsilon','nonzero_monomials_in_spanning_columns':len(keys),'invariant_rank':rank,'pivot_columns':list(piv),'gram':G.tolist(),'rref':R.tolist(),'nullspace':null,'cohomology_claim':False,'method':'exact integer contraction matrix; rational Gram row reduction, with compact Euclidean real form used only for invariant multiplicity'}
Path('book/reviews/ch61-terra-cw2dw-block-certificate.json').write_text(json.dumps(out,indent=2,default=str)+'\n',encoding='utf8')
print('PASS raw',out['raw_component_dimension'],'spanning',len(columns),'invariant rank',rank,'pivots',piv,'nullity',len(null))
