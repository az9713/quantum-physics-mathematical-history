import json, math, platform
import numpy as np
from scipy.integrate import quad
from scipy.special import gamma

out={'python':platform.python_version(),'numpy':np.__version__,'checks':{}}
# A direct independently integrated square-well Bethe formula, including chi=pi.
rows=[]
for chi in [0.7, 1.4, 2.2, math.pi, 4.7]:
 a=1-math.tan(chi)/chi
 if abs(a)<1e-8 or abs(math.cos(chi))<1e-8: continue
 integral=2*quad(lambda r:(1-r/a)**2-(math.sin(chi*r)/(a*chi*math.cos(chi)))**2,0,1,epsabs=1e-12)[0]
 analytic=1-1/(a*chi**2)-1/(3*a*a)
 rows.append({'chi':chi,'a':a,'abs_error':abs(integral-analytic)})
out['checks']['square_well']=rows
# Discrete cubic coupling: direct contraction versus closed cosine selection rules.
err=0; count=0
for L in [3,4,5,8,13]:
 for k in range(1,L):
  for l in range(1,L):
   for n in range(1,L):
    ks=(k,l,n)
    direct=sum(math.prod(2*math.sqrt(2/L)*math.sin(math.pi*t/(2*L))*math.cos(math.pi*t*(j+.5)/L) for t in ks) for j in range(L))
    B=lambda x: 1 if x==0 else -1 if abs(x)==2*L else 0
    pred=4*math.sqrt(2/L)*math.prod(math.sin(math.pi*t/(2*L)) for t in ks)*(B(k+l+n)+B(k+l-n)+B(k-l+n)+B(-k+l+n))
    err=max(err,abs(direct-pred)); count+=1
out['checks']['mode_coupling']={'cases':count,'maximum_absolute_error':err}
# Numerical fixed-target invariant threshold and recoil energy consistency.
M=938.272; mp=139.570
thresholds=[]
for n in [1,2,3]:
 T=2*n*mp+n*n*mp*mp/(2*M)
 thresholds.append({'n':n,'T_MeV':T,'invariant_error_MeV2':abs((4*M*M+2*M*T)-(2*M+n*mp)**2)})
out['checks']['fixed_target']=thresholds
# Fermi reproduction discrepancy 20 vs 22.
out['checks']['fermi_h2_factorial_ratio']={'reduced':gamma(4.5)/gamma(1.5),'literal_unreduced':gamma(6)/gamma(3)}
print(json.dumps(out,indent=2))
