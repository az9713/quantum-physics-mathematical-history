import json
from pathlib import Path
from collections import defaultdict
import sympy as S
root=Path('book/reviews')
for name in ('WW_phi2','divW_phi2','W_phi_dphi','phi_boxphi','dphi_dphi'):
 x=json.loads((root/('ch61-terra-'+name+'-ghost0-invariant-certificate.json')).read_text(encoding='utf8'));out=[]
 for col in range(x['invariant_dimension']):
  poly=defaultdict(lambda:S.S.Zero)
  for r,label in enumerate(x['basis_labels']):
   coeff=S.Rational(x['invariant_basis'][r][col])
   if not coeff:continue
   for mu in range(4):
    even=[]
    if name in ('WW_phi2','divW_phi2'):
     e,w=label;even += [('phi',(i,),()) for i,n in enumerate(e) for _ in range(n)]
     even += [('W',(i,mu),(mu,) if name=='divW_phi2' else ()) for i,n in enumerate(w) for _ in range(n)]
    elif name=='W_phi_dphi':
     i,j,b=label;even=[('W',(b,mu),()),('phi',(i,),()),('phi',(j,),(mu,))]
    elif name=='phi_boxphi':
     i,j=label;even=[('phi',(i,),()),('phi',(j,),(mu,mu))]
    else:even=[('phi',(i,),(mu,)) for i,n in enumerate(label) for _ in range(n)]
    poly[(tuple(sorted(even)),())]+=coeff
  poly={k:v for k,v in poly.items() if v};assert poly
  out.append([{'even_jets':[[s,list(c),list(d)] for s,c,d in key[0]],'odd_jets':[],'coefficient':str(co)} for key,co in sorted(poly.items())])
 keys=sorted({json.dumps(t['even_jets'],separators=(',',':')) for column in out for t in column});ix={k:i for i,k in enumerate(keys)};M=S.zeros(len(keys),len(out))
 for j,column in enumerate(out):
  for t in column:M[ix[json.dumps(t['even_jets'],separators=(',',':'))],j]+=S.Rational(t['coefficient'])
 assert M.rank()==x['invariant_dimension']
 record={'schema':'sorted even/odd jets; jet=[species, component tuple, sorted derivative tuple]; rational coefficient','block':name,'basis_polynomials':out,'expanded_component_keys':len(keys),'exact_basis_rank':M.rank(),'cohomology_claim':False}
 (root/('ch61-terra-'+name+'-ghost0-common-basis.json')).write_text(json.dumps(record,indent=2)+'\n',encoding='utf8')
 print('PASS',name,'rank',M.rank(),'keys',len(keys))
