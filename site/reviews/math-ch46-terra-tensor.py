import numpy as np
from scipy.integrate import quad_vec,quad
from scipy.special import roots_chebyu
from math import pi
u,w=roots_chebyu(100);m=np.array([1,2,3],dtype=np.longdouble); c=np.array([1,-1.6,.6],dtype=np.longdouble);q=np.longdouble(1);u=u.astype(np.longdouble);w=w.astype(np.longdouble)
def evalr(r):
 r=np.longdouble(r); denom=(r*r+m[:,None]**2)*(r*r+2*r*q*u+q*q+m[:,None]**2)
 base=r*r+r*q*u+m[:,None]**2
 np_=4*(base-2*r*r*(1-u*u)/3);nz=4*(base-2*r*r*u*u-2*r*q*u)
 parallel=np.sum(w*np.sum(c[:,None]*nz/denom,axis=0));perp=np.sum(w*np.sum(c[:,None]*np_/denom,axis=0))
 return np.array([parallel,perp],float)*(2/pi)/(8*pi*pi)*float(r**3)
for R in [10,30,100]:
 v,err=quad_vec(evalr,0,R,epsabs=3e-11,epsrel=3e-10)
 print('cutoff, parallel, transverse, quaderr',R,*v,err)
f=lambda x:x*(1-x)*(-sum(float(ci)*np.log(float(mi**2+x*(1-x))) for ci,mi in zip(c,m)))
print('transverse expected (Euclidean numerator)',-8/(16*pi*pi)*quad(f,0,1,epsabs=1e-13)[0])

