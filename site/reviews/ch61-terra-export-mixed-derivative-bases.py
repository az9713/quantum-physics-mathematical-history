# Export complete invariant bases for scalar-degree-two derivative placements.
import json
from pathlib import Path
from collections import defaultdict
import sympy as S
root=Path('book/reviews')
configs=[('cdwphi2','c_divW_phi2'),('cdwphi2','dc_W_phi2'),('cwphidphi','c_W_phi_dphi'),('cphi2-symmetric','c_dphi_dphi'),('cphi2-symmetric','boxc_phi2'),('cphi2-ordered','c_phi_boxphi'),('cphi2-ordered','dc_phi_dphi')]
for source,name in configs:
 x=json.loads((root/('ch61-terra-'+source+'-invariant-certificate.json')).read_text(encoding='utf8'));out=[]
 for col in range(x['invariant_dimension']):
  poly=defaultdict(lambda:S.S.Zero)
  for r,label in enumerate(x['basis_labels']):
   coeff=S.Rational(x['invariant_basis'][r][col])
   if not coeff:continue
   for mu in range(4):
    even=[];odd=[]
    if source=='cdwphi2':
     e,w,a=label;b=w.index(1);even += [('phi',(i,),()) for i,n in enumerate(e) for _ in range(n)]
     even.append(('W',(b,mu),(mu,) if name=='c_divW_phi2' else ()))
     odd.append(('c',(a,),(mu,) if name=='dc_W_phi2' else ()))
    elif source=='cwphidphi':
     a,b,i,j=label;even=[('W',(b,mu),()),('phi',(i,),()),('phi',(j,),(mu,))];odd=[('c',(a,),())]
    elif source=='cphi2-symmetric':
     e,w,a=label;der=(mu,) if name=='c_dphi_dphi' else ();even=[('phi',(i,),der) for i,n in enumerate(e) for _ in range(n)];odd=[('c',(a,),(mu,mu) if name=='boxc_phi2' else ())]
    else:
     a,_,i,j=label;even=[('phi',(i,),()),('phi',(j,),(mu,mu) if name=='c_phi_boxphi' else (mu,))];odd=[('c',(a,),(mu,) if name=='dc_phi_dphi' else ())]
    poly[(tuple(sorted(even)),tuple(sorted(odd)))]+=coeff
  poly={k:v for k,v in poly.items() if v};assert poly
  out.append([{'even_jets':[[s,list(c),list(d)] for s,c,d in key[0]],'odd_jets':[[s,list(c),list(d)] for s,c,d in key[1]],'coefficient':str(co)} for key,co in sorted(poly.items())])
 keys=sorted({json.dumps((t['even_jets'],t['odd_jets']),separators=(',',':')) for col in out for t in col});ix={k:i for i,k in enumerate(keys)};M=S.zeros(len(keys),len(out))
 for j,column in enumerate(out):
  for t in column:M[ix[json.dumps((t['even_jets'],t['odd_jets']),separators=(',',':'))],j]+=S.Rational(t['coefficient'])
 assert M.rank()==x['invariant_dimension']
 record={'schema':'sorted even and odd jets; jet=[species, component tuple, sorted derivative tuple]; rational coefficient','block':name,'basis_polynomials':out,'expanded_component_keys':len(keys),'exact_basis_rank':M.rank(),'cohomology_claim':False}
 (root/('ch61-terra-'+name+'-common-basis.json')).write_text(json.dumps(record,indent=2)+'\n',encoding='utf8')
 print('PASS',name,'rank',M.rank(),'keys',len(keys))
