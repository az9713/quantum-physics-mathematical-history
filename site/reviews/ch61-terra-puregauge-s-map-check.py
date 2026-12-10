# Exact s action from dimension-4 ghost-zero pure-gauge singlets to one-ghost singlets.
# g=1 represents the g!=0 patch after Wprime=g W, cprime=g c.
from itertools import combinations,permutations,product
from collections import defaultdict
import sympy as S,json
from pathlib import Path

def sign(p):return (-1)**sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))
def eps(a,b,c):return 0 if len({a,b,c})<3 else sign((a,b,c))
def partitions(n,hi=None):
 if n==0:yield ();return
 if hi is None:hi=n
 for x in range(min(n,hi),0,-1):
  for tail in partitions(n-x,x):yield (x,)+tail
pairs=[((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2))]
def cspec(n):
 if n==1:return []
 if n==2:return [('d',((0,1),))]
 if n==3:return [('e',((0,1,2),))]
 if n==4:return [('d',p) for p in pairs]
 if n==5:return [('ed',(c,tuple(i for i in range(5) if i not in c))) for c in combinations(range(5),3)]
def ca(kind,pattern,n):
 if kind=='d':
  for vals in product(range(3),repeat=len(pattern)):
   a=[None]*n
   for ix,val in zip(pattern,vals):
    for i in ix:a[i]=val
   yield a,1
 elif kind=='e':
  for p in permutations(range(3)):yield list(p),sign(p)
 else:
  tri,pair=pattern
  for p in permutations(range(3)):
   for d in range(3):
    a=[None]*5
    for i,v in zip(tri,p):a[i]=v
    for i in pair:a[i]=d
    yield a,sign(p)
def la(k):
 if k<3:
  for a,b in product(range(4),repeat=2):
   mu=[None]*4
   for i in pairs[k][0]:mu[i]=a
   for i in pairs[k][1]:mu[i]=b
   yield mu,1
 else:
  for p in permutations(range(4)):yield p,sign(p)
def invariants(g,weights,ghost):
 nw=len(weights);n=nw+int(ghost);cols=[]
 for kind,pat in cspec(n):
  for lk in range(4):
   poly=defaultdict(int)
   for color,sc in ca(kind,pat,n):
    for mu,sl in la(lk):
     off=g if ghost else 0;gjet=(color[0],tuple(sorted(mu[:g]))) if ghost else None;ws=[]
     for i,w in enumerate(weights):
      r=w-1;der=tuple(sorted(mu[off:off+r]));off+=r;idx=mu[off];off+=1;ws.append((color[i+int(ghost)],der,idx))
     key=(gjet,tuple(sorted(ws))) if ghost else tuple(sorted(ws));poly[key]+=sc*sl
   cols.append({k:v for k,v in poly.items() if v})
 return cols
def independent(cols):
 keys=sorted(set().union(*(set(c) for c in cols))) if cols else []
 if not keys:return []
 M=S.Matrix([[col.get(k,0) for col in cols] for k in keys]);piv=(M.T*M).rref()[1]
 return [cols[i] for i in piv]
def add(out,key,val):
 if val:out[key]+=val
def differential(poly):
 out=defaultdict(int)
 for ws,co in poly.items():
  for i,(a,I,mu) in enumerate(ws):
   others=list(ws[:i]+ws[i+1:])
   add(out,((a,tuple(sorted(I+(mu,)))),tuple(sorted(others))),co)
   for mask in range(1<<len(I)):
    J=tuple(I[j] for j in range(len(I)) if mask&(1<<j));K=tuple(I[j] for j in range(len(I)) if not mask&(1<<j))
    for b,c in product(range(3),repeat=2):
     e=eps(a,b,c)
     if e:add(out,((c,tuple(sorted(K))),tuple(sorted(others+[(b,tuple(sorted(J)),mu)]))),co*e)
 return {k:v for k,v in out.items() if v}
def dot(a,b):
 if len(a)>len(b):a,b=b,a
 return sum(v*b.get(k,0) for k,v in a.items())
src=[];slabels=[]
for w in partitions(4):
 for i,p in enumerate(independent(invariants(0,w,False))):src.append(p);slabels.append({'gauge_weights':w,'basis':i})
tgt=[];tlabels=[]
for g in range(5):
 for w in partitions(4-g):
  for i,p in enumerate(independent(invariants(g,w,True))):tgt.append(p);tlabels.append({'ghost_derivatives':g,'gauge_weights':w,'basis':i})
