import math,json
import numpy as np
from scipy.integrate import quad
from scipy.special import ive
results=[]
for b in (.1,1.,10.,100.):
 d=quad(lambda t:math.exp(b*(math.cos(t)-1)),-math.pi,math.pi,epsabs=1e-12)[0]
 n=quad(lambda t:math.cos(t)*math.exp(b*(math.cos(t)-1)),-math.pi,math.pi,epsabs=1e-12)[0]
 x=n/d; y=float(ive(1,b)/ive(0,b)); assert abs(x-y)<1e-11
 results.append({'beta':b,'integral_ratio':x,'scipy_ratio':y,'beta_times_one_minus_ratio':b*(1-y)})
for E_s in (0.,2.,4.):
 m=np.array([[E_s,.15],[.15,2.]])
 expected=np.array([(E_s+2)/2-math.sqrt(((E_s-2)/2)**2+.15**2),(E_s+2)/2+math.sqrt(((E_s-2)/2)**2+.15**2)])
 assert np.allclose(np.linalg.eigvalsh(m),expected)
out={'numeric_integral_tests':results,'two_state_eigenvalue_tests':'pass','status':'numerical support only, not proof'}
open('book/research/ch64-numerical-checks.json','w').write(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
