"""Independent regularized log-radius TF boundary problem and phase evolution."""
import scipy,numpy as np,hashlib,platform,json,re
from pathlib import Path
from scipy.integrate import solve_bvp,solve_ivp,quad
from scipy.optimize import brentq,minimize_scalar
from scipy.special import j1,y1,hyp1f1
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1];dst=root/'research';page=root/'chapters/ch27.html'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
R=dict(html=sha(page),python=platform.python_version(),numpy=np.__version__,scipy=scipy.__version__)
def check(label,x,y,tol):
 v=float(np.max(abs(np.asarray(x)-np.asarray(y))));R[label]=v
 assert v<tol,(label,v)
b=(9*np.pi**2/128)**(1/3)
# u=y/F, v=x*y'/F. Left start at x=1e-6 from y−xy' expansion.
a=144**(1/3);eps=1e-6
def F(x):return (a/(x+a))**3
def ode(t,Y):
 x=np.exp(t);u,v=Y;z=3*x/(x+a)
 return np.array([v+z*u,(1+z)*v+(x*np.maximum(u,0)*F(x)**(1/3))**1.5])
t=np.linspace(np.log(eps),np.log(1e8),1300)
sol=solve_bvp(ode,lambda l,r:np.array([(l[0]-l[1])*F(eps)-1+2*eps**1.5/3,r[1]+3*r[0]]),t,np.array([np.ones_like(t),-3/(1+np.exp(-t))]),tol=2e-10,max_nodes=40000)
assert sol.success,sol.message
def profile(x):return sol.sol(np.log(x))*F(x)
x0=3e-5
y0=profile(x0)[0]
s=(1+4*x0**1.5/3+x0**3/3-y0)/(x0+.4*x0**2.5)
R.update(slope=s,energy=3*s/(7*b),residual=float(max(sol.rms_residuals)))
check('slope error',s,1.58807102263,2e-8)
def y(x):return profile(x)[0] if x>=eps else 1-s*x+4/3*x**1.5
def integrate(f):return quad(f,-34,np.log(1e7),epsabs=2e-10)[0]
check('charge',integrate(lambda t:(np.exp(t)*y(np.exp(t)))**1.5),1,1e-8)
check('energy identity',integrate(lambda t:np.exp(t/2)*y(np.exp(t))**2.5)+2*np.exp(-17),5*s/7,1e-7)
# Coulomb phase accumulated by solving an angle ODE, no sampled unwrap.
Z=55;scale=b/54**(1/3)
def phase(r,v):
 psi=v[0];z=np.sqrt(8*r)
 return [2*np.pi*54*y(r/scale)*(np.cos(psi)*j1(z)-np.sin(psi)*y1(z))**2]
pp=solve_ivp(phase,(1e-10,1000),[0.],rtol=1e-11,atol=1e-13,method='DOP853',t_eval=[300,1000])
R['phase']=(pp.y[0]/np.pi).tolist()
check('phase Cs',R['phase'][-1],4.168868,2e-6)
# Use q=sqrt(r) for nodal integration, u(q)=r h(q), h''+3 h'/q+8[1+54y]h=0
def nodes(q,h):return h[0]
wave=solve_ivp(lambda q,h:[h[1],-3*h[1]/q-8*(1+54*y(q*q/scale))*h[0]],(1e-6,4),[1-55e-12,-110e-6],rtol=1e-11,atol=1e-12,events=nodes,max_step=.01)
R['nodes']=(2*wave.t_events[0]**2).tolist()
gamma=1/(2*scale);A=np.sqrt(54*gamma)
R['linearized_first']=brentq(lambda x:hyp1f1(1-55/(2*A),2,2*A*x),.04,.10)
# Independent fixed Gaussian quadrature in log radius, softened endpoint change.
def U(t):return np.exp(t)*y(np.exp(t))
peak=minimize_scalar(lambda t:-U(t),bounds=(-3,3),method='bounded',options={'xatol':1e-12})
p=-peak.fun
z,w=np.polynomial.legendre.leggauss(140)
def Phi(A):
 if A<1e-7:return quad(lambda t:np.exp(t/2)*np.sqrt(y(np.exp(t))),-40,np.log(1e8),epsabs=1e-10)[0]+2*np.exp(-20)
 if A>=p:return 0.
 l=brentq(lambda t:U(t)-A,-30,peak.x);r=brentq(lambda t:U(t)-A,peak.x,18)
 t=(l+r)/2+(r-l)/2*np.sin(np.pi*z/2);x=np.exp(t)
 return np.pi*(r-l)/4*np.dot(w,np.cos(np.pi*z/2)*np.sqrt(np.maximum(0,x*profile(x)[0]-A)))
R['Phi']=[Phi(t) for t in [0,.1,.2,.3,.4,.49]]
R['peak']=p
def pathpoints(node):
 return np.asarray(re.findall(r'[-+]?\d*\.?\d+(?:[eE][-+]?\d+)?',node['d']),float).reshape(-1,2)
def coords(ax,axis,log=False):
 pairs=[]
 for g in ax.select('g[id^="'+axis+'tick_"]'):
  if not g.find('text'):continue
  tx=g.find('text').text.strip().replace('−','-')
  try:v=float(tx.split()[-1]) if log else float(tx)
  except ValueError:continue
  pairs.append((float(g.find('use')[axis]),v))
 return np.poly1d(np.polyfit(*np.array(pairs).T,1))
