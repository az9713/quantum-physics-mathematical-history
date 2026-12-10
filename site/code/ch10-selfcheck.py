from pathlib import Path
import itertools,math,json
from fractions import Fraction
import numpy as np
ROOT=Path(__file__).resolve().parents[1]
checks={}
for G in range(1,6):
    for N in range(0,7):
        lists=[v for v in itertools.product(range(N+1),repeat=G) if sum(v)==N]
        assert len(lists)==math.comb(N+G-1,G-1)
        weights=sum(math.factorial(N)//math.prod(math.factorial(x) for x in v) for v in lists)
        assert weights==G**N
checks["finite_counts"]="35 small exact cases, stars-and-bars and labeled multiplicities"
q=[Fraction(1),Fraction(1,2),Fraction(1,3)]
Z=[]
for N in range(6):
    Z.append(sum((math.prod(qj**nj for qj,nj in zip(q,v)) for v in itertools.product(range(N+1),repeat=3) if sum(v)==N),Fraction(0)))
    if N:
        assert N*Z[N]==sum(sum(x**ell for x in q)*Z[N-ell] for ell in range(1,N+1))
checks["canonical_recurrence"]="exact rational enumeration N=0..5, three modes"
# Fixed total number and excited grand conditioning, with zero mode excluded.
N=4
exq=[Fraction(1,2),Fraction(1,3)]
exc=[(i,j) for i in range(N+1) for j in range(N+1-i)]
w=[exq[0]**i*exq[1]**j for i,j in exc]
canon_Z=sum(w)
Pr=sum(w)*(1-exq[0])*(1-exq[1])
Xi=1/((1-exq[0])*(1-exq[1]))
assert Xi*Pr==canon_Z==Z[N]
checks["canonical_conditioning"]="exact rational identity, N=4"
for x in [.1,.5,.9]:
    n=np.arange(1200,dtype=float)
    w=(1-x)*x**n
    mu=np.sum(w*n)
    cen=n-mu
    var=np.sum(w*cen**2)
    fourth=np.sum(w*cen**4)
    f=x/(1-x)
    k4=f+7*f*f+12*f**3+6*f**4
    assert abs(var-f*(1+f))/max(1,var)<3e-14
    assert abs(fourth-(3*var*var+k4))/max(1,fourth)<3e-14
checks["geometric_cumulants"]="direct normalized sums at x=.1,.5,.9"
eps=np.array([0.,1.,2.4,5.])
target=8.
def fields(T):
    beta=1/T
    lo,hi=1e-10,20.
    for _ in range(75):
        alpha=(lo+hi)/2
        f=1/np.expm1(alpha+beta*eps)
        if f.sum()>target:lo=alpha
        else:hi=alpha
    alpha=(lo+hi)/2
    f=1/np.expm1(alpha+beta*eps)
    return f,float(eps@f)
T=1.3
f,energy=fields(T)
cov=f*(1+f)
A=float(eps**2@cov);B=float(eps@cov);C=float(cov.sum())
response=(A-B*B/C)/T**2
dt=1e-5
derivative=(fields(T+dt)[1]-fields(T-dt)[1])/(2*dt)
assert abs(response-derivative)<1e-9
checks["fixed_mean_heat_capacity"]={"covariance_formula":response,"centered_difference":derivative,"abs_difference":abs(response-derivative)}
# Discrete shell counts and summability constants used in the critical bounds.
for j in range(1,15):
    assert (2*j+1)**3-(2*j-1)**3==24*j*j+2<=26*j*j
assert sum(1/j**2 for j in range(1,100000))<2
checks["critical_shell_bounds"]="exact shell polynomials and sum below conservative bound"
result={"checks":checks,"status":"passed"}
(ROOT/"research/ch10-selfchecks.json").write_text(json.dumps(result,indent=2),encoding="utf8")
print(json.dumps(result,indent=2))
