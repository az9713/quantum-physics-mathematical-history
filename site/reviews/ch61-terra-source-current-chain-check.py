# Verify s d = d s on source-current basis by an independent graded Leibniz reconstruction.
from pathlib import Path
from collections import defaultdict
import runpy,json,hashlib
import sympy as S
r=Path('book/reviews');q=runpy.run_path(str(r/'ch61-terra-source-s-image-check.py'));b=q['b'];variation=q['variation'];key=q['key'];val=q['val'];sp=q['sp'];bp=q['bp']
def deriv(poly,mu):
 out=defaultdict(lambda:S.S.Zero)
 for (even,odd),co in poly.items():
  for i,(a,c,d) in enumerate(even):
   z=list(even);z[i]=(a,c,tuple(sorted(d+(mu,))));out[(tuple(sorted(z)),odd)]+=co
  for i,(a,c,d) in enumerate(odd):
   z=list(odd);z[i]=(a,c,tuple(sorted(d+(mu,))));inv=sum(z[j]>z[k] for j in range(len(z)) for k in range(j+1,len(z)))
   if len(set(z))==len(z):out[(even,tuple(sorted(z)))]+=co*(-1)**inv
 return {k:S.expand(v) for k,v in out.items() if S.expand(v)!=0}
def terms(poly):return [{'even_jets':[[s,list(c),list(d)] for s,c,d in k[0]],'odd_jets':[[s,list(c),list(d)] for s,c,d in k[1]],'coefficient':str(co)} for k,co in poly.items()]
count=0
for rec in b['current_blocks']:
 for col in rec['basis']:
  lhs=defaultdict(lambda:S.S.Zero);rhs=defaultdict(lambda:S.S.Zero)
  for t in col:
   mu=t['free_lorentz_index'];single={key(t):val(t)}
   for k,z in variation(terms(deriv(single,mu))).items():lhs[k]+=z
   for k,z in deriv(variation([t]),mu).items():rhs[k]+=z
  assert {k:S.expand(z) for k,z in lhs.items() if S.expand(z)}=={k:S.expand(z) for k,z in rhs.items() if S.expand(z)}
  count+=1
out={'source_basis_certificate_sha256':hashlib.sha256(bp.read_bytes()).hexdigest(),'source_s_certificate_sha256':hashlib.sha256(sp.read_bytes()).hexdigest(),'current_columns_checked':count,'s_d_chain_identity':True,'scope':'source-bearing currents only; no full relative cohomology verdict'}
Path('book/reviews/ch61-terra-source-current-chain-certificate.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf8')
print('PASS source s-d commutation on',count,'current basis columns')
