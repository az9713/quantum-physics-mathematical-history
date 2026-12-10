"""Independent C16 numerical, symbolic and actual SVG-coordinate review.
No author module, result JSON or figure-generation routine is imported.
"""
from pathlib import Path
import hashlib,json,math,re,platform
import numpy as np
import scipy
from scipy.integrate import quad,solve_ivp
import sympy as S
import mpmath as mp
import xml.etree.ElementTree as ET
base=Path(__file__).resolve().parents[1]
mp.mp.dps=55
out={'python':platform.python_version(),'numpy':np.__version__,'scipy':scipy.__version__,'sympy':S.__version__,'mpmath_digits':mp.mp.dps,'units':'a=b=hbar=mu=1 in separate dimensionless tests; hydrogen mu/mt=1,gamma^2=1','manuscript_sha256':hashlib.sha256((base/'chapters/ch16.html').read_bytes()).hexdigest()}
q,lam=S.symbols('q lam',positive=True);J=8*S.pi*lam/(q*q+lam*lam)**2
Fs=S.simplify((2*J+S.diff(J,lam))/(4*S.sqrt(2)*S.pi)).subs(lam,S.Rational(3,2))
Fp=S.simplify(S.I*S.diff(J,q)/(4*S.sqrt(2)*S.pi)).subs(lam,S.Rational(3,2))
assert S.simplify(Fs-4*S.sqrt(2)*q*q/(q*q+S.Rational(9,4))**3)==0
assert S.simplify(Fp+6*S.sqrt(2)*S.I*q/(q*q+S.Rational(9,4))**3)==0
y=S.symbols('y',positive=True);H=S.log((y-1)/y)+sum(1/(i*y**i) for i in range(1,5))
assert S.simplify(S.diff(H,y)-1/((y-1)*y**5))==0
out['symbolic_form_factors_and_primitive']='zero exact residuals'
# Direct normalized radial integrations, independently of the transform formulas.
norms=[4*quad(lambda r:r*r*math.exp(-2*r),0,np.inf)[0],quad(lambda r:r*r*(2-r)**2*math.exp(-r)/8,0,np.inf)[0],quad(lambda r:r**4*math.exp(-r)/24,0,np.inf)[0]]
assert max(abs(x-1) for x in norms)<1e-12
for x in [.01,.3,1,5,20]:
 sinc=lambda r:np.sinc(x*r/math.pi)
 fs=quad(lambda r:r*r*(2-r)*math.exp(-1.5*r)*sinc(r)/math.sqrt(2),0,np.inf,epsabs=1e-11,limit=300)[0]
 assert abs(fs-float(Fs.subs(q,x)))<1e-10
out['target_norms']=norms
# Source eq41 plus sign, corrected primitive and threshold.
t=S.Rational(4,3);logder=1/(t*(t-1));rational=(1+1/t+1/t**2+1/t**3)/t**2
pref=S.Rational(2)*4**9/S.Integer(3)**12 * 4
out['original_threshold']={'printed_plus_bracket':str(logder+rational),'required_minus_bracket':str(logder-rational),'printed_plus_coefficient_from_exact_prefactor':float(pref*(logder+rational)),'corrected_threshold_coefficient':str(S.simplify(pref*(logder-rational))),'literal_printed_equation43':14.9}
assert S.simplify(pref*(logder-rational)-S.Rational(2048,729))==0

def ball(x):
 if abs(x)<.01:return 1/3-x*x/30+x**4/840-x**6/45360
 return (math.sin(x)-x*math.cos(x))/x**3
# Independent overlap-volume representation of imaginary second Born term.
opt=[]
for k in [.03,.2,1,3,9]:
 rhs=k/2*quad(lambda t:ball(k*math.sqrt(2-2*t))**2,-1,1,epsabs=1e-12)[0]
 lhs=quad(lambda r:math.pi*(4+r)*(2-r)**2/12*math.sin(k*r)**2,0,2,epsabs=1e-12)[0]/(4*math.pi*k)
 assert abs(rhs-lhs)<1e-11
 opt.append({'ka':k,'lhs':lhs,'rhs':rhs,'residual':lhs-rhs})
