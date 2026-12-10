"""Independent C05 check; does not import the author generator."""
from pathlib import Path
import json, hashlib, re
import mpmath as m
import sympy as s
import xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parents[1]
m.mp.dps=65
out=json.loads((ROOT/'code/ch05-results.json').read_text())
checks=0
def close(actual, expected):
    global checks
    assert abs(m.mpf(str(actual))-expected) < m.mpf('3e-14')*max(1,abs(expected)), (actual,expected)
    checks+=1
def zero(expr):
    global checks
    assert s.simplify(expr)==0, s.simplify(expr)
    checks+=1
t=s.symbols('t', real=True)
l1,l2,l3,b1,b2,N=s.symbols('l1 l2 l3 b1 b2 N', positive=True)
n1=N*s.exp(-l1*t)
n2=b1*l1*N*(s.exp(-l1*t)-s.exp(-l2*t))/(l2-l1)
zero(s.diff(n2,t)+l2*n2-b1*l1*n1)
zero(n2.subs(t,0))
zero(s.limit(n2,l2,l1)-b1*l1*N*t*s.exp(-l1*t))
rates=[l1,l2,l3]
n3=N*b1*b2*l1*l2*sum(s.exp(-r*t)/s.prod(q-r for q in rates if q!=r) for r in rates)
zero(s.diff(n3,t)+l3*n3-b2*l2*n2)
zero(n3.subs(t,0))
zero(s.limit(s.limit(n3,l3,l2),l2,l1)-N*b1*b2*l1**2*t**2*s.exp(-l1*t)/2)
theta,rho=s.symbols('theta rho', real=True)
D2=1+2*rho*s.cos(theta)+rho**2
zero((rho+s.cos(theta))*s.cos(theta)+s.sin(theta)**2-(1+rho*s.cos(theta)))
zero((rho+s.cos(theta))**2+s.sin(theta)**2-D2)
E,k,b,mu,L=s.symbols('E k b mu L', positive=True)
a=k/(2*E)
impact=a*s.cot(theta/2)
zero(-impact*s.diff(impact,theta)/s.sin(theta)-k**2/(16*E**2*s.sin(theta/2)**4))
q=s.symbols('q',positive=True)
zero(s.diff(s.pi*a**2*s.cot(q/2)**2,q)+2*s.pi*s.sin(q)*k**2/(16*E**2*s.sin(q/2)**4))
r,R=s.symbols('r R',positive=True)
U=k*(1/r-s.Rational(3,2)/R+r*r/(2*R**3))
zero(-s.diff(U,r)-k*(1/r**2-r/R**3))
# Turning-point equation with L²=2 μ E b².
rm=a+s.sqrt(a*a+b*b)
zero(E-E*b*b/rm**2-k/rm)
ll1=m.log(2)/4;ll2=m.log(2);br=m.mpf('.8')
daughter=lambda x:br*ll1*m.quad(lambda u:m.exp(-ll2*(x-u)-ll1*u),[0,x])
dec=out['decay']
tp=m.log(ll2/ll1)/(ll2-ll1)
close(dec['daughter_peak_days'],tp);close(dec['daughter_peak_N_over_N0'],daughter(tp))
close(dec['lambda_parent_perday'],ll1);close(dec['lambda_daughter_perday'],ll2)
for row in dec['rows']:
    x=m.mpf(row['day']);close(row['parent'],m.exp(-ll1*x));close(row['daughter'],daughter(x))
close(out['orbit']['eccentricity'],m.sqrt(5));close(out['orbit']['theta_degrees'],2*m.atan(m.mpf('.5'))*180/m.pi)
close(out['orbit']['rmin_over_a'],1+m.sqrt(5))
tab=out['historical_tableI']; reduced=[]
for ang,foil,blank,corrected,red in zip(tab['angles_degrees'],tab['withfoil_permin'],tab['withoutfoil_permin'],tab['corrected_rates_permin'],tab['reduced_rates_permin']):
    c=(m.mpf(str(foil))-m.mpf(str(blank)))/m.mpf('.683');v=c*m.sin(m.mpf(str(ang))*m.pi/360)**4
    close(corrected,c);close(red,v);reduced.append(v)
for actual,exp in zip(tab['range_reduced'],[min(reduced),max(reduced)]):close(actual,exp)
ee=m.mpf('1.602176634e-19');eps=m.mpf('8.8541878188e-12')
Ke=ee/(4*m.pi*eps)*m.mpf('1e9')
close(out['constants']['e2_over_4piepsilon0_MeV_fm'],Ke)
kap=158*Ke; en=m.mpf(5);s45=kap**2/(16*en**2*m.sin(m.pi/8)**4);s90=kap**2/(16*en**2*m.sin(m.pi/4)**4)
integ=m.quad(lambda u:2*m.pi*m.sin(u)*kap**2/(16*en**2*m.sin(u/2)**4),[m.pi/2,m.pi])
count=m.mpf('1e10')*m.mpf('1e22')*m.mpf('.01')*m.mpf('.85')*s45*m.mpf('1e-30')
expmap={'kappa_MeV_fm':kap,'r_headon_fm':kap/en,'differential45_fm2_sr':s45,'differential90_fm2_sr':s90,'integrated_above90_fm2':integ,'expected_detected_count':count,'ideal_poisson_relative_Z_error':1/(2*m.sqrt(count))}
for key,value in expmap.items():close(out['modern_scattering_example'][key],value)
close(out['thin_gold_kinematics']['mass_ratio_model'],m.mpf(4)/197)
close(out['thin_gold_kinematics']['Ecm_over_Elab'],m.mpf(197)/201)
close(out['checks']['binomial_recovery_at_onehalflife'],m.mpf('.5'))
# Inspect actual SVG elements; this is geometry/serialization, not a substitute for image inspection.
ns={'s':'http://www.w3.org/2000/svg'}
for name in ['decay','orbit','measurement','angle-data']:
    tree=ET.parse(ROOT/f'figures/ch05-{name}.svg')
    paths=tree.findall('.//s:path',ns);texts=tree.findall('.//s:text',ns)
    assert paths and texts
    assert all('nan' not in p.get('d','').lower() for p in paths)
    print(name, 'paths',len(paths),'text elements',len(texts),'viewBox',tree.getroot().get('viewBox'))
tree=ET.parse(ROOT/'figures/ch05-orbit.svg')
box=tree.find('.//s:clipPath/s:rect',ns).attrib
x0,y0,w,h=[float(box[v]) for v in ['x','y','width','height']]
assert abs(w/15-h/11)<1e-12, 'Orbit axes must have identical scales'
orbit=next(p for p in tree.findall('.//s:path',ns) if 'stroke-width: 2.5' in p.get('style','') and p.get('clip-path'))
coords=list(map(float,re.findall(r'[-+]?(?:\d*\.\d+|\d+)(?:[eE][-+]?\d+)?',orbit.get('d'))))
rotation=m.acos(1/m.sqrt(5))-m.pi
residual=[]
for X,Y in zip(coords[::2],coords[1::2]):
    xx=(X-x0)*15/w-10; yy=10-(Y-y0)*11/h
    residual.append(abs(m.sqrt(xx*xx+yy*yy)-m.sqrt(5)*(xx*m.cos(rotation)-yy*m.sin(rotation))+4))
assert max(residual)<m.mpf('1e-6')
print('Actual SVG orbit vertices',len(residual),'max conic residual',float(max(residual)))
print('PASS:',checks,'independent symbolic/numerical assertions; mpmath dps',m.mp.dps)
print('chapter SHA256',hashlib.sha256((ROOT/'chapters/ch05.html').read_bytes()).hexdigest())
