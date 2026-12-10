"""Independent C26 mathematical review. Run from any cwd with python."""
import math as m, platform, json, hashlib, sys
from pathlib import Path
import numpy as np, scipy, sympy as s
from scipy.linalg import expm, block_diag
from scipy.special import roots_hermite, eval_hermite
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright
base=Path(__file__).resolve().parents[1]
r=base/'research'
html=base/'chapters/ch26.html'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
out=dict(python=sys.version,os=platform.platform(),versions=[np.__version__,scipy.__version__,s.__version__],sha=sha(html),source=sha(r/'ch26-born-oppenheimer1927.pdf'),precision="float64, complex128 and exact symbolic. Deterministic. Matrix/overlap absolute tolerance 3e-12. SVG forward tolerance 2e-5 pt.")
# Recurrence for graph of Q component at prescribed energy. Arbitrary ordered factors.
L1,L2,L3,L4,S=s.symbols('L1 L2 L3 L4 S',commutative=False)
w=s.Symbol('lambda2')
T=[1,-S*L1]
T.append(-S*(L2+L1*T[1]))
T.append(-S*(L3+(L2-w)*T[1]+L1*T[2]))
L=[None,L1,L2,L3,L4]
K=[s.expand(sum(L[j]*T[n-j] for j in range(1,n+1))) for n in [2,3,4]]
assert K[-1].coeff(w)==-L1*S**2*L1
out['P_sandwich']=[str(t) for t in K]
v=s.Symbol('v',integer=True,nonnegative=True)
# Unnormalized Fock basis X|v>=|v+1>+v|v-1>, X=sqrt(2)*q/ell.
def step(dic):
 return {i:dic.get(i-1,0)+(v+i+1)*dic.get(i+1,0) for i in range(min(dic)-1,max(dic)+2,2)}
p=step(step(step({0:1})))
quart=s.expand(step(p)[0]); cubic=s.expand(sum(-p[i]*p[-i].subs(v,v+i)/i if hasattr(p[-i],'subs') else -p[i]*s.Rational(p[-i],i) for i in p))
assert s.expand(cubic+30*v**2+30*v+11)==s.expand(quart-3*(2*v*v+2*v+1))==0
out['ladder_numerators']=[str(quart),str(cubic)]
z,k,c,R=s.symbols('beta K C R',positive=True)
d=z/(k*R**3)-z**2*(3/(k*k*R**7)+c/(2*k**3*R**6))
for f in [k*d+c*d**2/2-z/(R+d)**3,k*d**2/2+z/(2*(R+d)**2)-z/(2*R**2)+z**2/(2*k*R**6)]:
 assert s.series(f,z,0,3).removeO().expand()==0
out['rotation_residual_through_beta2']=0
h=6.62607015e-34/(2*m.pi); e=1.602176634e-19; u=1.66053906892e-27; me=9.1093837139e-31
def scale(M):
 om=m.sqrt(500/M); ell=m.sqrt(h/(M*om))*1e10
 return [h*om/e,h*h*1e20/(2*M*e),ell,m.erfc(1/ell)/2]
sc=[scale(i*u) for i in [1,2]]
out['gap_eV_B_eV_length_A_tail']=sc
out['G_eV']=sc[0][1]*2.5**2
out['overlap']=[]
y,weights=roots_hermite(48)
for t in [.2,2]:
 errors=[]
 for D in [m.sqrt(2*t),-m.sqrt(2*t)]:
  for n in range(13):
   # y=x/ell, weight exp(-y²), remaining factor exp(D y-D²/2)
   val=weights@(eval_hermite(n,y-D)*np.exp(D*y-t))/m.sqrt(m.pi*2**n*m.factorial(n))
   errors.append(abs(val-m.exp(-t/2)*(-D/m.sqrt(2))**n/m.sqrt(m.factorial(n))))
 assert max(errors)<3e-12
 out['overlap'].append([t,max(errors),sum(m.exp(-t)*t**n/m.factorial(n) for n in range(13,100))])
