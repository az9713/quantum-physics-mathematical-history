# Common-key ghost-two currents, for mixed/source-extended relative assembly.
import runpy,json
from pathlib import Path
import sympy as S
r=Path('book/reviews');mixed=runpy.run_path(str(r/'ch61-terra-mixed-h1-check.py'));pure=runpy.run_path(str(r/'ch61-terra-puregauge-h1-check.py'))
for name,source in [('mixed-ghost2',mixed['currents2']),('puregauge-ghost2',pure['currents'])]:
 out=[]
 for poly in source:
  col=[]
  for key,co in sorted(poly.items()):
   if name=='mixed-ghost2':mu,even,odd=key
   else:
    mu,ghosts,ws=key;even=tuple(sorted(('W',(a,nu),der) for a,der,nu in ws));odd=tuple(sorted(('c',(a,),der) for a,der in ghosts))
   col.append({'free_lorentz_index':mu,'even_jets':[[s,list(c),list(d)] for s,c,d in even],'odd_jets':[[s,list(c),list(d)] for s,c,d in odd],'coefficient':str(co)})
  out.append(col)
 keys=sorted({json.dumps((t['free_lorentz_index'],t['even_jets'],t['odd_jets']),separators=(',',':')) for col in out for t in col});ix={k:i for i,k in enumerate(keys)};M=S.zeros(len(keys),len(out))
 for j,col in enumerate(out):
  for t in col:M[ix[json.dumps((t['free_lorentz_index'],t['even_jets'],t['odd_jets']),separators=(',',':'))],j]+=S.Rational(t['coefficient'])
 assert M.rank()==len(out)
 (r/('ch61-terra-'+name+'-common-currents.json')).write_text(json.dumps({'schema':'free_lorentz_index plus sorted even/odd jets; jet=[species, component tuple, sorted derivative tuple]; rational coefficient','basis_polynomials':out,'exact_basis_rank':M.rank(),'component_keys':len(keys)},indent=2)+'\n',encoding='utf8')
 print('PASS',name,'current rank',M.rank(),flush=True)
