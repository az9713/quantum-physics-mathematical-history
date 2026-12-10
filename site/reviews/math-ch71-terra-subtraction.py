import numpy as np
from scipy.integrate import quad
from math import sqrt,pi,log
p=m=1.
def angular(k):
 a=k*k+m*m
 return quad(lambda u:sqrt(max(0,1-u*u))*(1/(a*(a+p*p+2*k*p*u))-1/a**2),-1,1,epsabs=1e-11)[0]
value=quad(lambda t:(t/(1-t))**3*angular(t/(1-t))/(1-t)**2,0,1,epsabs=1e-8,limit=150)[0]/(4*pi**3)
expected=-quad(lambda x:log(1+x*(1-x)*p*p/m**2),0,1)[0]/(16*pi*pi)
print('direct=',value,'formula=',expected,'absolute error=',abs(value-expected))
