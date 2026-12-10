"""Independent symbolic/numerical checks; read-only against C04 artifacts."""
from pathlib import Path
import json
import sympy as s
import mpmath as mp

mp.mp.dps=60
root=Path(__file__).resolve().parents[1]
nu,alpha,G0,Delta,kt,w=s.symbols('nu alpha G0 Delta kt w',positive=True)
rho=G0*nu**3/(s.exp(alpha*nu)-1)
spectral=s.simplify(rho-nu*s.diff(rho,nu)/3-rho*alpha*nu/(3*(1-s.exp(-alpha*nu))))
assert spectral==0
q,u,d,p0,time=s.symbols('q u d p0 time',positive=True)
qs=u/(u+d)
qt=qs+(p0-qs)*s.exp(-(u+d)*time)
assert s.simplify(s.diff(qt,time)-(u-(u+d)*qt))==0
# Drifted Gaussian satisfies the actual forward OU equation.
p,gamma,dp,t=s.symbols('p gamma dp t',positive=True)
var=dp/gamma*(1-s.exp(-2*gamma*t))
f=s.exp(-(p-p0*s.exp(-gamma*t))**2/(2*var))/s.sqrt(2*s.pi*var)
assert s.simplify((s.diff(f,t)-gamma*s.diff(p*f,p)-dp*s.diff(f,p,2))/f)==0
m1,m2,c=s.symbols('m1 m2 c',positive=True)
em=(m2*m2-m1*m1)*c*c/(2*m2)
ab=(m2*m2-m1*m1)*c*c/(2*m1)
assert s.factor((m2*c*c-em)**2-m1*m1*c**4-em**2)==0
assert s.factor(m1*m1*c**4+2*m1*c*c*ab-m2*m2*c**4)==0
# Explicit Lorentz infinitesimal F transform: matrix coefficient, independent of prose.
b=s.symbols('b')
ex,ey,ez,bx,by,bz=s.symbols('ex ey ez bx by bz')
F=s.Matrix([[0,-ex/c,-ey/c,-ez/c],[ex/c,0,-bz,by],[ey/c,bz,0,-bx],[ez/c,-by,bx,0]])
K=s.Matrix([[0,-1,0,0],[-1,0,0,0],[0,0,0,0],[0,0,0,0]])
first=K*F+F*K.T
assert s.simplify(-c*first[0,2]+c*bz)==0
assert s.simplify(-c*first[0,3]-c*by)==0
assert s.simplify(first[1,2]-ey/c)==0  # B'_z = B_z - v E_y/c²
data=json.loads((root/'code/ch04-results.json').read_text(encoding='utf-8'))
nbar=1/mp.expm1(1); upper=3/(mp.e+3); lower=1-upper
expected={'nbar':nbar,'up_rate_over_A':3*nbar,'down_rate_over_A':1+nbar,
 'relaxation_rate_over_A':1+4*nbar,'stationary_upper_fraction':upper,
 'stationary_upper_per_substate':upper/3,'stationary_lower_per_substate':lower}
for key,value in expected.items():assert abs(mp.mpf(data[key])-value)<mp.mpf('1e-14'),key
kl=lambda z:z*mp.log(z/upper)+(1-z)*mp.log((1-z)/lower)
for initial,row in data['histories'].items():
    z=mp.mpf(initial)
    expvalues={'q_at_tau1':upper+(z-upper)/mp.e,'D_initial':kl(z),
               'D_tau6':kl(upper+(z-upper)*mp.exp(-6))}
    for key,value in expvalues.items():assert abs(value-mp.mpf(row[key]))<mp.mpf('1e-14'),key
for row in data['recoil_thermal_comparison']:
    xx=mp.mpf(str(row['x']));e=mp.exp(-xx)
    for key,value in [('stimulated_fraction_of_downward_events',e),('spontaneous_fraction',1-e),('zero_spontaneous_recoil_temperature_ratio',(1+e)/2)]:
        assert abs(value-mp.mpf(row[key]))<mp.mpf('1e-14')
for row in data['exact_kinematic_recoil']:
    delta=mp.mpf(str(row['gap_over_upper_rest_energy']))
    assert abs(1-delta/2-mp.mpf(row['emission_energy_over_gap']))<mp.mpf('1e-14')
    assert abs(1+delta/(2*(1-delta))-mp.mpf(row['absorption_energy_over_gap']))<mp.mpf('1e-14')
print('PASS: spectral drag derivative, two-state ODE, full OU kernel PDE, exact emission/absorption mass shells, infinitesimal field tensor transform (symbolic).')
print('PASS: all 7 primary rate/population outputs, 6 history outputs, 12 thermal-recoil outputs and 6 exact-recoil outputs independently at 60 digits.')
