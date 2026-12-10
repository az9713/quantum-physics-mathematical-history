# Independent component verification of Luna source-current divergence matrices.
import json
from pathlib import Path
from collections import defaultdict
import sympy as S,hashlib
p=Path('book/research/ch61-antifield-basis-luna-certificate.json');x=json.loads(p.read_text(encoding='utf8'))
def key(t):
 def jets(a):return tuple((s,tuple(c),tuple(d)) for s,c,d in a)
 return jets(t['even_jets']),jets(t['odd_jets'])
def add(poly,k,v):poly[k]+=S.Rational(v)
def clean(p):return {k:v for k,v in p.items() if v}
def deriv(t):
 mu=t['free_lorentz_index'];even,odd=key(t);co=S.Rational(t['coefficient']);out=defaultdict(lambda:S.S.Zero)
 for i,(s,c,d) in enumerate(even):
  a=list(even);a[i]=(s,c,tuple(sorted(d+(mu,))));out[(tuple(sorted(a)),odd)]+=co
 for i,(s,c,d) in enumerate(odd):
  a=list(odd);a[i]=(s,c,tuple(sorted(d+(mu,))));inv=sum(a[q]>a[r] for q in range(len(a)) for r in range(q+1,len(a)))
  if len(set(a))==len(a):out[(even,tuple(sorted(a)))]+=co*(-1)**inv
 return out
for rec in x['current_divergence_maps']:
 gh=rec['ghost_number'];dens=[p for b in x['density_blocks'] if b['block'][0]==gh for p in b['basis']];curr=[p for b in x['current_blocks'] if b['block'][0]==gh for p in b['basis']];M=rec['divergence_matrix'];assert len(curr)==rec['current_count'] and len(dens)==rec['density_target_count']
 for j,c in enumerate(curr):
  left=defaultdict(lambda:S.S.Zero);right=defaultdict(lambda:S.S.Zero)
  for t in c:
   for k,v in deriv(t).items():left[k]+=v
  for i,p0 in enumerate(dens):
   for t in p0:add(right,key(t),S.Rational(M[i][j])*S.Rational(t['coefficient']))
  assert clean(left)==clean(right),(gh,j)
 print('PASS gh',gh,'currents',len(curr),'direct divergence equals certified coordinates')
out={'source_certificate_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'direct_current_divergence_equality':True,'scope':'source currents gh0,1,2; no s-map or full cohomology assertion'}
Path('book/reviews/ch61-terra-source-divergence-certificate.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf8')
