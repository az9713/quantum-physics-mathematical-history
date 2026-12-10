"""Independent checks of frozen C07 §§7.1–7.5; author module not imported."""
from pathlib import Path
import hashlib,json,re
import sympy as s
import mpmath as m
import numpy as np
from scipy.special import jv,jvp
import xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parents[1]
source=(ROOT/'chapters/ch07.html').read_text(encoding='utf-8')
start=source.index('<h2 id="actions">')
corr=source.index('<h2 id="correspondence">')
end=source.index('<h2 ',corr+1)
frozen=source[start:end].rstrip()
data=json.loads((ROOT/'code/ch07-results.json').read_text())
m.mp.dps=65
checks=0
def zero(expr):
    global checks
    assert s.simplify(expr)==0,s.simplify(expr)
    checks+=1
def near(actual,expected,tol='4e-14'):
    global checks
    assert abs(m.mpf(str(actual))-expected)<m.mpf(tol)*max(1,abs(expected)),(actual,expected)
    checks+=1
q,p,mu,w,a=s.symbols('q p mu w a',real=True,positive=True)
z=p/s.sqrt(mu*w)+s.I*s.sqrt(mu*w)*q
zdot=s.diff(z,q)*p/mu+s.diff(z,p)*(-mu*w*w*q)+s.diff(z,w)*a*w
zero(zdot-(s.I*w*z-a*s.conjugate(z)/2))
ee,u=s.symbols('e u',real=True)
zero(ee**2*s.sin(u)**2/(1-ee*s.cos(u))-(1+ee*s.cos(u)-(1-ee**2)/(1-ee*s.cos(u))))
nr,ell=s.symbols('nr ell',nonnegative=True,positive=True)
x=s.symbols('x',real=True)
D=nr+s.sqrt(ell**2-x)
f=(1+x/D**2)**(-s.Rational(1,2))
zero(s.diff(f,x).subs(x,0)+1/(2*(nr+ell)**2))
zero(s.diff(f,x,2).subs(x,0)-(s.Rational(3,4)/(nr+ell)**4-1/(ell*(nr+ell)**3)))
# Check radial actions by direct r integration, separate from eccentric-parameter integral.
for mass,coupling,energy,frac in [(1,1,-.2,.3),(2,3,-.7,.6),(3,2,-.4,.9)]:
    mass,coupling,energy,frac=map(lambda v:m.mpf(str(v)),[mass,coupling,energy,frac])
    axis=-coupling/(2*energy);L=frac*m.sqrt(mass*coupling*axis)
    ecc=m.sqrt(1+2*energy*L*L/(mass*coupling*coupling))
    rlo=axis*(1-ecc);rhi=axis*(1+ecc)
    area=2*m.quad(lambda rr:m.sqrt(max(0,2*mass*(energy+coupling/rr)-L*L/rr**2)),[rlo,(rlo+rhi)/2,rhi])
    near(area,2*m.pi*(mass*coupling/m.sqrt(-2*mass*energy)-L))
for alpha,nrr,ll in [(m.mpf('.1'),2,1),(m.mpf('.6'),1,1),(m.mpf('.9'),3,2)]:
    DD=nrr+m.sqrt(ll**2-alpha**2);En=1/m.sqrt(1+alpha**2/DD**2)
    A=1-En**2;B=En*alpha;C=ll**2-alpha**2
    ecc=m.sqrt(1-A*C/B**2);ar=B/A;rlo=ar*(1-ecc);rhi=ar*(1+ecc)
    area=2*m.quad(lambda rr:m.sqrt(max(0,-A+2*B/rr-C/rr**2)),[rlo,(rlo+rhi)/2,rhi])
    near(area,2*m.pi*nrr)
    near(B/m.sqrt(A)-m.sqrt(C),m.mpf(nrr))
    beta=m.sqrt(C)/ll
    phi=m.mpf('.71');ww=lambda t:B/C*(1+ecc*m.cos(beta*t))
    near(ll**2*m.diff(ww,phi)**2,-A+2*B*ww(phi)-C*ww(phi)**2)
    near(m.diff(ww,phi,2)+beta**2*ww(phi),B/ll**2)
# Explicit phase-independent constants recomputed in decimal arithmetic.
S=m.mpf(5);epsilon0=m.mpf('.1');A1=m.mpf('.2');A2=m.mpf('.04')
d=1-epsilon0*A1/2;upper=2+epsilon0*A1/2;B=m.mpf('.2')+epsilon0*A2/2+A1*upper
C=A1/d+S*(A2/(2*d)+A1*B/(2*d*d))
for key,val in {'S_seconds':S,'epsilon0':epsilon0,'A1_per_second':A1,'A2_per_second_squared':A2,
 'd_per_second':d,'L_per_second':upper,'B_per_second_squared':B,'C_dimensionless':C}.items():near(data[key],val)