for name in ['angular','historical-cs','spectral','screening']:
 file=root/f'figures/ch27-{name}.svg';R[name]=sha(file)
 soup=BeautifulSoup(file.read_bytes(),'xml')
 for i,ax in enumerate(soup.select('g[id^="axes_"]')):
  paths=[pathpoints(v) for v in ax.select('path[clip-path]') if any(c in v['style'] for c in ['#91d4ff','#efcf84','#f19184','#b4dca0'])]
  Y=coords(ax,'y',name=='screening' and i==0)
  if name!='spectral':X=coords(ax,'x',name=='screening')
  if name=='historical-cs':
   rr=np.array([1.517,1.205,.9572,.7603,.604,.480,.3811,.3027,.2404,.191])
   marks=np.array([[float(j['x']),float(j['y'])] for j in ax.select('g[clip-path] use')])
   check('Cs radii',X(marks[:,0]),np.tile(rr,2),1e-6)
   check('Cs published',Y(marks[:,1]),[7.6,10.4,13.7,17.5,21.6,25.8,30.1,34.2,38,41.3,9.9,12.5,16.,19.7,24.3,29,33.4,36.6,39.5,42.2],1e-5)
  for j,path in enumerate(paths):
   val=Y(path[:,1]);key=f'{name}{i}{j}'
   if name=='spectral':
    x=np.geomspace(.018,.16,70)
    if j==2:check(key,val,1/(3*np.pi**2),1e-7);continue

    check(key+' position',(path[:,0]-path[0,0])/(path[-1,0]-path[0,0]),np.linspace(0,1,70),1e-6)
    m=np.arange(1,18)**2;d=np.sort((m[:,None,None]+m[None,:,None]+m).ravel())
    h=1/(np.pi*x)
    check(key,val,2*x**3*np.searchsorted(d,h*h,side='right') if j==0 else np.pi/3*(x*np.maximum(0,h-np.sqrt(3)))**3,1e-7);continue
   x=X(path[:,0])
   if name=='historical-cs':
    u,v=profile(x*55**(1/3)/b)
    check(key,val,55*(u-v),1e-4)
   if name=='screening':
    x=10**x;u,v=profile(x)
    ref=[np.log10(u if not j else 144/x**3),1-u+v,x**3*u/144 if not j else 1][i]
    check(key,val,ref,.005)
   if name=='angular':
    if i==0:
     A=x;fp=val
     check(key,fp,[Phi(t) for t in A],1e-4)
    else:
     k=j+.5;Z=np.rint(x);aa=k*k/(2*b*Z**(2/3));mult=4/np.pi*np.sqrt(2*b)*Z**(1/3)*k
     check(key+' x',x,Z,1e-5)
     check(key+' direct',val,mult*np.array([Phi(t) for t in aa]),1e-4)
     R[key+' direct error']=float(max(abs(val-mult*np.array([Phi(t) for t in aa]))))



# Independent radial integral of exchange, Fourier inverse with k_F=1
part=sum(quad(lambda r:(np.sin(r)-r*np.cos(r))**2/r**5,j*np.pi,(j+1)*np.pi)[0] for j in range(500))
check('exchange',part,.25,2e-7)
# Uniform sphere potential and signed Coulomb positivity via radial integral.
check('uniform direct',quad(lambda r:3*r*r*(3-r*r)/4,0,1)[0],.6,1e-9)
check('W Gaussian',quad(lambda r:2*r**4*np.exp(-r*r)/np.sqrt(np.pi),0,np.inf)[0],.75,1e-9)
p=5/3; rng=np.random.default_rng(127)
for _ in range(120):
 a1,a2=rng.random((2,30))
 gap=sum((a1**p+a2**p)/2-((a1+a2)/2)**p)
 assert gap>=p*(p-1)/8*np.linalg.norm(a1-a2,p)**2/np.linalg.norm(a1+a2,p)**(2-p)
import math
check('cell q4',math.comb(8,4)/2**8,math.factorial(8)/(math.factorial(4)**2*2**8),1e-10)
assert np.sum(np.sum(np.indices((3,3,3))**2,axis=0)<=4)==11
with sync_playwright() as p:
    browser=p.chromium.launch(channel='chrome',headless=True)
    R['browser']=browser.version
    pg=browser.new_page(viewport={'width':1440,'height':1000})
    for name in ['angular','screening','spectral','historical-cs']:
        pg.goto((root/f'figures/ch27-{name}.svg').as_uri())
        pg.locator('svg').screenshot(path=str(dst/f'ch27-review-{name}.png'))
    for width in [1440,390]:
        pg.set_viewport_size(dict(width=width,height=960))
        pg.goto(page.as_uri())
        pg.wait_for_function('window.MathJax && MathJax.startup && MathJax.startup.promise')
        pg.evaluate('MathJax.startup.promise')
        state=pg.evaluate("""()=>[document.querySelectorAll('mjx-container').length,document.querySelectorAll('mjx-merror,[data-mjx-error]').length,document.documentElement.scrollWidth-innerWidth,document.querySelectorAll('details').length,[...document.images].filter(i=>!i.naturalWidth).length]""")
        R[str(width)]=state
        assert state[0]>=850 and state[1:]==[0,0,8,0],state
    browser.close()
assert sha(page)==R['html']
out=json.dumps(R,indent=2)
(dst/f"ch27-review-{R['html'][:8]}.json").write_text(out,'utf8')
print(out)



