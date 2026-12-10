"""Independent scalar checks for the stated C39 figure models."""
import json, math
from scipy.integrate import quad
from scipy.special import gammainc

chi=1.45
a=1-math.tan(chi)/chi
re=1-1/(a*chi**2)-1/(3*a*a)
out={'well':{'a_over_R':a,'effective_range_over_R':re},'oscillator':[]}
for x in (0.3,1.5,2.8,4.0):
    total=0.0
    for n in range(math.ceil(x)):
        k=math.sqrt(1-n/x)
        angular=quad(lambda mu: k*math.exp(-(2*x-n-2*math.sqrt(x*(x-n))*mu))*(2*x-n-2*math.sqrt(x*(x-n))*mu)**n/math.factorial(n),-1,1,epsabs=1e-12)[0]/2
        lo=(math.sqrt(x)-math.sqrt(x-n))**2
        hi=(math.sqrt(x)+math.sqrt(x-n))**2
        closed=(gammainc(n+1,hi)-gammainc(n+1,lo))/(4*x)
        # Both are in units 4*pi*b^2: angular integration yields /2,
        # while the incomplete-gamma expression carries /4x.
        assert abs(angular-closed)<1e-12,(x,n,angular,closed)
        total+=angular
    out['oscillator'].append({'x':x,'sum_over_4pi_b2':total})
out['moderation']={'mean_first_crossing_u10':11,'fixed_10_mean':10,'fixed_10_variance':10}
print(json.dumps(out,indent=2))
