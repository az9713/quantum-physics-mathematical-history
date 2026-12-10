import numpy as np, json, platform
from scipy.integrate import solve_ivp
import scipy
N=31;L=32;K=1.; alpha=.25; tmax=200.;j=np.arange(1,L);q0=3*np.sin(np.pi*j/L);p0=np.zeros(N)
def force(q):
 r=np.diff(np.r_[0,q,0]);s=K*r+alpha*r*r;return s[1:]-s[:-1]
def rhs(t,y):return np.r_[y[N:],force(y[:N])]
def verlet(dt):
 q=q0.copy();p=p0.copy()
 for _ in range(round(tmax/dt)):
  p+=.5*dt*force(q);q+=dt*p;p+=.5*dt*force(q)
 return np.r_[q,p]
ref=solve_ivp(rhs,(0,tmax),np.r_[q0,p0],method='DOP853',rtol=2e-12,atol=2e-14)
assert ref.success
vals=[verlet(h) for h in (.05,.025,.0125)];differences=[float(np.linalg.norm(v-ref.y[:,-1])) for v in vals]
print(json.dumps({'python':platform.python_version(),'numpy':np.__version__,'scipy':scipy.__version__,'model':'N=31, q_j=3sin(pi j/32), p=0, m=k=1, alpha=.25','time':tmax,'ref':'DOP853 rtol=2e-12 atol=2e-14; numerical reference not rigorous enclosure','ref_rhs_calls':ref.nfev,'dt':[.05,.025,.0125],'state_l2_differences_vs_ref':differences,'consecutive_error_ratios':[differences[0]/differences[1],differences[1]/differences[2]]},indent=2))
