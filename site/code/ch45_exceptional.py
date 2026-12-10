"""Exact basis check for the 3x3 Hermitian-octonion Jordan identity.

Uses Fraction coefficients and the Fano orientation printed in ch45.html.
The check is supplementary to the trilinear case reduction in the chapter.
"""
from fractions import Fraction as Q
from itertools import product

Z = (Q(0),) * 8
ONE = (Q(1),) + (Q(0),) * 7

# Oriented triples: cyclic products are positive.
LINES = ((1, 2, 3), (1, 4, 5), (1, 7, 6), (2, 4, 6),
         (2, 5, 7), (3, 4, 7), (3, 6, 5))
TABLE = {}
for a in range(1, 8):
    TABLE[a, a] = (0, -1)
for i, j, k in LINES:
    TABLE[i, j] = (k, 1); TABLE[j, k] = (i, 1); TABLE[k, i] = (j, 1)
    TABLE[j, i] = (k, -1); TABLE[k, j] = (i, -1); TABLE[i, k] = (j, -1)

def om(a, b):
    out = [Q(0) for _ in range(8)]
    for i, x in enumerate(a):
        if not x: continue
        for j, y in enumerate(b):
            if not y: continue
            if i == 0: k, s = j, 1
            elif j == 0: k, s = i, 1
            else: k, s = TABLE[i, j]
            out[k] += s*x*y
    return tuple(out)

def oc(a):
    return (a[0],) + tuple(-x for x in a[1:])

# A Hermitian matrix is stored as three real diagonal entries and the
# (12),(13),(23) octonion entries. Coordinates are exact rationals.
def zero(): return ((Q(0),Q(0),Q(0)), (Z,Z,Z))
def add(x, y):
    return (tuple(a+b for a,b in zip(x[0],y[0])),
            tuple(tuple(a+b for a,b in zip(u,v)) for u,v in zip(x[1],y[1])))
def scale(s, x):
    return (tuple(s*a for a in x[0]), tuple(tuple(s*a for a in u) for u in x[1]))

def entry(x, i, j):
    if i == j:
        return (x[0][i],) + (Q(0),)*7
    if i < j:
        return x[1][((0,1),(0,2),(1,2)).index((i,j))]
    return oc(entry(x,j,i))

def from_entries(d, u): return (tuple(d), tuple(tuple(v) for v in u))

def matmul(x, y):
    d, u = [], []
    for i in range(3):
        q = Z
        for k in range(3): q = tuple(a+b for a,b in zip(q,om(entry(x,i,k),entry(y,k,i))))
        d.append(q[0])
    for i,j in ((0,1),(0,2),(1,2)):
        q = Z
        for k in range(3): q = tuple(a+b for a,b in zip(q,om(entry(x,i,k),entry(y,k,j))))
        u.append(q)
    return from_entries(d,u)

def jp(x,y): return scale(Q(1,2), add(matmul(x,y),matmul(y,x)))

def basis():
    out=[]
    for i in range(3):
        d=[Q(0)]*3; d[i]=Q(1); out.append(from_entries(d,(Z,Z,Z)))
    for edge in range(3):
        for a in range(8):
            u=[Z,Z,Z]; v=[Q(0)]*8; v[a]=Q(1); u[edge]=tuple(v)
            out.append(from_entries((Q(0),)*3,u))
    return out

def commutator_sum(a,b,c,d):
    return add(
        add(add(jp(jp(a,b),jp(c,d)), scale(Q(-1),jp(c,jp(jp(a,b),d)))),
            add(jp(jp(b,c),jp(a,d)), scale(Q(-1),jp(a,jp(jp(b,c),d))))),
        add(jp(jp(c,a),jp(b,d)), scale(Q(-1),jp(b,jp(jp(c,a),d)))))

B = basis()
assert len(B) == 27
# Convert the bilinear product table once, so the 27^4 polarization audit
# uses sparse exact arithmetic rather than repeating 3x3 matrix products.
P = [[None for _ in B] for _ in B]
for i,x in enumerate(B):
    for j,y in enumerate(B):
        z=jp(x,y)
        P[i][j]={k:v for k,v in enumerate(z[0]+tuple(q for octonion in z[1] for q in octonion)) if v}

def smul(x,y):
    out={}
    for i,a in x.items():
        for j,b in y.items():
            for k,c in P[i][j].items(): out[k]=out.get(k,Q(0))+a*b*c
    return {k:v for k,v in out.items() if v}

def ssub(x,y):
    out=dict(x)
    for k,v in y.items(): out[k]=out.get(k,Q(0))-v
    return {k:v for k,v in out.items() if v}

nonzero = 0
for a,b,c,d in product(range(27), repeat=4):
    terms=(
        ssub(smul(P[a][b],P[c][d]), smul({c:Q(1)},smul(P[a][b],{d:Q(1)}))),
        ssub(smul(P[b][c],P[a][d]), smul({a:Q(1)},smul(P[b][c],{d:Q(1)}))),
        ssub(smul(P[c][a],P[b][d]), smul({b:Q(1)},smul(P[c][a],{d:Q(1)}))),
    )
    residual={}
    for term in terms:
        for k,v in term.items(): residual[k]=residual.get(k,Q(0))+v
    if any(residual.values()):
        nonzero += 1
        print("first nonzero indices:",a,b,c,d,residual)
        break
print(f"basis dimension: {len(B)}")
print(f"polarized identity evaluations: {len(B)**4}")
print(f"nonzero residuals: {nonzero}")
print("coefficient field: exact rationals")
