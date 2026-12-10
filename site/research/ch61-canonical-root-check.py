"""Exact finite superalgebra checks of both even and odd canonical pairs."""
from pathlib import Path
import json
import sympy as S
x,pc,pu,b,alpha,xi=S.symbols('x pc pu b alpha xi')
ev=[x,pc,pu,b]
# Odd basis order: K,c,u,pb. Coordinate labels used below are even 0..3, odd 4..7.
def clean(p): return {m:S.expand(a) for m,a in p.items() if S.expand(a)!=0}
def plus(*ps):
    out={}
    for p in ps:
        for m,a in p.items(): out[m]=out.get(m,0)+a
    return clean(out)
def times(p,q):
    out={}
    for m,a in p.items():
        for n,z in q.items():
            if m&n:continue
            inversions=sum((n&((1<<i)-1)).bit_count() for i in range(4) if m&(1<<i))
            out[m|n]=out.get(m|n,0)+(-1)**inversions*a*z
    return clean(out)
def neg(p):return {m:-a for m,a in p.items()}
def dl(p,k):
    if k<4:return clean({m:S.diff(a,ev[k]) for m,a in p.items()})
    j=k-4;out={}
    for m,a in p.items():
        if m&(1<<j):out[m^(1<<j)]=(-1)**((m&((1<<j)-1)).bit_count())*a
    return clean(out)
def dr(p,k):
    out={}
    for m,a in p.items():
        sign=(-1)**((m.bit_count()+1)%2) if k>=4 else 1
        out=plus(out,{n:sign*z for n,z in dl({m:a},k).items()})
    return out
pairs=[(0,4),(5,1),(6,2),(3,7)] # (q,p) for x,c,u,b
def bracket(p,q):
    return plus(*(plus(times(dr(p,a),dl(q,z)),neg(times(dr(p,z),dl(q,a)))) for a,z in pairs))
coords=[{0:z} for z in ev]+[{1<<i:S.Integer(1)} for i in range(4)]
X,PC,PU,B,K,C,U,PB=coords
one={0:S.Integer(1)}
psi=times(U,plus({0:alpha*x},{0:xi*b/2}))
shift=list(coords)
for q,p in pairs:shift[p]=plus(coords[p],neg(dl(psi,q)))
def substitute(p):
    out={}
    # Only even pc,pu shift; shifts here have even coefficients with no odd terms.
    replacement={ev[k]:shift[k].get(0,0) for k in range(4)}
    for mask,a in p.items():
        term={0:a.subs(replacement,simultaneous=True)}
        for j in range(4):
            if mask&(1<<j):term=times(term,shift[4+j])
        out=plus(out,term)
    return out
checks=0
for i in range(8):
    for j in range(8):
        assert bracket(shift[i],shift[j])==substitute(bracket(coords[i],coords[j]))
        checks+=1
action=plus(times(K,C),neg(times(PU,B)))
new=substitute(action)
assert not bracket(action,action) and not bracket(new,new)
assert new==plus(action,bracket(action,psi))
for z in coords:
    assert bracket(new,substitute(z))==substitute(bracket(action,z))
out={'elementary_bracket_checks':checks,'master_equations':'PASS',
     'source_action_plus_sPsi':'PASS','generator_intertwining_checks':8,
     'scope':'finite toy model with even and odd fields; derivative-dependent full proof is in companion note',
     'no_independent_model_review_claimed':True}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print(json.dumps(out))