# For omega=1+rate*t, q_xx+x²q=0 with x=omega/sqrt(rate).
# sqrt(x) J_{±1/4}(x²/2) is an independent fundamental pair.
slow=np.linspace(0,5,10001)
def basis(x,nu):
    xx=np.asarray(x);arg=xx*xx/2
    val=np.sqrt(xx)*jv(nu,arg)
    deriv=jv(nu,arg)/(2*np.sqrt(xx))+xx*np.sqrt(xx)*jvp(nu,arg)
    return val,deriv
for rec in data['records']:
    eps=rec['epsilon'];rate=.2*eps;x0=1/np.sqrt(rate);x=(1+.2*slow)/np.sqrt(rate)
    f0,df0=basis(x0,-.25);g0,dg0=basis(x0,.25)
    coef=np.linalg.solve(np.array([[f0,g0],[df0,dg0]]),np.array([0.,np.sqrt(2/rate)]))
    fv,df=basis(x,-.25);gv,dg=basis(x,.25)
    positions=coef[0]*fv+coef[1]*gv;momenta=np.sqrt(rate)*(coef[0]*df+coef[1]*dg)
    energies=(momenta*momenta+(1+.2*slow)**2*positions*positions)/2;actions=energies/(1+.2*slow)
    near(rec['largest_sampled_abs_log_action_ratio'],m.mpf(str(np.max(np.abs(np.log(actions))))),tol='2e-11')
    near(rec['final_energy_ratio'],m.mpf(str(energies[-1])),tol='2e-11')
    near(rec['final_action_ratio'],m.mpf(str(actions[-1])),tol='2e-11')
    near(rec['proved_uniform_log_bound'],C*m.mpf(str(eps)))
    assert np.max(np.abs(np.log(actions)))<float(C)*eps
    print('Bessel reference epsilon',eps,'max log error',np.max(np.abs(np.log(actions))))
for nu in [m.mpf('-.25'),m.mpf('.25')]:
    basis_mp=lambda xx:m.sqrt(xx)*m.besselj(nu,xx*xx/2)
    near(m.diff(basis_mp,m.mpf('2.3'),2)+m.mpf('2.3')**2*basis_mp(m.mpf('2.3')),0)
# Concrete C-infinity dipole checks factor-two and Parseval normalization.
acc=lambda th:m.matrix([-m.sin(th)-m.mpf('1.8')*m.cos(3*th),-4*m.cos(2*th),-m.mpf('1.6')*m.sin(4*th)])
avg=m.quad(lambda th:m.fdot(acc(th),acc(th)),[0,2*m.pi])/(2*m.pi)
near(avg,m.mpf('11.4'))
tree=ET.parse(ROOT/'figures/ch07-adiabatic.svg');ns={'s':'http://www.w3.org/2000/svg'}
assert all('nan' not in el.get('d','').lower() for el in tree.findall('.//s:path',ns))
clips={el.get('id'):el.find('s:rect',ns).attrib for el in tree.findall('.//s:clipPath',ns)}
right_id=max(clips,key=lambda kk:float(clips[kk]['x']))
x0,y0,width,height=[float(clips[right_id][kk]) for kk in ['x','y','width','height']]
for color,epsilon in [('#a9d8ef',.1),('#dec48e',.05),('#a6d4b2',.025)]:
    line=next(el for el in tree.findall('.//s:path',ns) if el.get('clip-path')=='url(#'+right_id+')' and 'stroke: '+color in el.get('style','') and 'stroke-dasharray' not in el.get('style',''))
    values=np.array(list(map(float,re.findall(r'[-+]?(?:\d*\.\d+|\d+)(?:[eE][-+]?\d+)?',line.get('d'))))).reshape(-1,2)
    ss=(values[:,0]-x0)/width*5.5-.25
    plotted=(.5-(values[:,1]-y0)/height)*2.2*float(C)
    rate=.2*epsilon;x0b=1/np.sqrt(rate);xb=(1+.2*ss)/np.sqrt(rate)
    fv0,df0=basis(x0b,-.25);gv0,dg0=basis(x0b,.25)
    co=np.linalg.solve([[fv0,gv0],[df0,dg0]],[0.,np.sqrt(2/rate)])
    fv,df=basis(xb,-.25);gv,dg=basis(xb,.25)
    qs=co[0]*fv+co[1]*gv;ps=np.sqrt(rate)*(co[0]*df+co[1]*dg)
    ref=np.log((ps*ps+(1+.2*ss)**2*qs*qs)/(2*(1+.2*ss)))/epsilon
    error=np.max(np.abs(ref-plotted));assert error<2e-6,error
    print('Actual right SVG vertices epsilon',epsilon,'count',len(ss),'max Bessel-reference error',error)
