from pathlib import Path
import numpy as np, scipy, re, json, hashlib, platform, itertools
from scipy.integrate import solve_ivp, quad
from scipy.optimize import brentq
from scipy.stats import poisson
from scipy.spatial import cKDTree
from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup
root=Path(__file__).resolve().parents[1]; dst=root/'research'; page=root/'chapters/ch21.html'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
R=dict(html=sha(page),python=platform.python_version(),numpy=np.__version__,scipy=scipy.__version__)
def check(name,x,y,tol=1e-8):
 e=float(np.max(np.abs(np.asarray(x)-np.asarray(y))))
 R[name]=e
 assert e<tol,(name,e)
for sign in [-1,1]:
 b=np.array([2.,-2,1])/3;u=np.array([1.,1,0])/np.sqrt(2);v=np.cross(b,u)
 p=2*u+1.2*b;g=np.sqrt(1+p@p);ts=np.linspace(0,10,151)
 sol=solve_ivp(lambda t,y:np.r_[y[3:]/g,sign*np.cross(y[3:],b)/g],(0,10),np.r_[np.zeros(3),p],t_eval=ts,rtol=1e-12,atol=1e-13)
 a=sign*ts[:,None]/g
 check('motion'+str(sign),sol.y[:3].T,2*sign*(np.sin(a)*u+(np.cos(a)-1)*v)+1.2*sign*a*b)
for angle in np.linspace(0,np.pi,17):
 n=np.cos(angle)*b+np.sin(angle)*v
 check('SVD'+str(angle),np.linalg.svd((np.eye(3)-np.outer(n,n))@np.array([u,v]).T,compute_uv=False),[1,abs(n@b)])
B,L,r,alpha=1.5,.08,.14,1.3
s=r-np.sqrt(r*r-L*L/4); x=np.array([B,L,s,alpha])
def f(B,L,s,a):return 299.792458*B*(L*L/(8*s)+s/2)/np.sin(a)
j=np.array([f(*(x+1e-20j*d)).imag/1e-20 for d in np.eye(4)])
A=np.diag([.01,.0005,.0002,.01]);A[2,1]=.00004;A[2,2]*=np.sqrt(.96)
check('P2 variance',np.linalg.norm(j@A)**2,4.7802407353)
z=np.array(list(itertools.product([-1,1],repeat=4)))
R['bounded variance']=float(np.var(f(*(x[:,None]+A@z.T))))
check('16-point variance',R['bounded variance'],4.79138477147)
# Directional second derivative majorant: positive-coefficient product expansion.
hB,hL,hs,ha=np.abs(A).sum(axis=1)
ll=.0805;ss=.00559996217;ssmax=.00607188053;bb=1.51
u=1/np.sin(1.29);co=np.cos(1.29)*u
R0=ll**2/(8*ss)+ssmax/2
R1=ll*hL/(4*ss)+(.5+ll**2/(8*ss**2))*hs
R2=(hL+ll*hs/ss)**2/(4*ss)
R['hessian bound']=.5*299.792458*u*(bb*(R2+2*R1*co*ha+R0*(co*co+u*u)*ha*ha)+2*hB*(R1+R0*co*ha))
R['variance bound']=2*2.186376166*.200559+.200559**2
assert R['hessian bound']<.200559 and R['variance bound']<.918
R['P1']=[299.792458*B*r,299.792458*B*r/.8]
assert 14<5/.25 and all(2*a>a for a in [1,2,3])
for z in [1,2]:
 m=np.sqrt(9-z*z); check('ion'+str(z),z*z+m*m,9)
for q in [0,100]:
 for M in [.1,100,1000]:
  loss=lambda m:(150**2-q**2)/(np.hypot(150,m)+np.hypot(q,m))
  d=loss(M);w=(150**2-q**2-d**2)/(2*d)
  check(f'inverse{q}-{M}',brentq(lambda m:loss(m)-d,0,1e5),np.sqrt((w-q)*(w+q)))
check('endpoint',(150**2/(150-1e-6)-(150-1e-6))/2/1e-6,1,1e-7)
check('impulse',quad(lambda t:3/(9+4*t*t)**1.5,-np.inf,np.inf)[0],1/3)
check('range',quad(lambda t:t,0,8)[0]/quad(lambda t:t,0,2)[0],16)
check('mean',solve_ivp(lambda t,y:-2-.7*y,(0,1),[12],rtol=1e-12,atol=1e-12).y[0,-1],(12+2/.7)*np.exp(-.7)-2/.7)
R['Markov']=2**(-4.6)
check('angular',quad(lambda a:np.cos(a)**2*np.sin(a)/2,0,np.pi)[0],1/3)
U=(np.arange(10000)+.5)/10000; D=np.maximum(np.array([0,.5,1])[:,None]-U,0)
check('kick',np.mean((np.array([-.5,1,-.5])@D)**2),1/48)
k=np.arange(80);mu=5.7;check('information',sum(poisson.pmf(k,mu)*(2*(k/mu-1))**2),4/mu)
R['Street']=299.792458*.096*np.sqrt(5)/.51099895069
check('Green',quad(lambda r:r*np.exp(-2*r-r*r)*(10-4*r*r),0,np.inf)[0],1)
gate=lambda t:quad(lambda x:.4*np.exp(-.9*x),t,t+2)[0]
check('gates',gate(3)/gate(0),np.exp(-2.7))
for a,b,c in [(4,2,1),(5,1,0),(5,2,3)]:
 p=np.sqrt((a-b-c)*(a+b+c)*(a+b-c)*(a-b+c))/(2*a)
 check('decay'+str(a)+str(b),np.hypot(p,b)+np.hypot(p,c),a)
