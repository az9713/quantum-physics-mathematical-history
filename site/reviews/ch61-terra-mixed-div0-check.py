# Dimension-three ghost-zero currents, scalar degree two, divergence into the 13 density basis.
import runpy,json
from pathlib import Path
from collections import defaultdict
import sympy as S
root=Path('book/reviews');m=runpy.run_path(str(root/'ch61-terra-mixed-gamma0-check.py'));sources=m['sources'];currents=[];labels=[]
for source,name in [('divW_phi2','W_phi2'),('phi_boxphi','phi_dphi')]:
 x=json.loads((root/('ch61-terra-'+source+'-ghost0-invariant-certificate.json')).read_text(encoding='utf8'))
 for col in range(x['invariant_dimension']):
  poly=defaultdict(lambda:S.S.Zero)
  for r,label in enumerate(x['basis_labels']):
   z=S.Rational(x['invariant_basis'][r][col])
   if not z:continue
   for mu in range(4):
    if source=='divW_phi2':
     e,w=label;even=[('phi',(i,),()) for i,n in enumerate(e) for _ in range(n)];even += [('W',(i,mu),()) for i,n in enumerate(w) for _ in range(n)]
    else:
     i,j=label;even=[('phi',(i,),()),('phi',(j,),(mu,))]
    poly[(mu,tuple(sorted(even)))]+=z
  currents.append({k:v for k,v in poly.items() if v});labels.append((name,col))
def div(poly):
 out=defaultdict(lambda:S.S.Zero)
 for (mu,even),co in poly.items():
  for i,(species,comp,der) in enumerate(even):
   rest=even[:i]+even[i+1:];new=(species,comp,tuple(sorted(der+(mu,))));out[(tuple(sorted(rest+(new,))),())]+=co
 return {k:v for k,v in out.items() if v}
images=[div(p) for p in currents];keys=sorted(set().union(*(set(p) for p in sources+images)));idx={k:i for i,k in enumerate(keys)};T=S.zeros(len(keys),len(sources));B=S.zeros(len(keys),len(images))
for j,p in enumerate(sources):
 for k,v in p.items():T[idx[k],j]=v
for j,p in enumerate(images):
 for k,v in p.items():B[idx[k],j]=v
D=(T.T*T).inv()*T.T*B;assert T*D==B
record={'scope':'dimension-3 ghost-zero scalar-degree-two currents to dimension-4 densities; no parameters/sources','source_labels':labels,'matrix':D.tolist(),'rank':D.rank(),'kernel_basis':[v.T.tolist()[0] for v in D.nullspace()],'residual_zero':True,'cohomology_claim':False}
(root/'ch61-terra-mixed-div0-certificate.json').write_text(json.dumps(record,indent=2,default=str)+'\n',encoding='utf8')
print('PASS mixed div0 currents',len(currents),'rank',D.rank(),'zero residual')