assert len(src)==10 and len(tgt)==20
images=[differential(p) for p in src];G=S.Matrix([[dot(a,b) for b in tgt] for a in tgt]);B=S.Matrix([[dot(a,b) for b in images] for a in tgt]);X=G.inv()*B
for j,image in enumerate(images):
 residual=defaultdict(lambda:S.S.Zero)
 for k,v in image.items():residual[k]+=v
 for i,col in enumerate(tgt):
  for k,v in col.items():residual[k]-=X[i,j]*v
 assert all(v==0 for v in residual.values()),('image outside target',j)
R,piv=X.rref();out={'scope':'g=1 nonzero-coupling representative, minimal sector, dimension-four pure gauge with no antifields/scalars/parameters: s maps ghost-zero singlets to exactly-one-ghost singlets before d quotient','source_basis':slabels,'target_basis':tlabels,'differential_matrix':X.tolist(),'rref':R.tolist(),'rank':len(piv),'pivots':list(piv),'kernel':[list(v) for v in X.nullspace()],'image_membership_exact':True,'modulo_total_derivatives':False,'cohomology_claim':False}
Path('book/reviews/ch61-terra-puregauge-s-map-certificate.json').write_text(json.dumps(out,indent=2,default=str)+'\n',encoding='utf8')
print('PASS exact s image membership, 20x10 map rank',out['rank'],'kernel dimension',len(out['kernel']))
# Identify the two strict s-kernel generators directly as F^2 and epsilon F F.
def field_strength(a,mu,nu):
 p=defaultdict(int)
 p[((a,(mu,),nu),)]+=1;p[((a,(nu,),mu),)]-=1
 for b,c in product(range(3),repeat=2):
  e=eps(a,b,c)
  if e:p[tuple(sorted(((b,(),mu),(c,(),nu))))]+=e
 return {k:v for k,v in p.items() if v}
def multiply(a,b,scale,out):
 for ka,va in a.items():
  for kb,vb in b.items():out[tuple(sorted(ka+kb))]+=scale*va*vb
f2=defaultdict(int);ff=defaultdict(int)
for a in range(3):
 for mu,nu in product(range(4),repeat=2):
  F=field_strength(a,mu,nu);multiply(F,F,1,f2)
 for perm in permutations(range(4)):
  mu,nu,rho,sig=perm;multiply(field_strength(a,mu,nu),field_strength(a,rho,sig),sign(perm),ff)
f2={k:v for k,v in f2.items() if v};ff={k:v for k,v in ff.items() if v}
H=S.Matrix([[dot(a,b) for b in src] for a in src]);V=S.Matrix([[dot(a,b) for b in (f2,ff)] for a in src]);Y=H.inv()*V
for j,p in enumerate((f2,ff)):
 residual=defaultdict(lambda:S.S.Zero)
 for k,v in p.items():residual[k]+=v
 for i,col in enumerate(src):
  for k,v in col.items():residual[k]-=Y[i,j]*v
 assert all(v==0 for v in residual.values())
assert X*Y==S.zeros(20,2) and Y.rank()==2
out['identified_kernel_generators']=['F^a_{mu nu} F^a_{mu nu}','epsilon_{mu nu rho sigma} F^a_{mu nu} F^a_{rho sigma}']
out['identified_kernel_source_coordinates']=Y.tolist()
Path('book/reviews/ch61-terra-puregauge-s-map-certificate.json').write_text(json.dumps(out,indent=2,default=str)+'\n',encoding='utf8')
print('PASS exact kernel basis identified as F^2 and epsilon F F (no divergence quotient)')
# Exact invariant local-vector currents of dimension three, with zero or one ghost.
def currents(g,weights,ghost):
 nw=len(weights);n=nw+int(ghost);cols=[]
 for kind,pat in cspec(n):
  for lk in range(4):
   poly=defaultdict(int)
   for color,sc in ca(kind,pat,n):
    for mu,sl in la(lk):
     free=mu[0];off=1+g if ghost else 1;gjet=(color[0],tuple(sorted(mu[1:1+g]))) if ghost else None;ws=[]
     for i,w in enumerate(weights):
      r=w-1;der=tuple(sorted(mu[off:off+r]));off+=r;idx=mu[off];off+=1;ws.append((color[i+int(ghost)],der,idx))
     assert off==4
     key=(free,gjet,tuple(sorted(ws))) if ghost else (free,tuple(sorted(ws)));poly[key]+=sc*sl
   cols.append({k:v for k,v in poly.items() if v})
 return cols
