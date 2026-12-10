# Independent graded-Leibniz reconstruction of every exported source s-image.
from pathlib import Path
from collections import defaultdict
import json,runpy,hashlib
import sympy as S
bp=Path('book/research/ch61-antifield-basis-luna-certificate.json');sp=Path('book/research/ch61-antifield-s-map-luna-certificate.json');code=Path('book/research/ch61-antifield-s-map-luna.py');b=json.loads(bp.read_text(encoding='utf8'));x=json.loads(sp.read_text(encoding='utf8'));m=runpy.run_path(str(code));J=m['J'];lam,v=S.symbols('lambda v')
def key(t):
 def jets(z):return tuple((a,tuple(c),tuple(d)) for a,c,d in z)
 return jets(t['even_jets']),jets(t['odd_jets'])
def val(t):return S.sympify(t['coefficient'].replace('lambda','lam'),locals={'lam':lam,'v':v})
def canon(e,o):
 if len(set(o))<len(o):return None,0
 sign=(-1)**sum(o[i]>o[j] for i in range(len(o)) for j in range(i+1,len(o)))
 return (tuple(sorted(e)),tuple(sorted(o))),sign
def variation(col):
 out=defaultdict(lambda:S.S.Zero)
 for term in col:
  even,odd=key(term);coef=val(term);factors=list(even)+list(odd)
  for i,(species,comp,der) in enumerate(factors):
   # Each even factor is left of every odd factor in the common normal order.
   sign=(-1)**max(0,i-len(even));rep=m['sbase'](species,comp)
   for mu in der:rep=m['dmu'](rep,mu)
   for (re,ro),z in rep.items():
    before=factors[:i];after=factors[i+1:];raw=before+list(re)+list(ro)+after
    ev=[a for a in raw if a[0] not in ('c','KW','Kphi')];od=[a for a in raw if a[0] in ('c','KW','Kphi')];k,sgn=canon(ev,od)
    if k is not None:out[k]+=coef*sign*z*sgn
 return {k:S.expand(z) for k,z in out.items() if S.expand(z)!=0}
count=0
for gh in (-1,0,1):
 src=[col for rec in b['density_blocks'] if rec['block'][0]==gh for col in rec['basis']];imgs=x['s_images'][str(gh)];assert len(src)==len(imgs)
 for j,col in enumerate(src):
  expected={key(t):val(t) for t in imgs[j]};assert variation(col)==expected,(gh,j);count+=1
 print('PASS gh',gh,'source images',len(src),flush=True)
out={'source_basis_certificate_sha256':hashlib.sha256(bp.read_bytes()).hexdigest(),'source_s_certificate_sha256':hashlib.sha256(sp.read_bytes()).hexdigest(),'source_s_script_sha256':hashlib.sha256(code.read_bytes()).hexdigest(),'columns_checked':count,'scope':'graded Leibniz reconstruction using observed generator variations; EOM independently checked separately; no full quotient claim'}
Path('book/reviews/ch61-terra-source-s-image-certificate.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf8')
