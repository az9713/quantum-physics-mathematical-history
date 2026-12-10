"""Independent C06 rederivation checks; never imports chapter generator."""
from pathlib import Path
import hashlib,json,re
import sympy as s
import mpmath as m
import numpy as np
import xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parents[1]
data=json.loads((ROOT/'code/ch06-results.json').read_text())
m.mp.dps=65
nchecks=0
def zero(expr):
    global nchecks
    assert s.simplify(expr)==0,s.simplify(expr)
    nchecks+=1
def close(actual,expected,tol='5e-14'):
    global nchecks
    assert abs(m.mpf(str(actual))-expected)<m.mpf(tol)*max(m.mpf('1e-45'),abs(expected)),(actual,expected)
    nchecks+=1
a,b,p,Z,K,hbar,me,S,u=s.symbols('a b p Z K hbar me S u',positive=True)
Et=p*hbar**2/(2*me*a**2)+K*(Z**2/(2*b)-2*p*Z/s.sqrt(a*a+b*b)+p*S/a)
F=2*Z/(1+u*u)**s.Rational(3,2)-S
H=s.hessian(Et,(a,b))
scaled=s.simplify(H.subs(b,a*u).subs(hbar**2,me*K*a*F)*a**3/(p*K))
# In h_bb use nuclear equilibrium Z=4 p u³/(1+u²)^(3/2) only in its Z² term.
Hbb=s.diff(Et,b,2)
Hbb=s.expand(Hbb).coeff(Z,2)*4*p*Z*b**3/(a*a+b*b)**s.Rational(3,2)+s.expand(Hbb).coeff(Z,1)*Z
hbb=s.simplify(Hbb.subs(b,a*u)*a**3/(p*K))
t5=(1+u*u)**s.Rational(5,2)
haa=2*Z*(1+4*u*u)/t5-S;hab=-6*Z*u/t5
zero(scaled[0,0]-haa);zero(scaled[0,1]-hab);zero(hbb-6*Z/t5)
zero(haa*hbb-hab**2-6*Z*F/t5)
z=s.symbols('z',real=True)
V=-Z*K*((a*a+(z-b)**2)**(-s.Rational(1,2))+(a*a+(z+b)**2)**(-s.Rational(1,2)))
zero(s.diff(V,z,2).subs(z,0)-2*Z*K*(a*a-2*b*b)/(a*a+b*b)**s.Rational(5,2))
n,k,scale=s.symbols('n k scale',positive=True)
zero(n**3*(1/(n-k)**2-1/n**2)/(2*k)-n*(2*n-k)/(2*(n-k)**2))
r,L,c=s.symbols('r L c',positive=True)
Veff=L**2/(2*me*r*r)-K*r**(-scale)
zero(s.diff(Veff,r,2).subs(L**2,me*scale*K*r**(2-scale))-scale*(2-scale)*K*r**(-scale-2))
x=s.symbols('x',positive=True)
G=x**3*(x*x+4)/(1+x*x)**s.Rational(5,2)
zero(s.diff(G,x)-3*x*x*(4-x*x)/(1+x*x)**s.Rational(7,2))
psi=s.exp(-r/a)
zero(s.diff(r*r*s.diff(psi,r),r)/(r*r*psi)-(1/a**2-2/(a*r)))
relr=L**2/(me*K)*s.sqrt(1-K*K/(c*c*L*L))
Hrel=s.sqrt(me**2*c**4+c*c*L*L/r**2)-K/r
# Check circle through force balance at two allowed symbolic ratios numerically below;
# sign-sensitive radicals are not asserted by unrestricted CAS simplification.
hh=m.mpf('6.62607015e-34');ee=m.mpf('1.602176634e-19');cc=m.mpf('299792458')
mass=m.mpf('9.1093837139e-31');mp=m.mpf('1.67262192595e-27');ma=m.mpf('6.644657345e-27');eps=m.mpf('8.8541878188e-12')
hb=hh/(2*m.pi);kap=ee**2/(4*m.pi*eps);a0=hb**2/(mass*kap);Ry=mass*kap**2/(2*hb**2);alpha=kap/(hb*cc)
muh=mass*mp/(mass+mp);muhe=mass*ma/(mass+ma)
expected={'a0_m':a0,'Ry_eV':Ry/ee,'alpha':alpha,'H_mu_over_m':muh/mass,
 'H_ground_binding_eV':muh/mass*Ry/ee,'H_relative_ground_radius_m':hb**2/(muh*kap),
 'H_ground_revolution_Hz':muh*kap**2/(2*m.pi*hb**3),
 'formal_Larmor_time_at_a0_s':mass**2*cc**3*a0**3/(4*kap**2),
 'He_vs_H_coefficient_ratio':4*muhe/muh,'He_even_member_vs_H_wavenumber_fraction_shift':muhe/muh-1,
 'helium_ring_first_ionization_eV':m.mpf(17)/8*Ry/ee,'negative_H_ring_affinity_eV':Ry/(8*ee)}
