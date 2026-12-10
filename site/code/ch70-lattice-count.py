from itertools import combinations,product
from fractions import Fraction
from pathlib import Path
import json,math
n8integer=[v for ij in combinations(range(8),2) for sg in product((-1,1),repeat=2) for v in [tuple(sg[0] if k==ij[0] else sg[1] if k==ij[1] else 0 for k in range(8))]]
n8half=[sg for sg in product((-1,1),repeat=8) if sum(x<0 for x in sg)%2==0]
n16integer=[v for ij in combinations(range(16),2) for sg in product((-1,1),repeat=2) for v in [tuple(sg[0] if k==ij[0] else sg[1] if k==ij[1] else 0 for k in range(16))]]
assert len(set(n8integer))==112 and len(n8half)==128 and len(set(n16integer))==480
assert all(sum(x*x for x in v)==2 for v in n8integer+n16integer)
assert all(sum(Fraction(x,2)**2 for x in v)==2 for v in n8half)
out={'D8_integer_roots':len(n8integer),'E8_shifted_roots':len(n8half),'E8_roots':len(n8integer)+len(n8half),'D16_roots':len(n16integer),'rank16_gauge_candidates':16+len(n16integer),'D16_shifted_min_norm_squared':16/4,'scope':'explicit vector count, not a lattice-classification theorem'}
Path('book/research/ch70-lattice-count.json').write_text(json.dumps(out,indent=2),encoding='utf8');print(json.dumps(out,indent=2))
