import numpy as np
eta=np.diag([1.,-1.,-1.,-1.]); mass=1.; k=0.7; E=np.sqrt(mass*mass+k*k)
p=np.array([E,0.,0.,k]); eps=np.array([[0.,1.,0.,0.],[0.,0.,1.,0.],[k/mass,0.,0.,E/mass]])
actual=sum(np.outer(e,e) for e in eps);target=-eta+np.outer(p,p)/(mass*mass)
err=np.max(np.abs(actual-target));print('polarization completeness max abs error:',err);assert err<1e-12
lam=0.3;v=1.7; M2=2*lam*v*v
amp=-6*lam-36*lam**2*v**2*(1/(3*M2)-2/M2)
print('hh threshold amplitude / lambda:',amp/lam);assert abs(amp/lam-24)<1e-12
x=.1;g=.2;M=3.;m=M*np.sqrt(x)
raw=4*g*g*m*m*(2+(M*M-2*m*m)**2/(4*m**4));reduced=g*g*M**4/m**2*(1-4*x+12*x*x)
print('decay spin sum relative error:',abs(raw-reduced)/reduced);assert np.isclose(raw,reduced,rtol=1e-13)
