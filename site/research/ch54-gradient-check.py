import numpy as np
from scipy.integrate import quad
D=1.;cut=200.
def pi(w,a):
 def f(x):
  xp,xm=x+a,x-a; ep=np.hypot(xp,D);em=np.hypot(xm,D); return (ep+em)/(2*((ep+em)**2-w*w))*(1+(xp*xm+D*D)/(ep*em))
 return quad(f,-cut,cut,epsabs=1e-10)[0]
b=pi(0,0)
for h in [.03,.015,.0075]:
 kw=(b-pi(h,0))/h**2;ka=(b-pi(0,h))/h**2
 print('step=',h,'omega coefficient=',kw,'a coefficient=',ka,'target approx=',-.25,1.)
assert abs(kw+.25)<1e-4 and abs(ka-1)<1e-4
