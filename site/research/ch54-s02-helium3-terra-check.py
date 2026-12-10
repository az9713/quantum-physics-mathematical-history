from math import sqrt,pi,log,exp,atanh
from scipy.integrate import quad
v=quad(lambda u: 1.5*(1-u*u)*log(1.5*(1-u*u)) if u<1 else 0,0,1,epsabs=1e-12)[0]
a=log(1.5)+2*log(2)-5/3
assert abs(v-a)<1e-10
print('angular moment',v,'analytic',a,'energy ratio',exp(-a))
for x in (.1,.5,.9,1.1,2):
 lo=sqrt(1-x*x) if x<1 else 0
 value=quad(lambda u:x/sqrt(u*u+x*x-1),lo,1,epsabs=1e-10)[0]
 exact=x*atanh(x if x<1 else 1/x)
 assert abs(value-exact)<1e-7
 print('x',x,'quadrature',value,'exact',exact)
