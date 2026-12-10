# Restricted C61 pure-gauge H^1(gamma|d), exact rational component certificate.
from collections import defaultdict
from itertools import product
import runpy,sympy as S,json
from pathlib import Path
one=runpy.run_path('book/reviews/ch61-terra-puregauge-s-map-check.py')
two=runpy.run_path('book/reviews/ch61-terra-twoghost-gauge-check.py')
tgt=one['tgt'];X0=one['X'];D1=one['D1'];dot=one['dot'];eps=one['eps'];twoghost=two['twoghost'];blocks=two['blocks']
target_blocks,target=blocks(4);current_blocks,currents=blocks(3,True)
assert len(tgt)==20 and len(target)==40 and len(currents)==25

def push(out,g1,g2,ws,co):
 pair,sg=twoghost(g1,g2)
 if sg and co:out[(pair,tuple(sorted(ws)))]+=co*sg

def gamma1(poly):
 out=defaultdict(S.Rational if False else int)
 for (gjet,ws),co in poly.items():
  a,I=gjet
  # sc^a = -1/2 epsilon^a_bc c^b c^c, differentiated by Leibniz.
  for mask in range(1<<len(I)):
   J=tuple(I[j] for j in range(len(I)) if mask&(1<<j));K=tuple(I[j] for j in range(len(I)) if not mask&(1<<j))
   for b,c in product(range(3),repeat=2):
    e=eps(a,b,c)
    if e:push(out,(b,tuple(sorted(J))),(c,tuple(sorted(K))),list(ws),-S.Rational(1,2)*co*e)
  # Odd ghost crossing s gives a minus sign.
  for i,(color,Iw,mu) in enumerate(ws):
   rest=list(ws[:i]+ws[i+1:]);push(out,gjet,(color,tuple(sorted(Iw+(mu,)))),rest,-co)
   for mask in range(1<<len(Iw)):
    J=tuple(Iw[j] for j in range(len(Iw)) if mask&(1<<j));K=tuple(Iw[j] for j in range(len(Iw)) if not mask&(1<<j))
    for b,c in product(range(3),repeat=2):
     e=eps(color,b,c)
     if e:push(out,gjet,(c,tuple(sorted(K))),rest+[(b,tuple(sorted(J)),mu)],-co*e)
 return {k:v for k,v in out.items() if v}

def div2(poly):
 out=defaultdict(int)
 for (mu,ghosts,ws),co in poly.items():
  for i,(a,I) in enumerate(ghosts):
   ng=(a,tuple(sorted(I+(mu,))))
   if i==0:push(out,ng,ghosts[1],list(ws),co)
   else:push(out,ghosts[0],ng,list(ws),co)
  for i,(a,I,nu) in enumerate(ws):
   nw=list(ws[:i]+((a,tuple(sorted(I+(mu,))),nu),)+ws[i+1:]);push(out,ghosts[0],ghosts[1],nw,co)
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
X1=project(target,[gamma1(p) for p in tgt]);D2=project(target,[div2(p) for p in currents])
assert X1*X0==S.zeros(40,10)
assert D2.row_join(X1*D1).rank()==D2.rank()
combined=X1.row_join(D2);closed=20-combined.rank()+D2.rank();denom=X0.row_join(D1).rank();result=closed-denom
assert result>=0
out={'scope':'g=1 pure gauge; exactly one ghost in dimension-four density and exactly two ghosts in target; no scalars, antifields, parameter insertions or ghost-negative primitives','target2_blocks':target_blocks,'current2_blocks':current_blocks,'gamma1':X1.tolist(),'D2':D2.tolist(),'gamma1_rank':X1.rank(),'D2_rank':D2.rank(),'combined_rank':combined.rank(),'closed_projection_dim':closed,'exact_plus_divergence_rank':denom,'relative_quotient_dim':result,'gamma_squared_zero_exact':True,'divergence_compatibility_exact':True,'image_membership_exact':True,'negative_ghost_primitives_in_restricted_complex':False,'full_source_extended_cohomology_claim':False}
Path('book/reviews/ch61-terra-puregauge-h1-certificate.json').write_text(json.dumps(out,indent=2,default=str)+'\n',encoding='utf8')
print('PASS restricted H1 maps: gamma1,D2,combined ranks',X1.rank(),D2.rank(),combined.rank(),'closed',closed,'denominator',denom,'quotient',result)
# A concrete primitive for every relative cocycle, not just matching dimensions.
E=X0.row_join(D1);ns=combined.nullspace();N=S.Matrix.hstack(*ns);A=N[:20,:]
Z,parameters=E.gauss_jordan_solve(A);zeros={v:S.S.Zero for v in parameters};Z=Z.subs(zeros)
assert E*Z==A and combined*N==S.zeros(40,N.cols)
out['combined_rref']=combined.rref()[0].tolist();out['denominator_rref']=E.rref()[0].tolist()
out['relative_kernel_basis']=N.tolist();out['explicit_exact_plus_divergence_primitives']=Z.tolist();out['primitive_identity_verified']=True
out['primitive_interpretation']='Each column of the projected relative-kernel basis equals X0 times its first 10 primitive entries plus D1 times its remaining 16 entries.'
Path('book/reviews/ch61-terra-puregauge-h1-certificate.json').write_text(json.dumps(out,indent=2,default=str)+'\n',encoding='utf8')
print('PASS explicit exact-plus-divergence primitives for all',N.cols,'relative-kernel basis vectors')