for key,val in expected.items():close(data['single_electron'][key],val,tol='5e-13' if 'fraction_shift' in key else '5e-14')
for row in data['spectral_predictions']:
    zc=2 if row['name'].startswith('He') else 1;muval=muhe if zc==2 else muh
    gap=muval*zc**2*kap**2/(2*hb**2)*(1/m.mpf(row['lower'])**2-1/m.mpf(row['upper'])**2)
    close(row['photon_eV_ignoring_external_recoil'],gap/ee);close(row['vacuum_wavelength_nm'],hh*cc/gap*m.mpf('1e9'))
def spoly(pc):return sum(1/m.sin(m.pi*j/pc) for j in range(1,pc))/4
def modes(pc):return [sum(m.sin(m.pi*ell*j/pc)**2/m.sin(m.pi*j/pc)**3 for j in range(1,pc))/4 for ell in range(pc)]
for row in data['ring_thresholds']:
    pc=row['p'];ss=spoly(pc);qq=max(modes(pc));close(row['S_p'],ss) if pc>1 else close(row['S_p'],m.mpf(0),tol='1e-14')
    if qq:close(row['q_p'],qq)
    else:assert row['q_p']==0
    assert row['neutral_vertical_strictly_positive']==(pc>qq)
    if pc>1:
        # Geometric Hessian assembled from actual pair separations, not finite Fourier formula.
        xy=np.array([[float(m.cos(2*m.pi*j/pc)),float(m.sin(2*m.pi*j/pc))] for j in range(pc)])
        A=np.zeros((pc,pc))
        for j in range(pc):
            for kk in range(j):
                weight=1/np.linalg.norm(xy[j]-xy[kk])**3
                A[j,j]+=weight;A[kk,kk]+=weight;A[j,kk]-=weight;A[kk,j]-=weight
        assert abs(np.linalg.eigvalsh(A)[-1]-float(qq))<2e-12
def molvals(pc):
    uu=1/m.sqrt((m.mpf(4)*pc)**(m.mpf(2)/3)-1);ss=spoly(pc)
    ff=2/(1+uu*uu)**m.mpf('1.5')-ss;ar=1/ff;br=uu/ff
    # Direct numerical differentiation of the ORIGINAL energy, in Ry/a0 units.
    energy=lambda ar,br:pc/ar**2+1/br-4*pc/m.sqrt(ar*ar+br*br)+2*pc*ss/ar
    A=m.diff(lambda v:energy(v,br),ar,2);B=m.diff(lambda v:m.diff(lambda w:energy(v,w),br),ar)
    Cc=m.diff(lambda w:energy(ar,w),br,2)
    conv=2*pc/ar**3
    hA,hB,hC=A/conv,B/conv,Cc/conv
    ze=2*(1-2*uu*uu)/(1+uu*uu)**m.mpf('2.5');qmax=max(modes(pc))
    vals={'b_over_a':uu,'F':ff,'a_over_a0':ar,'b_over_a0':br,'energy_over_Ry':energy(ar,br),
     'zeta':ze,'q_p':qmax,'minimum_vertical_curvature_coefficient':ze-qmax,'Haa_dimensionless':hA,
     'Hab_dimensionless':hB,'Hbb_dimensionless':hC,'Hessian_det_dimensionless':hA*hC-hB*hB,
     'relaxed_curvature_coefficient':pc*(hC-hB*hB/hA)}
    assert abs(m.diff(lambda v:energy(v,br),ar))<m.mpf('1e-60')
    assert abs(m.diff(lambda w:energy(ar,w),br))<m.mpf('1e-60')
    return vals
for row in data['molecule_models']:
    for key,val in molvals(row['p']).items():
        if not val: assert row[key]==0
        else:close(row[key],val,tol='8e-14')
h2=molvals(2);arad=h2['a_over_a0']*a0;brad=h2['b_over_a0']*a0
kh=kap/arad**3*h2['relaxed_curvature_coefficient']
for key,val in {'ring_radius_m':arad,'internuclear_separation_m':2*brad,
 'bond_energy_relative_to_two_H_eV':(-h2['energy_over_Ry']-2)*Ry/ee,
 'adiabatic_symmetric_stretch_Hz':m.sqrt(kh/(2*mp))/(2*m.pi)}.items():close(data['H2_model'][key],val)