out['second_order_optical']=opt

def radial(k,g):
 z=k*k-g
 if z>0:
  h=math.sqrt(z);v=math.sin(h)/h;vp=math.cos(h)
 elif z<0:
  h=math.sqrt(-z);v=math.sinh(h)/h;vp=math.cosh(h)
 else:v=1.;vp=1.
 sc=np.exp(-2j*k)*(vp+1j*k*v)/(vp-1j*k*v)
 return (sc-1)/(2j*k)

def f0born(k,g):
 return -g*quad(lambda r:math.sin(k*r)**2,0,1,epsabs=1e-13)[0]/(k*k)
maxratio=0;uniterr=0;low=[]
for g in [-1.8,-.6,.01,.6,1.8,4.2,-2.4674011002723395]:
 for k in np.geomspace(.001,20,70):
  f=radial(k,g);uniterr=max(uniterr,abs(abs(1+2j*k*f)-1))
  if abs(g)<2:
   D=g*g/(6*(1-abs(g)/2));ratio=abs(f-f0born(k,g))/D;assert ratio<=1+1e-10;maxratio=max(maxratio,ratio)
 if abs(g)<2:
  exact=1-math.tanh(math.sqrt(g))/math.sqrt(g) if g>0 else 1-math.tan(math.sqrt(-g))/math.sqrt(-g)
  low.append({'g':g,'as':exact,'minus_f0_at_1e-5':float(-radial(1e-5,g).real)})
out['radial']={'unitarity_residual':uniterr,'max_error_bound_fraction':maxratio,'low_energy':low}

def hel(e):
 K2=mp.mpf('.75')*e;Y=1+K2
 return (mp.mpf(7)/3-1/Y-1/Y**2-1/(3*Y**3))/K2

def hex(e):
 e=mp.mpf(e)
 if e<=1:return mp.mpf(0)
 K=mp.sqrt(mp.mpf('.75')*e);L=mp.sqrt(K*K-mp.mpf('.75'));c=mp.mpf('2.25');sm=(K-L)**2;sp=(K+L)**2
 primitive=lambda s:mp.log(s/(s+c))+sum(1/(i*(1+s/c)**i) for i in range(1,5))
 return 128/(c**5*K*K)*(primitive(sp)-primitive(sm))
checks=[]
for e in [1.00001,1.2,2,10,100,1000]:
 K=math.sqrt(.75*e);L=math.sqrt(.75*(e-1));c=2.25
 ang=256*(L/K)*quad(lambda t:1/((K*K+L*L-2*K*L*t)*(K*K+L*L-2*K*L*t+c)**5),-1,1,epsabs=1e-11,epsrel=1e-11)[0]
 closed=float(hex(e));assert abs(ang-closed)<1e-8
 checks.append({'energy_over_gap':e,'sigma2_over_pi':closed,'direct_angle':ang,'difference':closed-ang})
out['hydrogen_crosssections']=checks
# Independent Coulomb regular ODE and logarithmic screening phase, eta=.7.
eta=.7;eps=1e-7
c3=(2*eta*eta-1)/6
init=[eps+eta*eps**2+c3*eps**3,1+2*eta*eps+3*c3*eps**2]
sol=solve_ivp(lambda r,z:[z[1],-(1-2*eta/r)*z[0]],(eps,1200),init,rtol=2e-11,atol=2e-12,dense_output=True,max_step=.12)
lim=complex(mp.gamma(1+1j*eta)/mp.gamma(1-1j*eta));ph=[]
for R in [50,100,200,400,800,1200]:
 u,up=sol.sol(R);sc=np.exp(-2j*R)*(up+1j*u)/(up-1j*u);ren=np.exp(2j*eta*math.log(2*R))*sc
 ph.append({'rho':R,'rephased_real':float(ren.real),'rephased_imag':float(ren.imag),'distance_to_Gamma_phase':abs(ren-lim)})
