"""Independent quadrature checks for the Bose hydrogen supplement."""
import json,mpmath as m
m.mp.dps=45
rows=[]
for n in (1,2,3,4):
 for l in range(n):
  j=n-l-1;a=m.mpf(1)/n
  norm2=2**(4*l+5)*a**(2*l+5)*m.factorial(j)*n*m.factorial(l)**2/(m.pi*m.factorial(n+l))
  def f(k):
   t=(a*a-k*k)/(a*a+k*k)
   return norm2*k**(2*l+2)*m.gegenbauer(j,l+1,t)**2/(k*k+a*a)**(2*l+4)
  val=m.quad(f,[0,a,1,m.inf])
  assert abs(val-1)<m.mpf('1e-35')
  rows.append({'N':n,'l':l,'norm':str(val)})
conv=[]
for k in (m.mpf('.2'),m.mpf('1'),m.mpf('3')):
 def integrand(q):return 2*m.pi/(k)*q/(1+q*q)**2*m.log((k+q)/abs(k-q))
 integral=m.quad(integrand,[0,k,m.inf]); lhs=1/(1+k*k);rhs=integral/m.pi**2
 assert abs(lhs-rhs)<m.mpf('1e-35')
 conv.append({'k':str(k),'lhs':str(lhs),'rhs':str(rhs)})
out={'radial_norms':rows,'ground_state_convolution':conv,'precision_digits':45}
open('book/research/ch15-s01-check-results.json','w',encoding='utf-8').write(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
