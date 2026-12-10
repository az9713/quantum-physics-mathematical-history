from math import pi, exp
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import exp1
import json
Lambda=1.0
gc=4*pi*pi/Lambda**2
g=2*gc
def i1(m):
 if m==0:return Lambda**2/(16*pi*pi)
 a=m*m/Lambda**2
 return (Lambda**2*exp(-a)-m*m*exp1(a))/(16*pi*pi)
def i2(m):return exp1(m*m/Lambda**2)/(16*pi*pi)
m=brentq(lambda x:4*i1(x)-1/g,1e-12,3*Lambda)
curvature=8*m*m*i2(m)
I1quad=quad(lambda s:exp(-s*m*m)/s**2,1/Lambda**2,float('inf'),epsabs=1e-12)[0]/(16*pi*pi)
I2quad=quad(lambda s:exp(-s*m*m)/s,1/Lambda**2,float('inf'),epsabs=1e-12)[0]/(16*pi*pi)
assert abs(i1(m)-I1quad)<1e-12 and abs(i2(m)-I2quad)<1e-12
assert abs(1/g-4*i1(m))<1e-12 and curvature>0
print(json.dumps({'Lambda':Lambda,'g_critical':gc,'g':g,'gap_M':m,'radial_curvature_per_flavor':curvature,'gap_residual':1/g-4*i1(m),'quadrature_checked':True,'scope':'regulated constant-field leading-N effective potential, not gauge-complete'},indent=2))
