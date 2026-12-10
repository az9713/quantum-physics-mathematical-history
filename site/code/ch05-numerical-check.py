from pathlib import Path
import json
import math

ROOT=Path(__file__).resolve().parents[1]
rates=[math.log(2)/4,math.log(2),0.0]
branches=[.8,1.0]


def rhs(y):
    return [-rates[0]*y[0], branches[0]*rates[0]*y[0]-rates[1]*y[1],
            branches[1]*rates[1]*y[1]-rates[2]*y[2]]


def integrate(steps):
    y=[1.,0.,0.]
    h=8/steps
    for _ in range(steps):
        a=rhs(y)
        b=rhs([v+h*w/2 for v,w in zip(y,a)])
        c=rhs([v+h*w/2 for v,w in zip(y,b)])
        d=rhs([v+h*w for v,w in zip(y,c)])
        y=[v+h*(aa+2*bb+2*cc+dd)/6 for v,aa,bb,cc,dd in zip(y,a,b,c,d)]
    return y


def formula(j,t):
    prefactor=math.prod(branches[k]*rates[k] for k in range(j-1))
    value=sum(math.exp(-rates[i]*t)/math.prod(rates[k]-rates[i]
              for k in range(j) if k!=i) for i in range(j))
    return prefactor*value


exact=[formula(j,8) for j in [1,2,3]]
fine=integrate(2000)
coarse=integrate(1000)
ode_error=max(abs(a-b) for a,b in zip(exact,fine))
assert ode_error<1e-12
n=10000
lower=math.pi/4
step=(math.pi-lower)/n


def angular_integrand(theta):
    return 2*math.pi*math.sin(theta)*.25/math.sin(theta/2)**4


integral=angular_integrand(lower)+angular_integrand(math.pi)
integral+=sum((4 if i%2 else 2)*angular_integrand(lower+i*step) for i in range(1,n))
integral*=step/3
area=math.pi/math.tan(lower/2)**2
integral_error=abs(integral/area-1)
assert integral_error<1e-11
orbit_residuals=[]


def u(phi):
    return (math.sqrt(5)*math.cos(phi)-1)/4


for phi in [-.9,-.5,0,.5,.9]:
    h=.001
    d2=(-u(phi+2*h)+16*u(phi+h)-30*u(phi)+16*u(phi-h)-u(phi-2*h))/(12*h*h)
    orbit_residuals.append(abs(d2+u(phi)+.25))
assert max(orbit_residuals)<1e-8
frame_errors=[]
for ratio in [.02,.5,2]:
    for theta in [.2,1.,2.,2.8]:
        h=1e-5
        direction=lambda t:math.atan2(math.sin(t),ratio+math.cos(t))
        numerical=(direction(theta+h)-direction(theta-h))/(2*h)
        predicted=(1+ratio*math.cos(theta))/(1+2*ratio*math.cos(theta)+ratio*ratio)
        frame_errors.append(abs(numerical-predicted))
assert max(frame_errors)<1e-8
report={"three_member_decay_at8days":{"analytic":exact,"RK4_1000":coarse,
       "RK4_2000":fine,"max_error":ode_error},
       "angular_integration":{"simpson_10000":integral,"impact_disk_area":area,
       "relative_error":integral_error},
       "Binet_fivepoint_max_residual":max(orbit_residuals),
       "lab_angle_finite_difference_max_error":max(frame_errors),
       "scope":"Numerical tests supplement written proofs; finite checks not universal certification"}
(ROOT/"research/ch05-numerical-validation.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
print(json.dumps(report,indent=2))
