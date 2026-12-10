import csv
from fractions import Fraction as F
from pathlib import Path
p=Path('book/research/ch71-fermion-charges.csv')
r=list(csv.DictReader(p.open(encoding='utf8')))
assert len(r)==16 and len({(v['chirality'],v['component'],v['SU4_index']) for v in r})==16
for v in r:
 assert F(v['Q'])==F(v['T3L'])+F(v['T3R'])+F(v['B_minus_L'])/2, v
print('16 unique components; all exact charge equations verified')