x=np.arange(-10,11)/5
D=block_diag(*[np.array([[j,.2],[.2,-j]])+np.eye(2)*(np.hypot(j,.2)+.005*j*j) for j in x])
vec=[np.linalg.eigh(D[i:i+2,i:i+2])[1][:,0] for i in range(0,42,2)]
J=block_diag(*[(a*np.sign(a[1]))[:,None] for a in vec])
Q=np.eye(42)-J@J.T
A=np.diff(np.eye(22),axis=0)
kin=np.kron(A@A.T,np.eye(2))*h**2/(2*1e4*me*(2e-11)**2*e)
norm=lambda a:np.linalg.norm(a,2)
out['grid_eta_gap_b_err_bound_ratio_bound_dyn10fs_bound']=[]
for eta in [1,.5,.25,.125]:
 H=D+eta*kin; small=J.T@H@J
 gap=.38-2*eta*norm(kin); b=norm(Q@H@J)
 E,U=np.linalg.eigh(H); err=np.linalg.eigvalsh(small)-E[:21]
 ratios=np.linalg.norm(Q@U[:,:21],axis=0)/np.linalg.norm(J.T@U[:,:21],axis=0)
 tau=1e-14*e/h; chi=np.exp(-x**2/.3); chi/=norm(chi)
 dyn=norm((expm(-1j*tau*H)@J-J@expm(-1j*tau*small))@chi)
 assert E[20]<.4-eta*norm(kin)<=E[21] and min(err)>-3e-12 and max(err)<=2*b*b/gap and max(ratios)<=b/gap and dyn<=tau*b
 out['grid_eta_gap_b_err_bound_ratio_bound_dyn10fs_bound'].append([eta,gap,b,max(err),2*b*b/gap,max(ratios),b/gap,dyn,tau*b])
out['ring']=[]
for j in [-1000.5,-5.5,-.5,.5,1.5,2.5,5.5,1000.5]:
 l=m.hypot(100,j); vv=np.array([-1j*j,l+100])/m.sqrt(2*l*(l+100))
 mat=np.array([[100,1j*j],[-1j*j,-100]])
 assert norm(mat@vv+l*vv)<3e-12 and abs(norm(vv)-1)<3e-12 and l-100<=j*j/200 and abs(vv[0])**2<=j*j/40000
 out['ring'].append([j,l-100,abs(vv[0])**2])
out['problem_5']=[2*.003**2/.91,.003/.91,(.003/.91)**2]
# Resonant complement test in mass-normalized units hbar=1, Omega=(1,2).
lad=np.diag(np.sqrt(np.arange(1,8)),1)
xx=lad+lad.T
perturbation=np.kron(xx@xx/2,xx/2)
ix=[16,1]
resonant=perturbation[np.ix_(ix,ix)]
assert np.allclose(np.linalg.eigvalsh(resonant),[-1/m.sqrt(8),1/m.sqrt(8)],rtol=0,atol=3e-12)
out['resonant_cubic_matrix']=resonant.tolist()
# Two-dimensional isotropic resonance at total n=1 has odd parity throughout.
# With K3=0 and K4=q1^2, it still splits at fourth order.
q4=np.kron(xx@xx/2,np.eye(8))
ix=[8,1]
split=q4[np.ix_(ix,ix)]
assert np.allclose(np.linalg.eigvalsh(split),[.5,1.5],rtol=0,atol=3e-12)
out['same_parity_fourth_matrix']=split.tolist()
cross=[]
for delta in [.2,.05]:
 X=np.linspace(-1,1,1601)
 E=np.hypot(X,delta)
 F=np.stack([-np.sqrt((E-X)/(2*E)),np.sqrt((E+X)/(2*E))],axis=1)
 residual=np.max(np.abs((E+X)*F[:,0]+delta*F[:,1]))
 assert residual<3e-12 and np.max(abs((E-X)*F[:,1]+delta*F[:,0]))<3e-12
 cross.append([delta,residual])
