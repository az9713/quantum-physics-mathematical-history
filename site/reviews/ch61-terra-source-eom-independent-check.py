# Compare independent closed-form Euler equations against Luna component implementation.
import runpy,hashlib,json
from pathlib import Path
from itertools import product
import sympy as S
p=Path('book/research/ch61-antifield-s-map-luna.py');m=runpy.run_path(str(p));v=m['var'];add=m['addp'];mul=m['mul'];d=m['dmu'];J=m['J'];eps=S.LeviCivita;lam=m['lam'];v0=m['v']
F={};D={}
for a,mu,nu in product(range(3),range(4),range(4)):
 q=add(d(v('W',(a,nu)),mu),d(v('W',(a,mu)),nu),-1)
 for b,c in product(range(3),repeat=2):
  if eps(a,b,c):q=add(q,mul(v('W',(b,mu)),v('W',(c,nu))),eps(a,b,c))
 F[a,mu,nu]=q
for mu,i in product(range(4),repeat=2):
 q=d(v('phi',(i,)),mu)
 for a,j in product(range(3),range(4)):
  if J[a][i,j]:q=add(q,mul(v('W',(a,mu)),v('phi',(j,))),J[a][i,j])
 D[mu,i]=q
count=0
for a,nu in product(range(3),range(4)):
 q={}
 for mu in range(4):
  q=add(q,d(F[a,mu,nu],mu))
  for b,c in product(range(3),repeat=2):
   if eps(a,b,c):q=add(q,mul(v('W',(b,mu)),F[c,mu,nu]),eps(a,b,c))
  if mu==nu:
   for i,j in product(range(4),repeat=2):
    if J[a][i,j]:q=add(q,mul(D[mu,i],v('phi',(j,))),J[a][i,j])
 assert m['trim'](add(q,m['EW'][a,nu],-1))=={},('W',a,nu)
 count+=1
rho={}
for j in range(4):rho=add(rho,mul(v('phi',(j,)),v('phi',(j,))))
rho=add(rho,m['one'](),-v0**2)
for i in range(4):
 q={}
 for mu in range(4):
  q=add(q,d(D[mu,i],mu),-1)
  for a,j in product(range(3),range(4)):
   if J[a][i,j]:q=add(q,mul(v('W',(a,mu)),D[mu,j]),-J[a][i,j])
 q=add(q,mul(rho,v('phi',(i,))),-lam)
 assert m['trim'](add(q,m['Ephi'][i],-1))=={},('phi',i)
 count+=1
out={'source_script_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'closed_form_equations_checked':count,'equations':'E_W=D_mu F_mu,nu +(D_nu phi)^T J_a phi; E_phi=−D_mu D_mu phi−lambda(phi²−v²)phi','cohomology_claim':False}
Path('book/reviews/ch61-terra-source-eom-independent-certificate.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf8')
print('PASS independent closed-form EOM comparison',count,'components')
