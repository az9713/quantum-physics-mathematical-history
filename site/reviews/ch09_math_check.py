"""Independent C09 rederivation and output checks. No author module imported."""
from pathlib import Path
import hashlib,json,re
import sympy as s
import mpmath as m
import numpy as np
import xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parents[1]
data=json.loads((ROOT/'research/ch09-results.json').read_text())
m.mp.dps=65
checks=0
def zero(expr):
    global checks
    assert s.simplify(expr)==0,s.simplify(expr)
    checks+=1
def near(actual,expected,tol='5e-14'):
    global checks
    assert abs(m.mpf(str(actual))-expected)<m.mpf(tol)*max(m.mpf('1e-45'),abs(expected)),(actual,expected)
    checks+=1
k,c,w0,hb,mass,sk,D,t,x,x0,vg,aa=s.symbols('k c w0 hb mass sk D t x x0 vg aa',positive=True,real=True)
omega=s.sqrt(w0*w0+c*c*k*k)
zero(s.diff(omega,k,2)-c*c*w0*w0/omega**3)
zero(s.diff(omega,k,3)+3*c**4*w0*w0*k/omega**5)
X0=s.symbols('X0',real=True)
traj=x0+vg*t+(X0-x0)*s.sqrt(1+aa*aa*t*t)
zero(s.diff(traj,t)-vg-aa*aa*t/(1+aa*aa*t*t)*(traj-x0-vg*t))
r,core,C=s.symbols('r core C',positive=True)
radial=C/s.sqrt(r*r+core*core)
zero(s.diff(r*r*s.diff(radial,r),r)/r**2+3*C*core**2/(r*r+core*core)**s.Rational(5,2))
f=s.Function('f')(x,t)
psi=s.exp(-s.I*w0*t)*f
KG=s.exp(s.I*w0*t)*(s.diff(psi,t,2)/c**2-s.diff(psi,x,2)+w0**2/c**2*psi)
zero(KG-(s.diff(f,t,2)/c**2-2*s.I*w0*s.diff(f,t)/c**2-s.diff(f,x,2)))
beta=s.symbols('beta',real=True)
gamma=1/s.sqrt(1-beta*beta)
zero(gamma*(1-beta*beta)-1/gamma)
hh=m.mpf('6.62607015e-34');cc=m.mpf(299792458);ee=m.mpf('1.602176634e-19');me=m.mpf('9.1093837139e-31');hbar=hh/(2*m.pi)
wave=lambda U:hh*cc/m.sqrt((ee*U)*(2*me*cc*cc+ee*U))
obs=data['measurements_recomputed'];la= m.mpf('2.15')*m.sin(50*m.pi/180);lv=wave(54)*m.mpf('1e10');lnr=hh/m.sqrt(2*me*ee*54)*m.mpf('1e10')
for key,val in {'lambda54_A':lv,'lambda_angle_A':la,'angle_minus_voltage_percent':100*(la/lv-1),
 'relativistic_wavelength_correction_percent54':100*(lv/lnr-1),'film_lambda_A':wave(13800)*m.mpf('1e10'),
 'plane_row_prediction_deg54':m.asin(lv/m.mpf('2.15'))*180/m.pi}.items():near(obs[key],val,tol='2e-11' if 'correction' in key else '5e-14')
for radius,angle,dd,relerr in zip(obs['film_radii_m'],obs['film_deflection_deg'],obs['conditional_film_d_A'],data['worked_examples']['film_smallangle_d_relative_error']):
    rad=m.mpf(str(radius));th=m.atan(rad/m.mpf('.1'));dval=wave(13800)/(2*m.sin(th/2))
    near(angle,th*180/m.pi);near(dd,dval*m.mpf('1e10'));near(relerr,(wave(13800)*m.mpf('.1')/rad)/dval-1,tol='2e-12')
examples=data['worked_examples'];near(examples['initial_sigma_x_m'],m.mpf('5e-9'))
near(examples['width_doubling_time_s'],m.sqrt(3)*me/(2*hbar*m.mpf('1e16')))
near(examples['nickel_one_degree_fractional_angle_change'],m.cot(50*m.pi/180)*m.pi/180)
near(examples['clock_spatial_rate_beta06'],m.mpf('.45'));near(examples['lambda_over_compton_beta06'],m.mpf(4)/3)
near(examples['NR_bound_eps01_T1000'],m.mpf('.0125'))
for key,val in {'gamma':m.mpf('1.25'),'wave_rate':m.mpf('1.25'),'clock_rate':m.mpf('.8'),'phase_velocity_over_c':m.mpf(5)/3,'group_velocity_over_c':m.mpf('.6')}.items():near(examples['clock_beta06'][key],val)
pc=data['packet'];central=m.mpf('.75');sigma=m.mpf('.08');wc=m.sqrt(1+central*central);velocity=central/wc;curv=1/wc**3
near(pc['vg'],velocity);near(pc['D'],curv)
weight=lambda z:m.exp(-z*z/2)/m.sqrt(2*m.pi)
def difference(z):
    q=sigma*z;diff=m.sqrt(1+(central+q)**2)-wc-velocity*q-curv*q*q/2
    return weight(z)*4*m.sin(80*diff)**2