print('Actual SVG',len(tree.findall('.//s:path',ns)),'paths',len(tree.findall('.//s:text',ns)),'text elements')
print('PASS',checks,'independent assertions; mpmath dps',m.mp.dps)
print('Frozen sections7.1–7.5 SHA256 (UTF8, normalizednewlines, trailingwhitespaceremoved):',hashlib.sha256(frozen.encode()).hexdigest())
# Additional frozen sections7.6–7.8: independent marked-process and gate checks.
za,zb,rc,T,ea,eb,chi,ba,bb=s.symbols('za zb rc T ea eb chi ba bb',real=True)
G=(1-ea-eb+chi)+(ea-chi)*za+(eb-chi)*zb+chi*za*zb
zero(G-(1+ea*(za-1)+eb*(zb-1)+chi*(za-1)*(zb-1)))
PGF=s.exp(T*(rc*(G-1)+ba*(za-1)+bb*(zb-1)))
means=[s.diff(PGF,var).subs({za:1,zb:1}) for var in [za,zb]]
zero(means[0]-T*(rc*ea+ba));zero(means[1]-T*(rc*eb+bb))
zero(s.diff(PGF,za,zb).subs({za:1,zb:1})-means[0]*means[1]-rc*chi*T)
delta,tt=s.symbols('delta tt',positive=True)
Q=2*s.integrate((tt+delta)**2,(tt,0,delta))+(T-2*delta)*(2*delta)**2
zero(Q-(4*T*delta**2-s.Rational(10,3)*delta**3))
q1,q2,ke=s.symbols('q1 q2 ke',positive=True)
zero(s.diff(ke/(q1-q2),q1,q2)+2*ke/(q1-q2)**3)
M=s.Matrix([[1,1],[1,2]]);assert M.inv()==s.Matrix([[2,-1],[-1,1]])
for rec in data['coincidence_model']['half_record_gate_examples']:
    nn=m.mpf(rec['expected_singles_each']);mu0=m.mpf(3)/4*nn**2;var=mu0+m.mpf(7)/6*nn**3
    near(rec['mean_coincidences'],mu0);near(rec['variance_coincidences'],var);near(rec['fano_factor'],var/mu0)
near(data['coincidence_model']['band_area_fraction'],m.mpf('0.2775'))
for gate in [m.mpf('.07'),m.mpf('.3'),m.mpf('.5')]:
    length=lambda t:min(1,t+gate)-max(0,t-gate)
    HH=m.quad(length,[0,gate,1-gate,1]);QQ=m.quad(lambda t:length(t)**2,[0,gate,1-gate,1])
    near(HH,2*gate-gate**2);near(QQ,4*gate**2-m.mpf(10)/3*gate**3)
tree=ET.parse(ROOT/'figures/ch07-coincidences.svg')
clips={el.get('id'):el.find('s:rect',ns).attrib for el in tree.findall('.//s:clipPath',ns)}
band=next(el for el in tree.findall('.//s:path',ns) if el.get('clip-path') and 'opacity: 0.32' in el.get('style',''))
rect=clips[band.get('clip-path')[5:-1]]
x0,y0,ww,hh=[float(rect[kk]) for kk in ['x','y','width','height']]
coords=np.array(list(map(float,re.findall(r'[-+]?(?:\d*\.\d+|\d+)(?:[eE][-+]?\d+)?',band.get('d'))))).reshape(-1,2)
xx=(coords[:,0]-x0)/ww;yy=1-(coords[:,1]-y0)/hh
area=abs(np.dot(xx,np.roll(yy,1))-np.dot(yy,np.roll(xx,1)))/2
assert abs(area-.2775)<1e-8
assert np.max(np.abs(xx-yy))<.15000001
print('Actual coincidence SVG band area',area,'vertices',len(xx))
print('FULL C07 PASS',checks,'independent assertions')
print('Full chapter SHA256',hashlib.sha256((ROOT/'chapters/ch07.html').read_bytes()).hexdigest())
