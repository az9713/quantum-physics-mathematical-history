# Common-key exports for derivative-free scalar coefficient complexes.
import json
from itertools import combinations
from pathlib import Path
from collections import defaultdict
import sympy as S
r=Path('book/reviews')
def exponents(n,k=4):
 if k==1:yield (n,);return
 for i in range(n+1):
  for tail in exponents(n-i,k-1):yield (i,)+tail
for degree in (0,2,4):
 filename='ch61-terra-scalar4-ce-certificate.json' if degree==4 else 'ch61-terra-scalar-degree'+str(degree)+'-ce-certificate.json';x=json.loads((r/filename).read_text(encoding='utf8'))
 for gh in (0,1):
  labels=[(e,g) for e in exponents(degree) for g in combinations(range(3),gh)];basis=x['invariant_bases'][gh];n=x['invariant_dimensions'][gh];out=[]
  for j in range(n):
   terms=[]
   for i,(e,g) in enumerate(labels):
    co=S.Rational(basis[i][j])
    if not co:continue
    even=[('phi',(a,),()) for a,q in enumerate(e) for _ in range(q)];odd=[('c',(a,),()) for a in g]
    terms.append({'even_jets':[[s,list(c),list(d)] for s,c,d in even],'odd_jets':[[s,list(c),list(d)] for s,c,d in odd],'coefficient':str(co)})
   out.append(terms)
  keys=sorted({json.dumps((t['even_jets'],t['odd_jets']),separators=(',',':')) for col in out for t in col});ix={k:i for i,k in enumerate(keys)};M=S.zeros(len(keys),len(out))
  for j,col in enumerate(out):
   for t in col:M[ix[json.dumps((t['even_jets'],t['odd_jets']),separators=(',',':'))],j]+=S.Rational(t['coefficient'])
  assert M.rank()==len(out)
  (r/('ch61-terra-scalar'+str(degree)+'-ghost'+str(gh)+'-common-basis.json')).write_text(json.dumps({'schema':'sorted even/odd jets; jet=[species, component tuple, sorted derivative tuple]; rational coefficient','basis_polynomials':out,'exact_basis_rank':M.rank(),'component_keys':len(keys)},indent=2)+'\n',encoding='utf8')
  print('PASS scalar',degree,'ghost',gh,'rank',M.rank(),flush=True)
