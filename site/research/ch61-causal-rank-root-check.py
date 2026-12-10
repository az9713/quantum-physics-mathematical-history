"""Exact finite checks of the causal rank bound and the excluded cycle."""
from itertools import combinations
from pathlib import Path
import json

def plus(a,b):return tuple(x+y for x,y in zip(a,b))
def minus(a,b):return tuple(x-y for x,y in zip(a,b))
def norm1(a):return sum(abs(x) for x in a)
edges=list(combinations(range(4),2))
checks=0
for mask in range(1<<len(edges)):
    # Two vertices per block, with independent internal covectors summing to zero.
    internal=[]
    for b in range(4):
        a=(b-2,2*b-1,3-b,1)
        internal.extend([a,tuple(-x for x in a)])
    V=internal.copy();edge_norm=0
    for k,(a,b) in enumerate(edges):
        if not mask&(1<<k):continue
        energy=k+1;cov=(energy,(-1)**k*energy,0,0)
        V[2*a+k%2]=minus(V[2*a+k%2],cov)
        V[2*b+(k+1)%2]=plus(V[2*b+(k+1)%2],cov)
        edge_norm+=norm1(cov)
    output=sum(map(norm1,V));inp=sum(map(norm1,internal))
    # r(C)=C+1, R=4. For these null covectors norm1=2*energy.
    assert inp+edge_norm <= (1+6*4)*output
    weighted=sum((b+1)*sum(V[2*b+j][0] for j in range(2)) for b in range(4))
    assert 2*weighted>=edge_norm
    checks+=1
# Opposed directed edges form a cycle and cancel exactly; it must be excluded.
k=(1,1,0,0)
assert plus(k,tuple(-x for x in k))==(0,0,0,0)
out={'four_block_DAG_subsets':checks,'exact_rank_bounds':'PASS',
     'cyclic_cancellation_counterexample':'CONFIRMED',
     'scope':'finite regression; general rank proof is analytic'}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out))
