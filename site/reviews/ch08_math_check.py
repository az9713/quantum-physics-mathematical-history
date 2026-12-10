"""Independent C08 exact/symbolic/output/SVG checks; no author writes."""
from pathlib import Path
import json
import xml.etree.ElementTree as ET
import sympy as s
import mpmath as mp
mp.mp.dps=60
root=Path(__file__).resolve().parents[1]
b,ux,uy,uz=s.symbols('b ux uy uz',real=True)
gamma=1/s.sqrt(1-b*b);eta=s.diag(1,-1,-1,-1)
L=s.Matrix([[gamma,-gamma*b,0,0],[-gamma*b,gamma,0,0],[0,0,1,0],[0,0,0,1]])
assert (L.T*eta*L-eta).applyfunc(s.simplify)==s.zeros(4)
assert (L.subs(b,-b)*L-s.eye(4)).applyfunc(s.simplify)==s.zeros(4)
up=s.Matrix([(ux-b)/(1-b*ux),uy/(gamma*(1-b*ux)),uz/(gamma*(1-b*ux))])
assert s.simplify(1-up.dot(up)-(1-b*b)*(1-ux*ux-uy*uy-uz*uz)/(1-b*ux)**2)==0
ex,ey,ez,bx,by,bz=s.symbols('ex ey ez bx by bz')
F=s.Matrix([[0,-ex,-ey,-ez],[ex,0,-bz,by],[ey,bz,0,-bx],[ez,-by,bx,0]])
Fp=L*F*L.T
expected=s.Matrix([[0,-ex,-gamma*(ey-b*bz),-gamma*(ez+b*by)],
 [ex,0,-gamma*(bz-b*ey),gamma*(by+b*ez)],
 [gamma*(ey-b*bz),gamma*(bz-b*ey),0,-bx],
 [gamma*(ez+b*by),-gamma*(by+b*ez),bx,0]])
assert (Fp-expected).applyfunc(s.simplify)==s.zeros(4)
Kx=s.zeros(4);Ky=s.zeros(4);Kx[0,1]=Kx[1,0]=-1;Ky[0,2]=Ky[2,0]=-1
comm=Kx*Ky-Ky*Kx
assert comm==s.Matrix([[0,0,0,0],[0,0,1,0],[0,-1,0,0],[0,0,0,0]])
q=s.symbols('q');assert s.series((1-q)**s.Rational(-1,2),q,0,3).removeO()==1+q/2+3*q*q/8
data=json.loads((root/'code/ch08-results.json').read_text(encoding='utf-8'));e=data['examples']
def close(observed,value,tol='2e-11'):
    assert abs(mp.mpf(observed)-value)<mp.mpf(tol)*max(1,abs(value)),(observed,value)
close(e['radar_distance_m'],mp.mpf('299792458')/10**6)
assert list(e['A_prime_light_seconds'])==[-.75,1.25,0,0]
assert list(e['Q_prime_light_seconds'])==[1.75,-.25,0,0]
close(e['collinear_b12'],mp.mpf(15)/17);close(e['rapidity_b06'],mp.log(2))
close(e['triple_boost']['b'],mp.mpf(63)/65);close(e['triple_boost']['gamma'],mp.mpf(65)/16)
assert e['transverse_velocity_prime_over_c']==[-.6,.64,0]
close(e['transverse_speed_squared_over_c2'],mp.mpf('.7696'))
assert e['reunion']['traveler_proper_s']==8 and e['reunion']['rest_proper_s']==10
low=e['low_speed'];kin=1/mp.sqrt(mp.mpf('.99'))-1
close(low['K_over_mc2'],kin);close(low['newton_value'],mp.mpf('.005'));close(low['corrected_value'],mp.mpf('.0050375'))
close(low['newton_abs_relative_error_percent'],100*(1-mp.mpf('.005')/kin))
close(low['corrected_abs_relative_error_percent'],100*(1-mp.mpf('.0050375')/kin))
close(low['bound_R3_q0_001'],mp.mpf(5)/16*mp.mpf('.99')**(-mp.mpf(7)/2)*mp.mpf('.01')**3)
close(e['doppler']['forward_ratio'],mp.mpf('.5'));close(e['doppler']['transverse_ratio'],mp.mpf('1.25'))
close(e['doppler']['transverse_angle_prime_degrees'],mp.acos(-mp.mpf('.6'))*180/mp.pi)
assert e['collision']=={'composite_mass_over_m':2.5,'prime_E_over_mc2':3.125,'prime_px_over_mc':-1.875}
# Decode actual quantitative SVG hyperbola and clock polylines from saved coordinates.
ns='{http://www.w3.org/2000/svg}'
tree=ET.parse(root/'figures/ch08-frames.svg')
polys=list(tree.getroot().iter(ns+'polyline'));assert len(polys)==1
xy=[tuple(map(float,p.split(','))) for p in polys[0].attrib['points'].split()]
res=max(abs(((406-y)/95)**2-((x-283)/95)**2-1) for x,y in xy)
assert len(xy)==321 and res<mp.mpf('7e-6')
clock=ET.parse(root/'figures/ch08-clocks.svg');cp=list(clock.getroot().iter(ns+'polyline'));assert len(cp)==4
assert cp[1].attrib['points']=='85.0000,432.0000 349.0000,272.0000 85.0000,112.0000'
print('PASS: Lorentz metric/inverse, arbitrary velocity identity, all six field transforms, noncollinear commutator and kinetic Taylor coefficients symbolically.')
print('PASS: all printed C08 numerical examples independently; actual SVG321-point hyperbola and reunion vertices decoded.')
print('Maximum actual SVG hyperbola invariant residual from four-decimal pixel serialization:',res)
