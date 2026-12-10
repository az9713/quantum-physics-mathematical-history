import csv,math,hashlib
from pathlib import Path
p=Path('book/figures/b02-counting.csv'); rows=list(csv.DictReader(p.open(encoding='utf8')))
for N in (10,50,200):
 r=[x for x in rows if int(x['N'])==N];assert len(r)==N+1
 err=[]
 for row in r:
  n=int(row['n']);assert int(row['multiplicity'])==math.comb(N,n)
  z=n/N; h=-sum(x*math.log(x) for x in (z,1-z) if x)
  gap=h-math.log(math.comb(N,n))/N
  assert abs(float(row['absolute_gap'])-abs(gap))<1e-13 and abs(gap)<=3*(1+math.log(N+1))/N
  err.append(gap)
 print('N',N,'max gap index',max(range(len(err)),key=err.__getitem__),'gap',max(err))
print('SVG',hashlib.sha256(Path('book/figures/b02-counting.svg').read_bytes()).hexdigest())
