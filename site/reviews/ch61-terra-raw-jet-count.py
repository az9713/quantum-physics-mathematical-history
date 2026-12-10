from math import comb
from collections import defaultdict
# Minimal complex; component jet counts, no coupling or v insertions. Conservative raw monomial count.
# Fields W (12 real) and scalar (4 real), odd ghost c (3), odd field antifields (16), even ghost antifields (3).
groups=[]
for base,n,gh,odd in [(1,16,0,False),(0,3,1,True),(3,16,-1,True),(4,3,-2,False)]:
 for k in range(5-base):groups.append((base+k,n*comb(k+3,3),gh,odd))
a={(0,0):1}
for d,n,g,odd in groups:
 b=defaultdict(int)
 for (deg,ghost),val in a.items():
  maxk=n if d==0 else min(n if odd else 4//d, (4-deg)//d)
  for k in range(maxk+1):
   ng=ghost+g*k
   if -2<=ng<=5:b[(deg+d*k,ng)]+=val*(comb(n,k) if odd else comb(n+k-1,k))
 a=b
for gh in (-1,0,1,2):print('dim<=4 gh',gh,'raw component monomials',sum(v for (d,g),v in a.items() if d<=4 and g==gh))