out['crossing_delta_and_lower_first_row_residual']=cross
# Exact reduced-resolvent mixing example added to repaired text.
g,tau0,kap=s.symbols("g t kappa",positive=True)
rot=(g-s.sqrt(g*g+8*kap**2*tau0**2))/2
assert s.simplify(s.series(rot,kap,0,4).removeO()+2*kap**2*tau0**2/g)==0
out['symmetric_block_shift']=str(s.series(rot,kap,0,4))
xx0=s.Symbol("x",real=True)
absmoment=s.simplify(s.sqrt(2)*(s.integrate(xx0*s.cos(s.pi*xx0),(xx0,0,s.Rational(1,2)))-s.integrate(xx0*s.cos(s.pi*xx0),(xx0,s.Rational(1,2),1))))
assert s.simplify(absmoment-s.sqrt(2)/s.pi)==0
out['dipole_absolute_moment_over_R2']=str(absmoment)
out['svg']={}
with sync_playwright() as pw:
 browser=pw.chromium.launch(channel='chrome',headless=True)
 page=browser.new_page(viewport=dict(width=1440,height=950))
 out['browser']=browser.version
 for name in ['scales','franck-condon','crossing','phase']:
  f=base/'figures'/('ch26-'+name+'.svg'); soup=BeautifulSoup(f.read_bytes(),'xml')
  page.goto(f.as_uri());page.locator('svg').screenshot(path=r/f'ch26-review-{name}.png')
  records=[]
  for a,ax in enumerate(soup.select('g[id^=axes_]')):
   counts=[0,0];dist=[];N=0
   for path in ax.select('path[clip-path]'):
    style=path['style']
    if not any(co in style for co in ['#69d4ed','#f4b469']):continue
    color=int('#f4b469' in style);n=counts[color];counts[color]+=1
    rect=soup.find(id=path['clip-path'][5:-1]).rect
    left,top,W,T=[float(rect[j]) for j in ['x','y','width','height']]
    pts=np.array(path['d'].replace('M','').replace('L','').replace('z','').split(),float).reshape(-1,2);N+=len(pts)
    if name=='scales':
     xl=(-.4,1.7); yl=[(-.02,1.4),(-2,48)][a]; xx=color+np.array([-.22,.22]); yy=sc[color][a]*[n+.5,1000*n*(n+1)][a]
    if name=='franck-condon':
     xl=(-.65,12.65);yl=(0,.9);t=[.2,2][color];xx=n+(color-.5)*.37+np.array([-.175,.175,.175,-.175]); yy=m.exp(-t)*t**n/m.factorial(n)*np.array([0,0,1,1])
    if name=='crossing':
     xl=(-1,1);yl=[np.array([-1.1,1.1])*m.sqrt(1.04),(-.2,10.8)][a];xx=np.arange(-800,801)/800;t=[.2,.05][color]
     yy=t/(2*(t*t+xx**2)) if a else np.hypot(xx,t)*np.sign(top+T/2-pts[0,1])
    if name=='phase':
     xl=(-.03,2.03);yl=(-1.15,1.15);xx=np.arange(1201)/600;yy=[-np.sin(m.pi*xx/2),np.cos(m.pi*xx/2)][color]
    pred=np.column_stack([left+W*(xx-xl[0])/(xl[1]-xl[0]),top+T*(yl[1]-yy)/(yl[1]-yl[0])+np.zeros_like(xx)])
    dist.append(abs(pred-pts).max())
   assert max(dist)<2e-5,(name,counts,dist)
   records.append([N,counts,max(dist)])
  out['svg'][name]=[sha(f),records]
 out['layout']=[]
 for width in (1440,390):
  page.set_viewport_size(dict(width=width,height=900));page.goto(html.as_uri());page.evaluate('MathJax.startup.promise')
  out['layout'].append(page.evaluate('''()=>[innerWidth,document.documentElement.scrollWidth,document.querySelectorAll("mjx-container").length,document.querySelectorAll("mjx-merror,[data-mjx-error]").length,Array.from(document.images,i=>i.naturalWidth)]'''))
  assert out['layout'][-1][1]==width and out['layout'][-1][3]==0
 browser.close()
assert sha(html)==out['sha']
(r/('ch26-review-'+out['sha'][:8]+'.json')).write_text(json.dumps(out,indent=2))
print(json.dumps(out))


