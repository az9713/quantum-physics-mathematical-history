from itertools import combinations
from collections import Counter
from random import Random
rng=Random(20261209)
E=[(0,1),(1,2),(2,0),(2,3),(3,4),(4,2),(1,4)]
def verts(s):return {v for i in s for v in E[i]}
def comp(a,b):return a<b or b<a or verts(a).isdisjoint(verts(b))
def forests(xs):
 return [frozenset(c) for k in range(len(xs)+1) for c in combinations(xs,k) if all(comp(a,b) for a,b in combinations(c,2))]
trials=250; total=0
for _ in range(trials):
 candidates=set()
 while len(candidates)<8:
  s=frozenset(i for i in range(len(E)) if rng.random()<.45)
  if s and len(s)<len(E):candidates.add(s)
 A=list(candidates);B=[]
 for a in A:
  if rng.random()<.55 and all(comp(a,b) for b in B):B.append(a)
 N=set(A)-set(B); actual=Counter(forests(A)); proposed=Counter(forests(B))
 for j in range(len(E)):
  for s in N:
   if max(s)!=j:continue
   inn=[a for a in A if a<s and (a in B or (a in N and max(a)<j))]
   out=[a for a in A if (s<a or verts(a).isdisjoint(verts(s))) and (a in B or (a in N and max(a)<=j))]
   for fi in forests(inn):
    for fo in forests(out):proposed[fi|fo|{s}]+=1
 assert actual==proposed
 total+=sum(actual.values())
print(f'{trials} deterministic instances, {total} forests: exact partition and multiplicities agree; no operator/routing proof claimed')
