from itertools import permutations,product
from collections import defaultdict
import sympy as S,json
from pathlib import Path

def sign(p):return (-1)**sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))
pairings=[((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2))]
def lorentz(k):
 if k<3:
  for i,j in product(range(4),repeat=2):
   mu=[None]*4
   for ix in pairings[k][0]:mu[ix]=i
   for ix in pairings[k][1]:mu[ix]=j
   yield mu,1
 else:
  for p in permutations(range(4)):yield p,sign(p)
columns=[];keys=set()
for k in range(4):
 poly=defaultdict(int)
 for a in permutations(range(3)):
  for mu,sg in lorentz(k):
   key=(a[0],(a[1],mu[0]),(a[2],tuple(sorted((mu[1],mu[2]))),mu[3]));poly[key]+=sign(a)*sg
 poly={key:v for key,v in poly.items() if v};columns.append(poly);keys.update(poly)
keys=sorted(keys);M=S.Matrix([[col.get(k,0) for col in columns] for k in keys]);G=M.T*M;R,piv=G.rref();null=G.nullspace()
out={'scope':'one adjoint ghost, one gauge field, one second derivative of gauge field; dimension 4 ghost 1','raw_component_dimension':3*12*120,'spanning_contractions':4,'invariant_rank':len(piv),'pivot_columns':list(piv),'gram':G.tolist(),'rref':R.tolist(),'nullspace':[list(v) for v in null],'cohomology_claim':False}
assert M.rank()==len(piv)==2
Path('book/reviews/ch61-terra-cwd2w-block-certificate.json').write_text(json.dumps(out,indent=2,default=str)+'\n',encoding='utf8')
print('PASS raw',out['raw_component_dimension'],'invariant rank',len(piv),'pivots',piv)
