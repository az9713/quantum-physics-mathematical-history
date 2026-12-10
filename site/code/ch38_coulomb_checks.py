"""Independent numerical evaluations of the authored radial formulas, not a proof."""
from pathlib import Path
import json,mpmath as mp
ROOT=Path(__file__).resolve().parents[1]
mp.mp.dps=45
def radial(r,p,g,kappa,m=1):
 E=mp.sqrt(p*p+m*m);A=mp.sqrt(E+m);B=mp.sqrt(E-m)
 gamma=mp.sqrt(kappa*kappa-g*g);eta=g*E/p;zeta=g*m/p;c=-kappa+1j*zeta
 a=gamma-1j*eta;b=2*gamma+1
 Cabs=mp.sqrt((2*p)**(2*gamma)*mp.exp(mp.pi*eta)*abs(mp.gamma(gamma+1+1j*eta))**2/(4*mp.pi*E*mp.gamma(b)**2))
 C=Cabs*mp.exp(.5j*mp.arg(c/a))
 z=-2j*p*r;M=mp.hyp1f1(a,b,z);Mz=a/b*mp.hyp1f1(a+1,b+1,z)
 u=C*r**gamma*mp.exp(1j*p*r)*M
 v=C*r**gamma*mp.exp(1j*p*r)*(a*M+z*Mz)/c
 return A*(u+v),1j*B*(u-v),u,v
out=[]
for g in [mp.mpf(".1"),mp.mpf(".3"),mp.mpf(".6")]:
 for p in [mp.mpf(".3"),mp.mpf("1"),mp.mpf("3")]:
  E=mp.sqrt(1+p*p);gamma=mp.sqrt(1-g*g);eta=g*E/p;zeta=g/p
  r=mp.mpf(".01")
  ys=[radial(r,p,g,k) for k in [-1,1]]
  density=sum(abs(y[0])**2+abs(y[1])**2 for y in ys)/(2*mp.pi*r*r)
  Fexact=density/(p*p/mp.pi**2)
  F0=4*(2*p*r)**(2*(gamma-1))*mp.exp(mp.pi*eta)*abs(mp.gamma(gamma+1j*eta))**2/mp.gamma(2*gamma+1)**2
  a=gamma-1j*eta;b=2*gamma+1;K=max(1,abs(a)/b);x=p*r
  delta=(1+x)*(mp.exp(2*K*x)-1)+x+2*x/b*mp.exp(2*K*x)
  d=mp.sqrt(2*(1+zeta*zeta))*delta;bound=2*d+d*d
  err=abs(Fexact/F0-1);assert err<bound
  residual=mp.mpf("0")
  for kappa in [-1,1]:
   G,F,_,_=radial(r,p,g,kappa)
   dG=mp.diff(lambda x:radial(x,p,g,kappa)[0],r)
   dF=mp.diff(lambda x:radial(x,p,g,kappa)[1],r)
   residual=max(residual,abs(dG+kappa*G/r-(E+1+g/r)*F),abs(dF-kappa*F/r-(1-E-g/r)*G),abs(mp.im(G)),abs(mp.im(F)))
  assert residual<mp.mpf("1e-35")
  out.append(dict(g=float(g),p=float(p),R=float(r),ODE_residual=float(residual),exact_twochannel_factor=float(Fexact),leading_F0=float(F0),relative_error=float(err),bound=float(bound)))
# Check normalized outgoing amplitude against direct large-r Kummer evaluation.
amp=[]
for kappa in [-1,1]:
 p=mp.mpf("1.3");g=mp.mpf(".6");E=mp.sqrt(1+p*p);eta=g*E/p
 for r in [100,1000,10000]:
  u=radial(mp.mpf(r),p,g,kappa)[2]
  amp.append(dict(kappa=kappa,r=r,normalization_ratio=float(4*mp.pi*E*abs(u)**2)))
outdict=dict(precision_digits=mp.mp.dps,radial_tests=out,outgoing_checks=amp,scope="Author numerical checks; analytic derivations in chapter; no independent acceptance")
(ROOT/"research"/"ch38-coulomb-results.json").write_text(json.dumps(outdict,indent=2),encoding="utf-8")
print(json.dumps(outdict,indent=2))
