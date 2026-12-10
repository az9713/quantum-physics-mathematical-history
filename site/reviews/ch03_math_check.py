"""Independent symbolic/numerical checks; read-only against C03 artifacts."""
from pathlib import Path
import json
import sympy as s
import mpmath as mp

mp.mp.dps = 60
root = Path(__file__).resolve().parents[1]
r, a, velocity, viscosity, D, t, x = s.symbols("r a velocity viscosity D t x", positive=True)
A = 1 - 3*a/(2*r) + a**3/(2*r**3)
B = 1 - 3*a/(4*r) - a**3/(4*r**3)
assert s.simplify(s.diff(r*r*A, r) - 2*r*B) == 0
radial = s.diff(A,r,2) + 2*s.diff(A,r)/r - 4*A/r**2 + 4*B/r**2
polar = -(s.diff(B,r,2) + 2*s.diff(B,r)/r - 2*B/r**2 + 2*A/r**2)
assert s.simplify(radial - 3*a/r**3) == 0
assert s.simplify(polar - 3*a/(2*r**3)) == 0
assert s.diff(A,r).subs(r,a) == 0
assert s.simplify(s.diff(B,r).subs(r,a) - 3/(2*a)) == 0
kernel = s.exp(-x*x/(4*D*t))/s.sqrt(4*s.pi*D*t)
assert s.simplify(s.diff(kernel,t)-D*s.diff(kernel,x,2)) == 0
c = x*x*s.exp(x)/(s.exp(x)-1)**2
assert s.series(c,x,0,6).removeO().expand() == 1-x*x/12+x**4/240
data = json.loads((root/'code/ch03-results.json').read_text(encoding='utf-8'))
diffusion = mp.mpf('1.380649e-23')*300/(6*mp.pi*mp.mpf('.001')*mp.mpf('.5e-6'))
expected_sphere = {
 'D_m2_per_s': diffusion, 'D_um2_per_s': diffusion*10**12,
 'rms_x_at_1s_um': mp.sqrt(2*diffusion)*10**6,
 'rms_3d_at_1s_um': mp.sqrt(6*diffusion)*10**6,
 'rms_x_at_60s_um': mp.sqrt(120*diffusion)*10**6,
 'inverted_NA_per_mol': mp.mpf('6.02214076e23'),
 'relative_sampling_sd_K200': mp.sqrt(mp.mpf(2)/200)}
for key,value in expected_sphere.items():
    assert abs(mp.mpf(data['sphere_results'][key])/value-1)<mp.mpf('1e-14'), key
for row in data['heat_capacity_rows']:
    temp=mp.mpf(str(row['T_over_theta']))
    # Differentiate the mode-energy integral over a FIXED dimensionless mode band.
    energy=lambda u:3*mp.quad(lambda z: z**3/mp.expm1(z/u) if z else mp.mpf(0),[0,1])
    cd=mp.diff(energy,temp)
    ce=mp.diff(lambda u:1/mp.expm1(1/u),temp)
    assert abs(cd-mp.mpf(row['debye_C_over_3NkB']))<mp.mpf('1e-14')
    assert abs(ce-mp.mpf(row['einstein_C_over_3NkB']))<mp.mpf('1e-14')
# Independent integral after integration by parts, rather than author's integrand/zeta call.
j4=4*mp.quad(lambda z:z**3/mp.expm1(z) if z else mp.mpf(0),[0,1,10,mp.inf])
assert abs(j4-mp.mpf(data['debye_low_T_integral']))<mp.mpf('1e-45')
assert abs(3*j4-mp.mpf(data['debye_low_T_fraction_coefficient']))<mp.mpf('1e-45')
for time,row in data['gaussian_quadrature_checks_D1'].items():
    tt=mp.mpf(time)
    assert row['normalization']==1 and mp.mpf(row['second_moment'])==2*tt
    assert mp.mpf(row['fourth_moment'])==12*tt*tt
print('PASS: Stokes divergence, both vector Laplacian components, surface derivatives, heat equation and heat-capacity Taylor coefficients (symbolic).')
print('PASS: all 7 sphere outputs, all 12 heat-capacity values via independent energy derivatives, J4 via integration by parts and all Gaussian saved moments.')
print('Independent J4 =',mp.nstr(j4,45))