normerr=m.sqrt(m.quad(difference,[-m.inf,-8,-4,0,4,8,m.inf]))
near(pc['t160_error'],normerr);near(pc['t160_bound'],m.sqrt(15)*160*sigma**3/2)
near(pc['spectral_mass'],1);near(data['phase_cycle']['trial_endpoint_phase_mismatch_rad'],m.mpf('.8')*m.pi)
# Complex Gaussian integral at independent parameter choices and branch.
for sigma0,time0,pos in [(m.mpf('.3'),m.mpf(7),m.mpf('1.2')),(m.mpf('.2'),m.mpf(-4),m.mpf('-2.4'))]:
    cur=m.mpf('.6');a=1/(4*sigma0*sigma0)+m.j*cur*time0/2
    integral=m.quad(lambda q:m.exp(-a*q*q+m.j*q*pos),[-m.inf,0,m.inf])
    exact=m.sqrt(m.pi/a)*m.exp(-pos*pos/(4*a))
    assert abs(integral-exact)<m.mpf('1e-55')
    checks+=1
# Direct flow-Jacobian identity for Gaussian family.
for tv in [0,5,160]:
    z=2*sigma*sigma*tv;J=m.sqrt(1+z*z)
    for initial in [m.mpf(-2),m.mpf('1.3')]:
        transported=initial*J
        rho=m.sqrt(2*sigma*sigma/m.pi)/J*m.exp(-2*sigma*sigma*transported**2/J**2)
        near(rho*J,m.sqrt(2*sigma*sigma/m.pi)*m.exp(-2*sigma*sigma*initial**2))
for rad in [m.mpf('4.5'),m.mpf(10),m.mpf(20)]:
    N=sum(i*i+j*j+kk*kk<=float(rad*rad) for i in range(1,int(rad)+1) for j in range(1,int(rad)+1) for kk in range(1,int(rad)+1))
    assert m.pi/6*max(0,rad-m.sqrt(3))**3<=N<=m.pi/6*rad**3
    print('Positive standing-mode lattice radius',rad,'count',N)
ns={'s':'http://www.w3.org/2000/svg'}
for name in ['phase','packet','cycles','diffraction']:
    tree=ET.parse(ROOT/f'figures/ch09-{name}.svg')
    paths=tree.findall('.//s:path',ns)
    assert paths and all('nan' not in el.get('d','').lower() for el in paths)
    print('Actual SVG',name,len(paths),'paths')
def rawpoints(path):return np.array(list(map(float,re.findall(r'[-+]?(?:\d*\.\d+|\d+)(?:[eE][-+]?\d+)?',path.get('d'))))).reshape(-1,2)
tree=ET.parse(ROOT/'figures/ch09-phase.svg')
clips={el.get('id'):el.find('s:rect',ns).attrib for el in tree.findall('.//s:clipPath',ns)}
left=min(clips,key=lambda kk:float(clips[kk]['x']));box=clips[left]
xx0,yy0,width,height=[float(box[kk]) for kk in ['x','y','width','height']]
maxphase=0;count=0
for path in tree.findall('.//s:path',ns):
    if path.get('clip-path')!='url(#'+left+')' or 'stroke: #a9d8ef' not in path.get('style',''):continue
    pts=rawpoints(path);XX=(pts[:,0]-xx0)*22/width;TT=18-(pts[:,1]-yy0)*18/height
    phases=1.25*(TT-.6*XX)/(2*np.pi)
    maxphase=max(maxphase,float(np.max(abs(phases-np.round(phases)))));count+=len(XX)
assert maxphase<1e-7
print('Actual phase SVG',count,'contour vertices; max cycle residual',maxphase)
tree=ET.parse(ROOT/'figures/ch09-diffraction.svg')
clips={el.get('id'):el.find('s:rect',ns).attrib for el in tree.findall('.//s:clipPath',ns)}
right=max(clips,key=lambda kk:float(clips[kk]['x']));box=clips[right]
xx0,yy0,width,height=[float(box[kk]) for kk in ['x','y','width','height']]
for col,N in [('#dec48e',4),('#a9d8ef',12),('#e6a7bd',32)]:
    path=next(el for el in tree.findall('.//s:path',ns) if el.get('clip-path')=='url(#'+right+')' and 'stroke: '+col in el.get('style',''))
    pts=rawpoints(path);deg=16.75+(pts[:,0]-xx0)*71.5/width;value=1.04-(pts[:,1]-yy0)*1.06/height
    phase=2*np.pi*2.15/float(lv)*np.sin(deg*np.pi/180)
    # Independent direct finite phasor sum, not sinc/geometric ratio.
    exact=abs(sum(np.exp(1j*j*phase) for j in range(N))/N)**2
    err=np.max(abs(value-exact));assert err<2e-6
    print('Actual diffraction SVG N',N,'vertices',len(value),'max finite-sum error',err)
print('PASS',checks,'independent symbolic/numerical assertions; 65decimal arithmetic')
print('Packet t160 error',m.nstr(normerr,45))
print('SHA256',hashlib.sha256((ROOT/'chapters/ch09.html').read_bytes()).hexdigest())
