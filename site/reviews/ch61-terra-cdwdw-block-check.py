from itertools import permutations,product
from collections import defaultdict
from math import comb
import json
from pathlib import Path

def sign(p):return (-1)**sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))
pairings=[((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2))]
def lorentz(k):
 if k<3:
  for i,j in product(range(4),repeat=2):
   v=[None]*4
   for idx in pairings[k][0]:v[idx]=i
   for idx in pairings[k][1]:v[idx]=j
   yield v,1
 else:
  for p in permutations(range(4)):yield p,sign(p)
checks=[]
for k in range(4):
 poly=defaultdict(int)
 for a in permutations(range(3)):
  for v,sgn in lorentz(k):
   p=tuple(sorted(((a[1],v[0],v[1]),(a[2],v[2],v[3]))));poly[(a[0],p)]+=sign(a)*sgn
 remaining={key:x for key,x in poly.items() if x};checks.append({'lorentz_kind':k,'nonzero_terms':len(remaining)});assert not remaining
out={'scope':'one adjoint ghost and two identical first derivatives of gauge field; dimension 4 ghost 1','raw_component_dimension':3*comb(49,2),'color_invariant':'rank-three epsilon','lorentz_invariants':'three metric pairings plus epsilon','checks':checks,'cohomology_claim':False}
Path('book/reviews/ch61-terra-cdwdw-block-certificate.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf8')
print('PASS all four singlet contractions vanish; raw dimension',out['raw_component_dimension'])
