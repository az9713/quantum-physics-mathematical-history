"""Symbolic two-state linear-response and ultraviolet coefficient check.

The conclusion is conditional on the source box/current identifications
documented in research/ch43-source-eq58-coupling-audit.md.
"""
import json,sympy as s
e,V,Ek,El,phi,hbar,c,zeta,k=s.symbols('e V E_k E_l phi hbar c zeta k',positive=True,real=True)
d=(Ek-El)/s.sqrt(Ek*El)
rho_pair=d/(2*V)
H_pair=e*phi*d/2
mix=-H_pair/(Ek+El)
response=s.simplify(2*rho_pair*mix)
target=-e*phi*(Ek-El)**2/(2*V*Ek*El*(Ek+El))
assert s.simplify(response-target)==0
u=s.symbols('u',real=True)
leading=zeta**2*u**2/(2*hbar*c*k**3)
ang=s.integrate(leading*2*s.pi,(u,-1,1))
density=s.simplify(V/(2*s.pi)**3*k**2*ang)
assert s.simplify(density-V*zeta**2/(12*s.pi**2*hbar*c*k))==0
out={'response':str(response),'angular_integral':str(ang),'box_radial_coefficient':str(density),'rho_zeta_log_coefficient':str(s.simplify(-e*phi/(2*V)*density*k)),'scope':'conditional finite-box pair response; no source intent or correction claim'}
open('book/research/ch43-source-static-response-results.json','w',encoding='utf-8').write(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
