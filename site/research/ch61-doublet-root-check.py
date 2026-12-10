"""Finite exterior-polynomial regression check; the all-jet proof is separate."""
from itertools import product
from fractions import Fraction
from pathlib import Path
import json

# Monomial (odd mask, power of v0, power of v1).
# Odd order is (u0,u1,c); c is a minimal spectator.
def add(*ps):
    out={}
    for p in ps:
        for m,a in p.items():
            out[m]=out.get(m,Fraction(0))+a
    return {m:a for m,a in out.items() if a}
def scale(p,a): return {m:a*b for m,b in p.items() if a*b}
def odd_derivative(p,k):
    out={}
    for (mask,a,b),v in p.items():
        if mask&(1<<k):
            sign=(-1)**((mask&((1<<k)-1)).bit_count())
            out[(mask^(1<<k),a,b)]=v*sign
    return out
def odd_left(p,k):
    out={}
    for (mask,a,b),v in p.items():
        if not mask&(1<<k):
            sign=(-1)**((mask&((1<<k)-1)).bit_count())
            out[(mask|(1<<k),a,b)]=v*sign
    return out
def even_derivative(p,k):
    out={}
    for (mask,a,b),v in p.items():
        ex=[a,b]
        if ex[k]:
            coeff=ex[k];ex[k]-=1
            out[(mask,*ex)]=v*coeff
    return out
def even_multiply(p,k):
    out={}
    for (mask,a,b),v in p.items():
        ex=[a,b];ex[k]+=1;out[(mask,*ex)]=v
    return out
def s(p):return add(*(even_multiply(odd_derivative(p,k),k) for k in range(2)))
def h(p):return add(*(odd_left(even_derivative(p,k),k) for k in range(2)))
def number(m):return (m[0]&3).bit_count()+m[1]+m[2]
def degree(m):return 2*number(m)
def ghost(m):return -((m[0]&3).bit_count())+int(bool(m[0]&4))
count=0
for mask,a,b in product(range(8),range(5),range(5)):
    m=(mask,a,b);p={m:Fraction(1)};n=number(m)
    assert not s(s(p)) and not h(h(p))
    assert add(s(h(p)),h(s(p)))==scale(p,n)
    if n:
        assert add(s(scale(h(p),Fraction(1,n))),
                   scale(h(s(p)),Fraction(1,n)))==p
    for mm in h(p):
        assert degree(mm)==degree(m) and ghost(mm)==ghost(m)-1
    count+=1
result={'basis_monomials':count,'exact_rational_checks':'PASS',
        'identities':['s^2=0','h^2=0','sh+hs=N','contraction for N>0',
                      'h preserves engineering dimension and lowers ghost number'],
        'scope':'two doublets, one inert odd spectator; arbitrary jets proved in companion note'}
Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps(result))
