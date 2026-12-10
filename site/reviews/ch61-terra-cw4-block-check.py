from itertools import combinations,permutations,product
from collections import defaultdict
from math import comb
import json,hashlib
from pathlib import Path

def sign(p):return (-1)**sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))
lorentz_pairings=[((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2))]
def color_assignments(triple):
 remain=[i for i in range(5) if i not in triple]
 for perm in permutations(range(3)):
  for d in range(3):
   a=[None]*5
   for i,v in zip(triple,perm):a[i]=v
   for i in remain:a[i]=d
   yield a,sign(perm)
def lorentz_assignments(kind):
 if kind<3:
  (a,b),(c,d)=lorentz_pairings[kind]
  for i,j in product(range(4),repeat=2):
   mu=[None]*4;mu[a]=mu[b]=i;mu[c]=mu[d]=j;yield mu,1
 else:
  for p in permutations(range(4)):yield p,sign(p)
nonzero=[];checks=[]
for triple in combinations(range(5),3):
 for kind in range(4):
  polynomial=defaultdict(int)
  for a,sc in color_assignments(triple):
   for mu,sl in lorentz_assignments(kind):
    key=(a[0],tuple(sorted((a[k+1],mu[k]) for k in range(4))))
    polynomial[key]+=sc*sl
  terms={str(k):v for k,v in polynomial.items() if v}
  checks.append({'color_epsilon_slots':triple,'lorentz_kind':kind,'nonzero_terms':len(terms)})
  if terms:nonzero.append(terms)
assert len(checks)==40 and not nonzero
out={'scope':'one undifferentiated adjoint ghost and four identical undifferentiated gauge fields, no antifields or parameters; dim 4 gh 1','raw_dimension':3*comb(15,4),'color_generators':'10 epsilon-delta choices','lorentz_generators':'3 metric pairings plus one epsilon','tested_contractions':checks,'all_zero':True,'cohomology_claim':False,'invariant_generation_input':'first fundamental theorem for SO(3) and SO(4), with tensor symmetrization'}
p=Path('book/reviews/ch61-terra-cw4-block-certificate.json');p.write_text(json.dumps(out,indent=2)+'\n',encoding='utf8');print('PASS: all 40 spanning invariant contractions vanish; raw basis',out['raw_dimension'])
