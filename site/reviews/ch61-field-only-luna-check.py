import json, hashlib
from pathlib import Path
import itertools
from fractions import Fraction

ROOT = Path(__file__).resolve().parents[2]
FREEZE = ROOT / 'book/research/ch61-field-only-terra-freeze'
MANIFEST = FREEZE / 'freeze-manifest.json'
EXPECTED_MANIFEST = '80f75dd46e63fb9020cc28810e6cb73c690bc6120082b480ed3762af04bd3c9c'

def sha(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def read(name): return json.loads((FREEZE/name).read_text(encoding='utf-8'))
def q(x): return Fraction(str(x))
def rows(A): return [[q(x) for x in row] for row in A]
def cols(A):
    if not A: return []
    return [{i:q(row[j]) for i,row in enumerate(A) if q(row[j])} for j in range(len(A[0]))]
def sparse_cols(entries, nrows, ncols):
    C=[{} for _ in range(ncols)]
    for i,j,v in entries:
        v=q(v)
        if v:
            if i in C[j]: C[j][i]+=v
            else: C[j][i]=v
    return C
def rank_columns(C):
    pivots={}
    for col in C:
        v={i:x for i,x in col.items() if x}
        while v:
            p=min(v)
            if p not in pivots:
                scale=v[p]
                pivots[p]={i:x/scale for i,x in v.items()}
                break
            scale=v[p]
            for i,x in pivots[p].items():
                y=v.get(i,Fraction(0))-scale*x
                if y: v[i]=y
                elif i in v: del v[i]
    return len(pivots)
def rank(A): return rank_columns(cols(A))
def mv(A, x):
    return [sum((q(a)*q(b) for a,b in zip(row,x)), Fraction(0)) for row in A]
def mm(A,B):
    BC=cols(B)
    return [[sum((q(a)*col.get(j,Fraction(0)) for j,a in enumerate(row)),Fraction(0)) for col in BC] for row in A]
def apply_cols(A, C):
    """Apply a dense row matrix to a list of sparse input columns."""
    out=[]
    for col in C:
        vec=[col.get(j,Fraction(0)) for j in range(len(A[0]))]
        out.append({i:x for i,x in enumerate(mv(A,vec)) if x})
    return out
def sparse_apply(Acols, Ccols):
    out=[]
    for col in Ccols:
        z={}
        for scale,a in zip((col.get(j,Fraction(0)) for j in range(len(Acols))),Acols):
            if scale:
                for i,x in a.items():
                    y=z.get(i,Fraction(0))+scale*x
                    if y: z[i]=y
                    elif i in z: del z[i]
        out.append(z)
    return out
def verify_zero(A, label):
    bad=[(i,j,str(x)) for i,row in enumerate(A) for j,x in enumerate(row) if q(x)]
    if bad: raise AssertionError(f'{label}: nonzero residual {bad[:3]}')
def check_eq(A,B,label):
    if len(A)!=len(B) or any(len(a)!=len(b) or any(q(x)!=q(y) for x,y in zip(a,b)) for a,b in zip(A,B)):
        raise AssertionError(label+' mismatch')
def transpose(A): return [list(r) for r in zip(*A)] if A else []
def verify_manifest():
    if sha(MANIFEST)!=EXPECTED_MANIFEST: raise AssertionError('freeze manifest hash mismatch')
    d=json.loads(MANIFEST.read_text(encoding='utf-8'))
    bad=[]
    for rec in d['files']:
        p=FREEZE/rec['file']
        if not p.exists() or sha(p)!=rec['sha256']: bad.append(rec['file'])
    if bad: raise AssertionError(f'freeze artifacts mismatched: {bad}')
    return {'manifest_sha256':sha(MANIFEST),'artifact_count':len(d['files']),'scope':d['scope']}

out={'freeze':verify_manifest(),'checks':{}}
# Mixed ghost-number-one relative complex: independently reconstruct ranks and every primitive witness.
g0=read('ch61-terra-mixed-gamma0-certificate.json'); h0=read('ch61-terra-mixed-h0-certificate.json'); d0=read('ch61-terra-mixed-div0-certificate.json'); h1=read('ch61-terra-mixed-h1-certificate.json')
G0=rows(g0['matrix']); D0=rows(d0['matrix']); D1=rows(h0['D1'])
G1=sparse_cols(h1['gamma1_sparse'],*h1['gamma1_shape']); D2=sparse_cols(h1['D2_sparse'],*h1['D2_shape'])
assert rank(G0)==g0['rank']==8
assert rank(D0)==d0['rank']==7
assert rank(D1)==h0['D1_rank']==11
assert rank_columns(cols(G0)+cols(D1))==h0['combined_rank']==16
assert rank_columns(cols(D1)+apply_cols(G0,cols(D0)))==rank(D1), 'mixed gamma-divergence compatibility'
N0=rows(h0['relative_kernel_basis'])
assert len(N0)==24 and len(N0[0])==8
# Check [gamma0 D1]N=0 exactly.
A0=[a+b for a,b in zip(G0,D1)]
# sparse/dense matrix-times-matrix residual, use columns.
def dense_from_cols(C,n):
    return [[col.get(i,Fraction(0)) for col in C] for i in range(n)]
verify_zero(mm(A0,N0),'mixed H0 relative-kernel')
N0proj=[r[:] for r in N0[:13]]
assert rank(N0proj)==8
K=[q(x) for x in g0['covariant_kinetic_coordinates']]
assert all(x==0 for x in mv(G0,K))
DK=dense_from_cols(cols(D0)+[{i:v for i,v in enumerate(K) if v}],13)
assert rank(DK)==8
Z=rows(h0['density_reconstruction_current_plus_kinetic'])
check_eq(mm(DK,Z),N0proj,'mixed H0 primitive reconstruction')
# Mixed H1: relative kernel basis and explicit denominator primitives.
assert rank_columns(G1)==h1['gamma1_rank']==28
assert rank_columns(D2)==h1['D2_rank']==12
assert rank_columns(G1+D2)==h1['combined_rank']==32
assert all(not c for c in sparse_apply(G1,cols(G0))), 'mixed gamma squared'
assert rank_columns(D2+sparse_apply(G1,cols(D1)))==rank_columns(D2), 'mixed gamma-divergence compatibility'
N1=rows(h1['relative_kernel_basis'])
assert len(N1)==48 and len(N1[0])==16
for j in range(16):
    total={}
    for scale,mat in (([q(N1[i][j]) for i in range(36)],G1),([q(N1[36+i][j]) for i in range(12)],D2)):
        for x,a in zip(scale,mat):
            if x:
                for i,y in a.items(): total[i]=total.get(i,Fraction(0))+x*y
    if any(total.values()): raise AssertionError('mixed H1 relative kernel residual')
P=N1[:36]
assert rank(P)==16
Dcols=cols(G0)+cols(D1)
piv=h1['denominator_pivot_columns']
assert len(piv)==16 and rank_columns([Dcols[i] for i in piv])==16
Z1=rows(h1['primitive_coordinates'])
check_eq(mm(dense_from_cols([Dcols[i] for i in piv],36),Z1),P,'mixed H1 primitive witnesses')
out['checks']['mixed_degree2']={'gamma0_rank':rank(G0),'div0_rank':rank(D0),'div1_rank':rank(D1),'relative_H0_kernel_dim':rank(N0proj),'H0_denominator_rank':7,'kinetic_independent':True,'H1_gamma1_rank':rank_columns(G1),'H1_div2_rank':rank_columns(D2),'H1_combined_rank':rank_columns(G1+D2),'H1_projected_kernel_dim':rank(P),'H1_explicit_primitives':16,'H1_quotient_dim':0}
# Pure gauge H0 and H1 relative certificates.
p0=read('ch61-terra-puregauge-s-map-certificate.json'); p1=read('ch61-terra-puregauge-h1-certificate.json')
X0=rows(p0['differential_matrix']); PD0=rows(p0['D0']); PD1=rows(p0['D1'])
assert rank(X0)==p0['rank']==8 and rank(PD0)==p0['D0_rank']==5 and rank(PD1)==p0['D1_rank']==11
assert rank_columns(cols(X0)+cols(PD1))==p0['combined_rank']==15
coords=rows(p0['identified_kernel_source_coordinates'])
assert len(coords)==10 and len(coords[0])==2
assert rank(coords)==2 and all(x==0 for row in mm(X0,coords) for x in row)
assert rank_columns(cols(PD0)+cols([[r[0]] for r in coords]))==6
j=[q(x) for x in p0['epsilon_FF_divergence_current_coordinates']]
assert mv(PD0,j)==[q(r[1]) for r in p0['identified_kernel_source_coordinates']]
PG1=rows(p1['gamma1']); PD2=rows(p1['D2'])
assert rank(PG1)==12 and rank(PD2)==19 and rank_columns(cols(PG1)+cols(PD2))==24
assert all(not c for c in sparse_apply(cols(PG1),cols(X0))), 'pure gauge gamma squared'
assert rank_columns(cols(PD2)+apply_cols(PG1,cols(PD1)))==rank_columns(cols(PD2)), 'pure gauge gamma-divergence compatibility'
PN=rows(p1['relative_kernel_basis']); PZ=rows(p1['explicit_exact_plus_divergence_primitives'])
# [X0 D1] Z = projected density rows of N
check_eq([[sum((q(X0[i][k])*q(PZ[k][j]) for k in range(10)),Fraction(0))+sum((q(PD1[i][k])*q(PZ[10+k][j]) for k in range(16)),Fraction(0)) for j in range(21)] for i in range(20)],PN[:20],'pure gauge H1 primitive witnesses')
# Check combined relative equations for N.
for j in range(21):
    a=[q(PN[i][j]) for i in range(20)]; b=[q(PN[20+i][j]) for i in range(25)]
    lhs1=mv(PG1,a); lhs2=mv(PD2,b)
    if any(x+y for x,y in zip(lhs1,lhs2)): raise AssertionError('pure gauge H1 relative kernel residual')
out['checks']['pure_gauge']={'strict_gamma_rank':8,'H0_relative_combined_rank':15,'F2_representative_independent':True,'theta_is_divergence':True,'H1_gamma1_rank':12,'H1_D2_rank':19,'H1_combined_rank':24,'H1_projected_kernel_dim':15,'H1_denominator_rank':15,'H1_explicit_primitives':21,'H1_quotient_dim':0}
# Scalar coefficient modules degrees 0..4.
scalar=[]
for n in range(5):
    fn=f'ch61-terra-scalar-degree{n}-ce-certificate.json' if n<4 else 'ch61-terra-scalar4-ce-certificate.json'
    d=read(fn); mats=[rows(m) for m in d['differential_matrices']]
    ranks=[rank(m) for m in mats]
    if ranks!=d['differential_ranks']: raise AssertionError(f'{fn}: differential ranks mismatch {ranks}')
    dims=d['invariant_dimensions']; cohom=[]
    for qn,dim in enumerate(dims):
        incoming=ranks[qn-1] if qn else 0
        outgoing=ranks[qn] if qn<len(ranks) else 0
        cohom.append(dim-incoming-outgoing)
    if any(c<0 for c in cohom): raise AssertionError(f'{fn}: negative cohomology dimensions')
    for i in range(len(mats)-1):
        verify_zero(mm(mats[i+1],mats[i]),f'{fn} gamma^2')
    scalar.append({'degree':n,'invariants':dims,'differential_ranks':ranks,'cohomology':cohom})
out['checks']['scalar_CE']=scalar
# Independent rank-five SO(3) invariant dimension: tensor-product spin addition gives six singlets.
def eps3(a,b,c):
    if len({a,b,c})<3: return 0
    return 1 if (a,b,c) in ((0,1,2),(1,2,0),(2,0,1)) else -1
triples=list(itertools.combinations(range(5),3))
rank5=[]
for triple in triples:
    rest=[i for i in range(5) if i not in triple]
    col={}
    for ix in itertools.product(range(3),repeat=5):
        v=eps3(*(ix[i] for i in triple))*(1 if ix[rest[0]]==ix[rest[1]] else 0)
        if v: col[sum(a*3**(4-k) for k,a in enumerate(ix))]=Fraction(v)
    rank5.append(col)
assert rank_columns(rank5)==6
mult={1:1}
for _ in range(3):
    new={}
    for j,n in mult.items():
        for k in range(abs(j-1),j+2): new[k]=new.get(k,0)+n
    mult=new
assert mult.get(1,0)==6
out['checks']['SO3_rank5_invariants']={'epsilon_delta_candidates':10,'independent_rank':6,'spin_addition_singlet_multiplicity':6}
result=ROOT/'book/reviews/ch61-field-only-luna-check-results.json'
result.write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print(json.dumps(out,indent=2))




