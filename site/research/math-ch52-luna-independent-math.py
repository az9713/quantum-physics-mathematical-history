from math import pi, sqrt, asinh, sinh
from scipy.integrate import quad
from scipy.optimize import brentq
pairs=[(0.7,0.3),(1.3,0.8),(3.1,2.7)]
print('frequency integral: integrate p4 over R with dp4/(2pi)')
for E,O in pairs:
 f=lambda x:4*(x*(x+O)+E*E)/((x*x+E*E)*((x+O)**2+E*E))/(2*pi)
 val,err=quad(f,-float('inf'),float('inf'),epsabs=1e-12,epsrel=1e-12)
 exact=8*E/(O*O+4*E*E)
 print(f'E={E} Omega={O} numeric={val:.15g} exact={exact:.15g} absdiff={abs(val-exact):.3g} quaderr={err:.2g}')
 assert abs(val-exact)<1e-11
print('scalar-minus-pseudoscalar bubble magnitude')
for M,p,O in [(0.4,0.9,0.7),(0.7,1.2,0.8),(1.3,0.4,2.0)]:
 E=sqrt(p*p+M*M)
 f=lambda x:8*M*M/((x*x+E*E)*((x+O)**2+E*E))/(2*pi)
 val,err=quad(f,-float('inf'),float('inf'),epsabs=1e-12,epsrel=1e-12)
 exact=8*M*M/(E*(O*O+4*E*E))
 print(f'M={M} p={p} Omega={O} numeric={val:.15g} exact={exact:.15g} absdiff={abs(val-exact):.3g}')
 assert abs(val-exact)<1e-11
print('NJL cutoff gap integral')
for Lam,M in [(2.,.2),(2.,1.),(3.,1.7)]:
 direct=quad(lambda p:p*p/sqrt(p*p+M*M),0,Lam,epsabs=1e-13)[0]/(2*pi*pi)
 closed=(Lam*sqrt(Lam*Lam+M*M)-M*M*asinh(Lam/M))/(4*pi*pi)
 print(f'Lambda={Lam} M={M} direct={direct:.15g} closed={closed:.15g} absdiff={abs(direct-closed):.3g}')
 assert abs(direct-closed)<1e-12
print('BCS constant DOS')
for x in [.2,.5,1.]:
 d=1/sinh(1/x)
 assert abs(x*asinh(1/d)-1)<1e-12
 print(f'gnu={x} Delta/omega={d:.12g} gap_residual={x*asinh(1/d)-1:.3g}')
print('NJL mass equation')
def rhs(m):return 1.0 if m==0 else sqrt(1+m*m)-m*m*asinh(1/m)
for ratio in [1.1,2.,3.]:
 m=brentq(lambda z:rhs(z)-1/ratio,1e-12,10,xtol=1e-13)
 print(f'lambda/lambda_c={ratio} M/Lambda={m:.12g} residual={rhs(m)-1/ratio:.3g}')
 assert abs(rhs(m)-1/ratio)<1e-12
