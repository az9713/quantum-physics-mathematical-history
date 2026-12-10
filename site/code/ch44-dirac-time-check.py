import numpy as np
from scipy.integrate import quad
# Units hbar=1, Em/Ek/En nondegenerate, v_fn*v_ni=1.
def Aanalytic(Em,Ek,En,t):
 def F(d):return (1-np.exp(1j*d*t))/d
 return (-F(Em-Ek)+F(Em-En))/(En-Ek)
def Anumerical(Em,Ek,En,t):
 def f(s):
  z=complex(quad(lambda u: np.cos((En-Ek)*u),0,s,epsabs=1e-12)[0],quad(lambda u: np.sin((En-Ek)*u),0,s,epsabs=1e-12)[0]);return -np.exp(1j*(Em-En)*s)*z
 return complex(quad(lambda s:f(s).real,0,t,epsabs=1e-12)[0],quad(lambda s:f(s).imag,0,t,epsabs=1e-12)[0])
errs=[]
for Em,Ek,En,t in [(2.,0.,.7,1.3),(-.4,.2,2.4,3.),(1.,-.5,.2,.1),(1.00001,1.,2.,2.)]:
 exact=Aanalytic(Em,Ek,En,t);num=Anumerical(Em,Ek,En,t);errs.append(abs(exact-num));print(Em,Ek,En,t,'analytic',exact,'quadrature',num,'abs error',errs[-1])
print('maximum',max(errs));assert max(errs)<1e-10
