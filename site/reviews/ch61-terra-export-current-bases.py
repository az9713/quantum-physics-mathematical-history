# Common-key current bases, fixed free Lorentz index kept on every component term.
import runpy,json
from pathlib import Path
import sympy as S
r=Path('book/reviews');mixed=runpy.run_path(str(r/'ch61-terra-mixed-div1-check.py'));pure=runpy.run_path(str(r/'ch61-terra-puregauge-s-map-check.py'))
configs=[('mixed-ghost0',mixed['z']['currents']),('mixed-ghost1',mixed['currents']),('puregauge-ghost0',pure['j0']),('puregauge-ghost1',pure['j1'])]
for name,source in configs:
 out=[]
 for poly in source:
  col=[]
  for key,co in sorted(poly.items()):
   if name=='mixed-ghost0':mu,even=key;odd=()
   elif name=='mixed-ghost1':mu,even,odd=key
   elif name=='puregauge-ghost0':
    mu,ws=key;even=tuple(sorted(('W',(a,nu),der) for a,der,nu in ws));odd=()
   else:
    mu,g,ws=key;even=tuple(sorted(('W',(a,nu),der) for a,der,nu in ws));odd=(('c',(g[0],),g[1]),)
   col.append({'free_lorentz_index':mu,'even_jets':[[s,list(c),list(d)] for s,c,d in even],'odd_jets':[[s,list(c),list(d)] for s,c,d in odd],'coefficient':str(co)})
  out.append(col)
 keys=sorted({json.dumps((t['free_lorentz_index'],t['even_jets'],t['odd_jets']),separators=(',',':')) for col in out for t in col});ix={k:i for i,k in enumerate(keys)};M=S.zeros(len(keys),len(out))
 for j,col in enumerate(out):
  for t in col:M[ix[json.dumps((t['free_lorentz_index'],t['even_jets'],t['odd_jets']),separators=(',',':'))],j]+=S.Rational(t['coefficient'])
 assert M.rank()==len(out)
 (r/('ch61-terra-'+name+'-common-currents.json')).write_text(json.dumps({'schema':'free_lorentz_index plus sorted even/odd jets; jet=[species, component tuple, sorted derivative tuple]; rational coefficient','basis_polynomials':out,'exact_basis_rank':M.rank(),'component_keys':len(keys)},indent=2)+'\n',encoding='utf8')
 print('PASS',name,'current rank',M.rank(),flush=True)
