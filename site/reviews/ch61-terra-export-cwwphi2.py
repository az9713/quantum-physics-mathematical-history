# Export six c W^2 phi^2 invariant basis polynomials into the common jet-key scheme.
import json
from pathlib import Path
from collections import defaultdict
import sympy as S
x=json.loads(Path('book/reviews/ch61-terra-cwwphi2-invariant-certificate.json').read_text(encoding='utf8'))
rows=x['basis_labels']; columns=x['invariant_basis']; out=[]
for j in range(x['invariant_dimension']):
 poly=defaultdict(lambda:S.S.Zero)
 for r,(e,w,a) in enumerate(rows):
  z=S.Rational(columns[r][j])
  if not z:continue
  for mu in range(4):
   even=[]
   for i,n in enumerate(e):even += [('phi',(i,),())]*n
   for b,n in enumerate(w):even += [('W',(b,mu),())]*n
   odd=[('c',(a,),())]
   poly[(tuple(sorted(even)),tuple(odd))]+=z
 poly={k:v for k,v in poly.items() if v}
 assert poly
 out.append([{'even_jets':[[s,list(c),list(d)] for s,c,d in key[0]],'odd_jets':[[s,list(c),list(d)] for s,c,d in key[1]],'coefficient':str(co)} for key,co in sorted(poly.items())])
# The Lorentz-sum embedding is injective: exact polynomial rank remains six.
keys=sorted({json.dumps((t['even_jets'],t['odd_jets']),separators=(',',':')) for col in out for t in col})
index={k:i for i,k in enumerate(keys)};M=S.zeros(len(keys),len(out))
for j,col in enumerate(out):
 for t in col:M[index[json.dumps((t['even_jets'],t['odd_jets']),separators=(',',':'))],j]+=S.Rational(t['coefficient'])
assert M.rank()==6
record={'schema':'monomial key = sorted even_jets and sorted odd_jets; jet=(species, component tuple, sorted derivative tuple); odd jets anticommute; rational coefficient','block':'c W^2 phi^2 Lorentz metric contraction','basis_polynomials':out,'expanded_component_keys':len(keys),'exact_basis_rank':6,'cohomology_claim':False}
Path('book/reviews/ch61-terra-cwwphi2-common-basis.json').write_text(json.dumps(record,indent=2)+'\n',encoding='utf8')
print('PASS six common-key polynomial basis vectors; component keys',len(keys),'rank',M.rank())
