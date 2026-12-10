from collections import Counter
from itertools import product

def char(p,q):
 shape=(p+q,q,0); cells=[(i,j) for i,n in enumerate(shape) for j in range(n)]; out=Counter()
 for values in product(range(1,4),repeat=len(cells)):
  a=dict(zip(cells,values))
  if any(a[i,j]>a[i,j+1] for i,j in cells if (i,j+1) in a):continue
  if any(a[i,j]>=a[i+1,j] for i,j in cells if (i+1,j) in a):continue
  c=Counter(values);out[(c[1]-c[3],c[2]-c[3])]+=1
 return out

def mul(a,b):
 o=Counter()
 for (x,y),m in a.items():
  for (u,v),n in b.items():o[x+u,y+v]+=m*n
 return o

def add(*args):
 o=Counter()
 for coeff,c in args:
  for w,v in c.items():o[w]+=coeff*v
 return +o
r8=char(1,1);r10=char(3,0);r10bar=char(0,3)
assert mul(r8,r8)==add((1,char(0,0)),(2,r8),(1,r10),(1,r10bar),(1,char(2,2)))
assert mul(r10,r10bar)==add(*[(1,char(p,p)) for p in range(4)])
print('PASS SU3 characters: 8x8=1+8+8+10+10bar+27; 10x10bar=1+8+27+64')
print('dimensions',[(p,q,sum(char(p,q).values())) for p,q in [(0,0),(1,1),(3,0),(0,3),(2,2),(3,3)]])
