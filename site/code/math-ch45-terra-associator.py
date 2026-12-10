from itertools import permutations
from fractions import Fraction
import json, platform
# The chapter's oriented octonion table.
triples=[(1,2,3),(1,4,5),(1,7,6),(2,4,6),(2,5,7),(3,4,7),(3,6,5)]
def prod(i,j):
 if i==0:return (1,j)
 if j==0:return (1,i)
 if i==j:return (-1,0)
 for a,b,c in triples:
  if (i,j) in ((a,b),(b,c),(c,a)):return (1,{(a,b):c,(b,c):a,(c,a):b}[(i,j)])
  if (j,i) in ((a,b),(b,c),(c,a)):return (-1,{(a,b):c,(b,c):a,(c,a):b}[(j,i)])
 raise ValueError((i,j))
def assoc(a,b,c):
 s,t=prod(a,b); u,v=prod(t,c); w,x=prod(b,c); y,z=prod(a,x)
 out=[0]*8;out[v]+=s*u;out[z]-=w*y;return out
vals=(1,2,4);total=[0]*8
for p in permutations(range(3)):
 sign=(-1)**sum(p[i]>p[j] for i in range(3) for j in range(i+1,3))
 a=assoc(*(vals[i] for i in p))
 total=[x+sign*y for x,y in zip(total,a)]
res={'python':platform.python_version(),'triples':triples,'associator_e1_e2_e4':assoc(1,2,4),'alternating_sum':total}
assert res['associator_e1_e2_e4']==[0,0,0,0,0,0,0,2]
assert total==[0,0,0,0,0,0,0,12]
print(json.dumps(res,indent=2))
