# Verify source-left constant-ghost Cartan relation directly on live minimal generators.
import runpy,hashlib,json
from itertools import product
from collections import defaultdict
from pathlib import Path
import sympy as S
p=Path('book/research/ch61-antifield-s-map-luna.py');m=runpy.run_path(str(p));var=m['var'];sbase=m['sbase'];add=m['addp'];trim=m['trim'];J=m['J'];eps=S.LeviCivita
def contract(poly,a):
 out=defaultdict(lambda:S.S.Zero)
 for (ev,od),co in poly.items():
  for i,(species,comp,der) in enumerate(od):
   if species=='c' and comp==(a,) and not der:out[(ev,od[:i]+od[i+1:])]+=co*(-1)**i
 return trim(out)
checks=0
for species,components in [('W',list(product(range(3),range(4)))),('phi',[(i,) for i in range(4)]),('c',[(i,) for i in range(3)]),('KW',list(product(range(3),range(4)))),('Kphi',[(i,) for i in range(4)]),('L',[(i,) for i in range(3)])]:
 for comp in components:
  for a in range(3):
   expected={}
   if species in ('W','c','KW','L'):
    i=comp[0]
    for j in range(3):
     co=eps(a,i,j)
     if co:expected=add(expected,var(species,(j,)+comp[1:]),co)
   else:
    i=comp[0]
    for j in range(4):
     if J[a][i,j]:expected=add(expected,var(species,(j,)),-J[a][i,j])
   assert contract(sbase(species,comp),a)==expected,(species,comp,a)
   checks+=1
out={'source_script_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'generator_component_checks':checks,'source_and_field_generators':['W','phi','c','KW','Kphi','L'],'source_nilpotency_imported_not_proved':True,'lorentz_reduction_claim':False}
Path('book/reviews/ch61-terra-cartan-live-source-certificate.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf8')
print('PASS constant-ghost Cartan identity on',checks,'minimal field/source generator components')
