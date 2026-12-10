"""Finite exact-arithmetic checks of the reverse greedy prefix-rank identity."""
from itertools import permutations, product
from sympy import Matrix
count=0
for entries in product((-1,0,1),repeat=6):
    B=Matrix(3,2,entries)
    if B.rank()!=2: continue
    for order in permutations(range(3)):
        selected=[]; rank=0
        for index in reversed(order):
            newrank=B[selected+[index],:].rank()
            if newrank>rank: selected.append(index);rank=newrank
        assert len(selected)==2
        for i in range(1,4):
            prefix=set(order[:i]); suffix=list(order[i:])
            suffix_rank=B[suffix,:].rank() if suffix else 0
            assert len(prefix.intersection(selected))==2-suffix_rank
        count+=1
print('full-rank matrices and permutations checked:',count)
