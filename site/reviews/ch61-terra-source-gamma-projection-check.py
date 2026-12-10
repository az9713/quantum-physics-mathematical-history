# Independent source-projection verification from exported component polynomials.
from pathlib import Path
import json,hashlib
import sympy as S
bp=Path('book/research/ch61-antifield-basis-luna-certificate.json');sp=Path('book/research/ch61-antifield-s-map-luna-certificate.json');b=json.loads(bp.read_text(encoding='utf8'));x=json.loads(sp.read_text(encoding='utf8'));lam,v=S.symbols('lambda v')
def key(t):
 def jets(z):return tuple((s,tuple(c),tuple(d)) for s,c,d in z)
 return jets(t['even_jets']),jets(t['odd_jets'])
def source_term(t):return any(j[0] in ('KW','Kphi','L') for j in key(t)[0]+key(t)[1])
def poly(terms):return {key(t):S.sympify(t['coefficient'].replace('lambda','lam'),locals={'lam':lam,'v':v}) for t in terms if source_term(t)}
for gh in (-1,0,1):
 basis=[poly(col) for rec in b['density_blocks'] if rec['block'][0]==gh+1 for col in rec['basis']];imgs=[poly(col) for col in x['s_images'][str(gh)]]
 keys=sorted(set().union(*(set(q) for q in basis+imgs)));idx={k:i for i,k in enumerate(keys)};T=S.zeros(len(keys),len(basis));B=S.zeros(len(keys),len(imgs))
 for j,q in enumerate(basis):
  for k,z in q.items():T[idx[k],j]=z
 for j,q in enumerate(imgs):
  for k,z in q.items():B[idx[k],j]=z
 assert T.rank()==len(basis);C=(T.T*T).inv()*T.T*B;assert T*C==B
 recorded=S.Matrix(x['s_maps_source_component_coordinates'][str(gh)]['matrix']);assert C==recorded
 print('PASS gh',gh,'source s image coordinates',C.shape,flush=True)
out={'source_basis_certificate_sha256':hashlib.sha256(bp.read_bytes()).hexdigest(),'source_s_certificate_sha256':hashlib.sha256(sp.read_bytes()).hexdigest(),'source_gh_minus1_0_1_projection_verified':True,'scope':'source-containing component image coordinates only; source-free EOM and total quotient handled separately'}
Path('book/reviews/ch61-terra-source-gamma-projection-certificate.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf8')