# Lithium uses complete elliptic integral rather than the author's angular quadrature.
I=lambda q:2*m.ellipk(4*q/(1+q)**2)/(m.pi*(1+q))
def forces(q):return m.mpf('2.75')+q*q*m.diff(I,q),3-2*(I(q)+q*m.diff(I,q))
root=m.findroot(lambda q:q-forces(q)[1]/forces(q)[0],(m.mpf('.2'),m.mpf('.4')))
fi,fo=forces(root);bind=2*fi**2+fo**2
expectedli={'ratio_a_inner_over_a_outer':root,'F_inner':fi,'F_outer':fo,
 'a_inner_over_a0':1/fi,'a_outer_over_a0':1/fo,'binding_over_Ry':bind,
 'ionization_after_core_relaxation_eV':(bind-m.mpf(121)/8)*Ry/ee,'frequency_inner_over_outer':(fi/fo)**2}
for key,val in expectedli.items():close(data['lithium_averaged_ring_example'][key],val)
for key,val in data['correspondence_adjacent_ratios'].items():
    nn=m.mpf(key);close(val,nn*(2*nn-1)/(2*(nn-1)**2))
for beta in [m.mpf('.1'),m.mpf('.7')]:
    lv=kap/(cc*beta);rv=lv**2/(mass*kap)*m.sqrt(1-beta**2)
    rel=lambda rr:m.sqrt(mass**2*cc**4+cc**2*lv**2/rr**2)-kap/rr
    assert abs(m.diff(rel,rv))<m.mpf('1e-60')
    close(rel(rv),mass*cc**2*m.sqrt(1-beta**2))
# Wave-model normalized exponential energy and no origin surface term.
assert m.almosteq(4*m.quad(lambda v:v*v*m.exp(-2*v),[0,m.inf]),1)
ns={'s':'http://www.w3.org/2000/svg'}
for name in ['levels','rings','molecule']:
    tree=ET.parse(ROOT/f'figures/ch06-{name}.svg')
    paths=tree.findall('.//s:path',ns);texts=tree.findall('.//s:text',ns)
    assert paths and texts and all('nan' not in x.get('d','').lower() for x in paths)
    print(name,'actual SVG',len(paths),'paths',len(texts),'text elements')
tree=ET.parse(ROOT/'figures/ch06-molecule.svg')
clips={el.get('id'):el.find('s:rect',ns).attrib for el in tree.findall('.//s:clipPath',ns)}
curve=next(el for el in tree.findall('.//s:path',ns) if el.get('clip-path') and 'stroke: #68c9e8' in el.get('style','') and 'stroke-width: 2;' in el.get('style',''))
rect=clips[curve.get('clip-path')[5:-1]]
x0,y0,w,h=[m.mpf(rect[key]) for key in ['x','y','width','height']]
coords=list(map(m.mpf,re.findall(r'[-+]?(?:\d*\.\d+|\d+)(?:[eE][-+]?\d+)?',curve.get('d'))))
errors=[]
for X,Y in zip(coords[::2],coords[1::2]):
    if not y0<Y<y0+h:continue
    separation=m.mpf('.24')+(X-x0)*m.mpf('5.76')/w
    bb=separation/2;eeplot=1-(Y-y0)*m.mpf('3.5')/h
    lo=m.mpf('1e-12');hi=max(4,4*bb)
    f=lambda ar:-1+2*ar**4/(ar*ar+bb*bb)**m.mpf('1.5')-ar/4
    while f(hi)<0:hi*=2
    for _ in range(90):
        mid=(lo+hi)/2
        if f(mid)>0:hi=mid
        else:lo=mid
    ar=(lo+hi)/2
    actual=2/ar**2+1/bb-8/m.sqrt(ar*ar+bb*bb)+1/ar
    errors.append(abs(actual-eeplot))
assert max(errors)<m.mpf('2e-6')
print('Actual molecular SVG energy vertices',len(errors),'max residual Ry',m.nstr(max(errors),6))
print('PASS',nchecks,'symbolic/numerical assertions; 65digits; all16 geometric ring Hessians agree')
print('Lithium root',m.nstr(root,45),'residual',m.nstr(abs(root-fo/fi),4))
print('SHA256',hashlib.sha256((ROOT/'chapters/ch06.html').read_bytes()).hexdigest())
