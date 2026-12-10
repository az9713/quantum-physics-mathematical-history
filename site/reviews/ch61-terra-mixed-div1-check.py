# Exact gamma-modulo-d scalar-degree-two ghost-zero problem within the field-only subcomplex.
import runpy,json
from pathlib import Path
from collections import defaultdict
import sympy as S
root=Path('book/reviews');m=runpy.run_path(str(root/'ch61-terra-mixed-gamma0-check.py'));z=runpy.run_path(str(root/'ch61-terra-mixed-div0-check.py'));target=m['target'];X=m['X'];D0=z['D'];currents=[];labels=[]
configs=[('cdwphi2','c_W_phi2'),('cphi2-ordered','c_phi_dphi'),('cphi2-symmetric','dc_phi2')]
for source,name in configs:
 x=json.loads((root/('ch61-terra-'+source+'-invariant-certificate.json')).read_text(encoding='utf8'))
 for col in range(x['invariant_dimension']):
  poly=defaultdict(lambda:S.S.Zero)
  for r,label in enumerate(x['basis_labels']):
   zc=S.Rational(x['invariant_basis'][r][col])
   if not zc:continue
   for mu in range(4):
    if source=='cdwphi2':
     e,w,a=label;b=w.index(1);even=[('phi',(i,),()) for i,n in enumerate(e) for _ in range(n)]+[('W',(b,mu),())];odd=[('c',(a,),())]
    elif source=='cphi2-ordered':
     a,_,i,j=label;even=[('phi',(i,),()),('phi',(j,),(mu,))];odd=[('c',(a,),())]
    else:
     e,w,a=label;even=[('phi',(i,),()) for i,n in enumerate(e) for _ in range(n)];odd=[('c',(a,),(mu,))]
    poly[(mu,tuple(sorted(even)),tuple(odd))]+=zc
  currents.append({k:v for k,v in poly.items() if v});labels.append((name,col))
def div(poly):
 out=defaultdict(lambda:S.S.Zero)
 for (mu,even,odd),co in poly.items():
  for i,(species,comp,der) in enumerate(even):
   rest=even[:i]+even[i+1:];new=(species,comp,tuple(sorted(der+(mu,))));out[(tuple(sorted(rest+(new,))),odd)]+=co
  for i,(species,comp,der) in enumerate(odd):
   rest=odd[:i]+odd[i+1:];new=(species,comp,tuple(sorted(der+(mu,))));out[(even,tuple(sorted(rest+(new,))))]+=co
 return {k:v for k,v in out.items() if v}
images=[div(p) for p in currents];keys=sorted(set().union(*(set(p) for p in target+images)));idx={k:i for i,k in enumerate(keys)};T=S.zeros(len(keys),len(target));B=S.zeros(len(keys),len(images))
for j,p in enumerate(target):
 for k,v in p.items():T[idx[k],j]=v
for j,p in enumerate(images):
 for k,v in p.items():B[idx[k],j]=v
D1=(T.T*T).inv()*T.T*B;assert T*D1==B
assert D1.row_join(X*D0).rank()==D1.rank()
rank=D1.rank();closed=X.cols-X.row_join(D1).rank()+rank;quot=closed-D0.rank()
kin=m['coords'];assert X*kin==S.zeros(X.rows,1)
record={'scope':'dimension-four scalar-degree-two, pure field/ghost complex, no antifields, nonminimal variables, parameters or negative ghost primitives; Lorentz and SU2 invariants','current_labels':labels,'D1':D1.tolist(),'D1_rank':rank,'combined_rank':X.row_join(D1).rank(),'relative_closed_dim':closed,'D0_rank':D0.rank(),'quotient_dim':quot,'gamma_divergence_compatibility':True,'covariant_kinetic_nontrivial':D0.row_join(kin).rank()>D0.rank(),'no_full_source_extended_claim':True}

# Explicit primitive/reconstruction for every relative cocycle basis column.
M=X.row_join(D1);ns=M.nullspace();N=S.Matrix.hstack(*ns);A=N[:X.cols,:];E=D0.row_join(kin);Z=(E.T*E).inv()*E.T*A
assert M*N==S.zeros(M.rows,N.cols) and E*Z==A
record['relative_kernel_basis']=N.tolist();record['density_reconstruction_current_plus_kinetic']=Z.tolist();record['explicit_reconstruction_verified']=True
(root/'ch61-terra-mixed-h0-certificate.json').write_text(json.dumps(record,indent=2,default=str)+'\n',encoding='utf8')
print('PASS mixed H0 current1',len(currents),'D1 rank',rank,'relative closed',closed,'quotient',quot,'kin nontrivial',record['covariant_kinetic_nontrivial'])
