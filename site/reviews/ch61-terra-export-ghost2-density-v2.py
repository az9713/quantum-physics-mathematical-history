# Field-only gh2 density basis exports, kept separate from frozen package.
import runpy,json
from pathlib import Path
from itertools import combinations
import sympy as S
r=Path('book/reviews');module=runpy.run_path(str(r/'ch61-terra-twoghost-gauge-check.py'));_,pure=module['blocks'](4)
def output(name,columns):
 keys=sorted({json.dumps((t['even_jets'],t['odd_jets']),separators=(',',':')) for col in columns for t in col});ix={k:i for i,k in enumerate(keys)};M=S.zeros(len(keys),len(columns))
 for j,col in enumerate(columns):
  for t in col:M[ix[json.dumps((t['even_jets'],t['odd_jets']),separators=(',',':'))],j]+=S.Rational(t['coefficient'])
 assert M.rank()==len(columns)
 (r/('ch61-terra-'+name+'-ghost2-density-v2.json')).write_text(json.dumps({'scope':'field-only invariant density, no source or parameter factor','basis_polynomials':columns,'rank':M.rank(),'component_keys':len(keys)},indent=2)+'\n',encoding='utf8')
 print('PASS',name,'ghost2 rank',M.rank(),flush=True)
columns=[]
for poly in pure:
 col=[]
 for (ghosts,ws),co in sorted(poly.items()):
  even=sorted(('W',(a,nu),d) for a,d,nu in ws);odd=sorted(('c',(a,),d) for a,d in ghosts)
  col.append({'even_jets':[[s,list(c),list(d)] for s,c,d in even],'odd_jets':[[s,list(c),list(d)] for s,c,d in odd],'coefficient':str(co)})
 columns.append(col)
output('puregauge',columns)
def exponents(n,k=4):
 if k==1:yield (n,);return
 for i in range(n+1):
  for tail in exponents(n-i,k-1):yield (i,)+tail
for degree in (0,2,4):
 filename='ch61-terra-scalar4-ce-certificate.json' if degree==4 else 'ch61-terra-scalar-degree'+str(degree)+'-ce-certificate.json';x=json.loads((r/filename).read_text(encoding='utf8'));labels=[(e,g) for e in exponents(degree) for g in combinations(range(3),2)];basis=x['invariant_bases'][2];columns=[]
 for j in range(x['invariant_dimensions'][2]):
  col=[]
  for i,(e,g) in enumerate(labels):
   co=S.Rational(basis[i][j])
   if not co:continue
   even=[('phi',(a,),()) for a,q in enumerate(e) for _ in range(q)];odd=[('c',(a,),()) for a in g]
   col.append({'even_jets':[[s,list(c),list(d)] for s,c,d in even],'odd_jets':[[s,list(c),list(d)] for s,c,d in odd],'coefficient':str(co)})
  columns.append(col)
 output('scalar'+str(degree),columns)