assert ph[-1]['distance_to_Gamma_phase']<.003
out['Coulomb_ODE']=ph
# Actual SVG coordinates. Tick positions supply each inverse affine/log map.
ns={'s':'http://www.w3.org/2000/svg'}
def axis_maps(ax,logx=False):
 pairs=[]
 for g in ax.findall('./s:g/s:g',ns):
  if not g.get('id','').startswith('xtick_'):continue
  texts=g.findall('.//s:text',ns);uses=g.findall('.//s:use',ns)
  if not texts or not uses:continue
  raw=' '.join(texts[0].itertext()).split()
  val=10**float(raw[-1].replace('−','-')) if logx else float(''.join(raw))
  pairs.append((float(uses[0].get('x')),math.log10(val) if logx else val))
 ys=[]
 for g in ax.findall('./s:g/s:g',ns):
  if not g.get('id','').startswith('ytick_'):continue
  texts=g.findall('.//s:text',ns);uses=g.findall('.//s:use',ns)
  if texts and uses:
   try:ys.append((float(uses[0].get('y')),float(''.join(texts[0].itertext()))))
   except ValueError:pass
 def inv(ps):
  (p0,v0),(p1,v1)=ps[:2];return lambda p:v0+(p-p0)*(v1-v0)/(p1-p0)
 xm=inv(pairs);ym=inv(ys)
 return (lambda p:10**xm(p)) if logx else xm,ym

def curves(ax):
 ret=[]
 for g in ax.findall('./s:g',ns):
  p=g.find('./s:path',ns)
  if p is None or not g.get('id','').startswith('line2d_') or 'stroke-width: 1.5' not in p.get('style',''):continue
  nums=list(map(float,re.findall(r'[-+]?(?:\d*\.\d+|\d+)(?:[eE][-+]?\d+)?',p.get('d'))));ret.append((g.get('id'),list(zip(nums[::2],nums[1::2]))))
 return ret
fig=[]
for fn in ['ball','low-energy','hydrogen']:
 root=ET.parse(base/f'figures/ch16-{fn}.svg').getroot();axes=[g for g in root.findall('.//s:g',ns) if g.get('id','').startswith('axes_')]
 for ai,ax in enumerate(axes):
  xm,ym=axis_maps(ax,fn=='hydrogen' or (fn=='low-energy' and ai==1));cs=curves(ax)
  for ci,(ident,points) in enumerate(cs):
   residual=0.
   for px,py in points:
    x=xm(px);actual=ym(py)
    if fn=='ball':predict=ball(2*[.2,1,3,6][ci]*math.sin(math.radians(x)/2))**2
    elif fn=='low-energy' and ai==0:predict=1-math.tanh(math.sqrt(x))/math.sqrt(x) if ci==0 and x>0 else (0 if ci==0 else x/3)
    elif fn=='low-energy':predict=abs(radial(x,.6)-f0born(x,.6)) if ci==0 else .6**2/(6*(1-.6/2))
    elif ci<2:predict=float(hel(x) if ci==0 else hex(x))
    else:
     residual=max(residual,abs(x-1));continue
    residual=max(residual,abs(actual-predict))
   tolerance=5e-6 if fn!='hydrogen' else 3e-6
   assert residual<tolerance,(fn,ai,ci,residual)
   fig.append({'figure':fn,'axis':ai+1,'curve':ident,'vertices':len(points),'max_data_residual':residual})
out['SVG_inverse_coordinate_checks']=fig
out['status']='passed within recorded numeric scope; no formal certification'
(base/'reviews/ch16-terra-current-results.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf8')
print(json.dumps(out,indent=2))

