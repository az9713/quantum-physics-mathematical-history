# Translate pure-gauge exact invariant polynomial bases into the shared jet-key schema.
import runpy,json
from pathlib import Path
import sympy as S
r=Path('book/reviews');m=runpy.run_path(str(r/'ch61-terra-puregauge-s-map-check.py'))
for typ,source in [('ghost0',m['src']),('ghost1',m['tgt'])]:
 out=[]
 for poly in source:
  terms=[]
  for key,co in sorted(poly.items()):
   if typ=='ghost0':g=None;ws=key
   else:g,ws=key
   even=sorted([('W',(a,mu),der) for a,der,mu in ws]);odd=[] if g is None else [('c',(g[0],),g[1])]
   terms.append({'even_jets':[[s,list(c),list(d)] for s,c,d in even],'odd_jets':[[s,list(c),list(d)] for s,c,d in odd],'coefficient':str(co)})
  out.append(terms)
 keys=sorted({json.dumps((t['even_jets'],t['odd_jets']),separators=(',',':')) for col in out for t in col});ix={k:i for i,k in enumerate(keys)};M=S.zeros(len(keys),len(out))
 for j,col in enumerate(out):
  for t in col:M[ix[json.dumps((t['even_jets'],t['odd_jets']),separators=(',',':'))],j]+=S.Rational(t['coefficient'])
 assert M.rank()==len(out)
 (r/('ch61-terra-puregauge-'+typ+'-common-basis.json')).write_text(json.dumps({'schema':'sorted even/odd jets; jet=[species, component tuple, sorted derivative tuple]; rational coefficient','basis_polynomials':out,'exact_basis_rank':M.rank(),'component_keys':len(keys)},indent=2)+'\n',encoding='utf8')
 print('PASS pure-gauge',typ,'rank',M.rank(),'keys',len(keys),flush=True)