check('pair threshold',10**2+20*2.2,12**2)
check('selection',quad(lambda x:3*x*x,0,1)[0],1)
def points(p):return np.array(re.findall(r'[-+]?\d*\.?\d+(?:[eE][-+]?\d+)?',p['d']),float).reshape(-1,2)
for name in ['helix','plate','mass','loss']:
 file=root/f'figures/ch21-{name}.svg';R[name]=sha(file)
 b=BeautifulSoup(file.read_bytes(),'xml')
 x,y,w,h=[float(b.select('clipPath rect')[-1][k]) for k in ['x','y','width','height']]
 paths=[points(p) for p in b.select('path[clip-path]') if any(c in p['style'] for c in ('#1965a6','#c45919'))]
 marks=np.array([[float(i['x']),float(i['y'])] for i in b.select('g[clip-path] use')])
 def cal(p,x0,dx,y1,dy):return (p-[x,y])*[dx/w,-dy/h]+[x0,y1]
 if name=='helix':
  a=np.linspace(0,np.pi*2,500);t,e=np.deg2rad([-48,22]);X=.14*np.sin(a);Y=.14*(np.cos(a)-1)
  scale=(paths[0][0,1]-paths[0][-1,1])/(.02*2*np.pi*np.cos(e))
  for i,pitch in enumerate([.02,.05]):
   m=cal(paths[i+2],-17,34,3,34)
   check('circle'+str(i),np.hypot(m[:,0],m[:,1]+14),14,1e-5)
   projected=np.c_[-X*np.sin(t)+Y*np.cos(t),np.sin(e)*(X*np.cos(t)+Y*np.sin(t))-pitch*a*np.cos(e)]
   check('3D'+str(i),cKDTree(projected).query((paths[i]-paths[0][0])/scale)[0],0,1e-6)
  check('same camera',paths[2],paths[3])
 if name=='plate':
  check('centres',cal(marks,-15.5,19,6.9,13.8),[[-14,-.3],[-5,.3]],1e-5)
  for i,(r,y0) in enumerate([(14,-.3),(5,.3)]):
   m=cal(paths[2*i],-15.5,19,6.9,13.8)
   check('plate'+str(i),np.hypot(m[:,0]+r,m[:,1]-y0),r,1e-5)
  check('faces',np.abs(cal(points(b.select_one('path[style*="#9ca3af"]')),-15.5,19,6.9,13.8)[:,1]),.3,1e-5)
  arrows=b.select('path[style*="#c19600"]')[::2]
  for i,phi in enumerate([-3/14,.6]):
   q=points(arrows[i]);V=(q[-1]-q[0])*[1,-1]
   check('tangent'+str(i),V/np.linalg.norm(V),[-np.sin(phi),np.cos(phi)],1e-6)
 if name=='mass':
  bottom=12500/(np.hypot(150,500)+np.hypot(100,500))
  m=cal(paths[0],-25,550,50+.05*(50-bottom),1.1*(50-bottom))
  check('mass curve',m[:,1],12500/(np.hypot(150,m[:,0])+np.hypot(100,m[:,0])),1e-5)
  check('mass point',cal(marks,-25,550,50+.05*(50-bottom),1.1*(50-bottom)),[100,38.8562075359],1e-5)
 if name=='loss':
  m=cal(marks,0,305,425,425)
  E=[31,75,123,177,272];F=[26,71,117,170]
  ref=np.c_[E+E+F+F,[42,82,178,191,358,50,110,175,248,378,37,84,124,207,43,105,167,240]]
  R['erroneous_rows']=np.where(np.max(abs(m-ref),axis=1)>1e-4)[0].tolist()
  R['counts']=[int(t.text[2:]) for t in b.select('text') if t.text.startswith('n=')]
  R['table_ok']=not R['erroneous_rows'] and R['counts']==[29,65,18,13,21,22,28,15,16]
with sync_playwright() as p:
    browser=p.chromium.launch(channel='chrome',headless=True)
    R['browser']=browser.version
    pg=browser.new_page(viewport={'width':1440,'height':1000})
    for name in ['helix','mass','plate','loss']:
        pg.goto((root/f'figures/ch21-{name}.svg').as_uri())
        pg.locator('svg').screenshot(path=str(dst/f'ch21-review-{name}.png'))
    for width in [1440,390]:
        pg.set_viewport_size(dict(width=width,height=960))
        pg.goto(page.as_uri())
        pg.wait_for_function('window.MathJax && MathJax.startup && MathJax.startup.promise')
        pg.evaluate('MathJax.startup.promise')
        state=pg.evaluate("""()=>[document.querySelectorAll('mjx-container').length,document.querySelectorAll('mjx-merror,[data-mjx-error]').length,document.documentElement.scrollWidth-innerWidth,document.querySelectorAll('details').length,[...document.images].filter(i=>!i.naturalWidth).length]""")
        R[str(width)]=state
        assert state[0]>=445 and state[1:]==[0,0,8,0],state
    browser.close()
assert sha(page)==R['html']
out=json.dumps(R,indent=2)
(dst/f"ch21-review-{R['html'][:8]}.json").write_text(out,'utf8')
print(out)
assert R['table_ok'], 'AN36 table does not match original image'