def divergence(poly,ghost):
 out=defaultdict(int)
 for key,co in poly.items():
  if ghost:
   mu,gjet,ws=key;ga,GI=gjet
   add(out,((ga,tuple(sorted(GI+(mu,)))),ws),co)
  else:mu,ws=key;gjet=None
  for i,(a,I,nu) in enumerate(ws):
   nxt=tuple(sorted(ws[:i]+((a,tuple(sorted(I+(mu,))),nu),)+ws[i+1:]))
   add(out,(gjet,nxt) if ghost else nxt,co)
 return {k:v for k,v in out.items() if v}
def project(target,vecs):
 gram=S.Matrix([[dot(a,b) for b in target] for a in target]); rhs=S.Matrix([[dot(a,b) for b in vecs] for a in target]);coords=gram.inv()*rhs
 for j,vec in enumerate(vecs):
  res=defaultdict(lambda:S.S.Zero)
  for k,v in vec.items():res[k]+=v
  for i,col in enumerate(target):
   for k,v in col.items():res[k]-=coords[i,j]*v
  assert all(v==0 for v in res.values()),j
 return coords
j0=[];j0labels=[]
for w in partitions(3):
 for i,p in enumerate(independent(currents(0,w,False))):j0.append(p);j0labels.append({'gauge_weights':w,'basis':i})
j1=[];j1labels=[]
for g in range(4):
 for w in partitions(3-g):
  for i,p in enumerate(independent(currents(g,w,True))):j1.append(p);j1labels.append({'ghost_derivatives':g,'gauge_weights':w,'basis':i})
D0=project(src,[divergence(p,False) for p in j0]);D1=project(tgt,[divergence(p,True) for p in j1]);combined=X.row_join(D1)
assert combined.rank()==D1.rank()+(X.row_join(D1).rank()-D1.rank())
# Divergences of ghost-zero currents are relative cocycles: s dJ lies in d of one-ghost currents.
assert D1.row_join(X*D0).rank()==D1.rank()
relative_dim=len(src)-combined.rank()+D1.rank(); quotient_dim=relative_dim-D0.rank()
assert quotient_dim>=0
out['divergence_zero_ghost_current_basis']=j0labels;out['divergence_one_ghost_current_basis']=j1labels
out['D0']=D0.tolist();out['D1']=D1.tolist();out['D0_rank']=D0.rank();out['D1_rank']=D1.rank();out['combined_rank']=combined.rank();out['relative_cocycle_projection_dimension']=relative_dim;out['relative_quotient_dimension']=quotient_dim
out['relative_scope']='pure-gauge, no antifields/scalars/dimensionful parameters, g=1, ghost-zero dimension-four local polynomials modulo all pure-gauge invariant local currents; s-exact negative-ghost-number sources are absent by construction'
Path('book/reviews/ch61-terra-puregauge-s-map-certificate.json').write_text(json.dumps(out,indent=2,default=str)+'\n',encoding='utf8')
print('PASS pure-gauge relative maps: current counts',len(j0),len(j1),'ranks D0,D1,combined',D0.rank(),D1.rank(),combined.rank(),'relative dim',relative_dim,'quotient dim',quotient_dim)
# Identify the one-dimensional relative quotient: F^2 survives; epsilon F F is a divergence.
F2=Y[:,0];FF=Y[:,1]
assert X*F2==S.zeros(20,1) and X*FF==S.zeros(20,1)
assert D0.row_join(FF).rank()==D0.rank()
assert D0.row_join(F2).rank()==D0.rank()+1==relative_dim
# Provide exact coefficients for the Chern-Pontryagin divergence in the current basis.
sol=S.linsolve((D0,FF));tup=next(iter(sol));parameters=set().union(*(v.free_symbols for v in tup));choice={p:0 for p in parameters};cs=S.Matrix([v.subs(choice) for v in tup]);assert D0*cs==FF
out['relative_representative']='F^a_{mu nu} F^a_{mu nu}'
out['epsilon_FF_divergence_current_coordinates']=list(cs)
out['relative_representative_plus_divergences_rank']=D0.row_join(F2).rank()
Path('book/reviews/ch61-terra-puregauge-s-map-certificate.json').write_text(json.dumps(out,indent=2,default=str)+'\n',encoding='utf8')
print('PASS restricted relative quotient generated by F^2; epsilon F F is an exact divergence')
