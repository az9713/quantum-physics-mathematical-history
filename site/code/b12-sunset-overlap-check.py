"""Check the candidate overlapping-sunset simplex formula for m²=p²=1."""
import math
from scipy.integrate import dblquad
m2=p2=1.0
def integrand(y,x):
    z=1-x-y
    u=x*y+y*z+x*z
    if u<=0: return 0.0
    a=p2*x*y*z/u
    t=a/m2
    h=m2*(t*t/2-t**3/6+t**4/12-t**5/20) if t<1e-4 else (m2+a)*math.log1p(t)-a
    return h/u**2
value,error=dblquad(integrand,0,1,lambda x:0,lambda x:1-x,epsabs=1e-11,epsrel=1e-10)
result=value/(4*math.pi)**4
bound=p2**2/(2*(4*math.pi)**4*m2)
assert 0<=result<=bound
print('m²=p²=1; simplex integral=',format(result,'.14g'),' quadrature error estimate=',format(error/(4*math.pi)**4,'.3g'),' bound=',format(bound,'.14g'))
