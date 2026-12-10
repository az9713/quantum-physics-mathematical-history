"""Exact and numerical cross-checks for the constrained models. No author imports."""
from pathlib import Path
import platform, re, json, hashlib, itertools, io, base64
import numpy as np,sympy as sy
from scipy.integrate import solve_ivp,quad
from scipy.optimize import least_squares
from scipy.spatial import cKDTree
from bs4 import BeautifulSoup
from PIL import Image
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1];dst=root/'research';page=root/'chapters/ch41.html'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
R=dict(html=sha(page),python=platform.python_version(),numpy=np.__version__,sympy=sy.__version__)
def ck(name,a,b,tol=1e-10):
 e=float(np.max(abs(np.asarray(a)-np.asarray(b))))
 assert e<tol,(name,e)
 R[name]=e
# Full extended eight-dimensional sphere matrix with the lambda pair still present.
s=sy.symbols('x y z l a b c h');q=sy.Matrix(s[:3]);p=sy.Matrix(s[4:7]);l=s[3]
J=sy.zeros(8);J[:4,4:]=sy.eye(4);J[4:,:4]=-sy.eye(4)
C=sy.Matrix([s[-1],(q.dot(q)-1)/2,q.dot(p),l+p.dot(p)]).jacobian(s)
W=C*J*C.T
assert sy.factor(W.det()-q.dot(q)**2)==0
B=(J-J*C.T*W.inv()*C*J).applyfunc(sy.cancel)
assert (B*C.T).applyfunc(sy.cancel)==sy.zeros(8,4)
assert B[:3,4:7]==(sy.eye(3)-q*q.T/q.dot(q)).applyfunc(sy.cancel)
assert B[4:7,4:7]==((p*q.T-q*p.T)/q.dot(q)).applyfunc(sy.cancel)
R['full sphere rank']=W.shape[0]
# Verify nonconstant Dirac tensor including mixed derivatives against intrinsic graph.
u,v=sy.symbols('u v')
z=sy.Matrix([u,u**2,v,sy.sin(u)*v])
K=z.jacobian([u,v]);J4=sy.zeros(4);J4[:2,2:]=sy.eye(2);J4[2:,:2]=-sy.eye(2)
x,y,a,b=sy.symbols('x y a b')
D=sy.Matrix([y-x**2,b-sy.sin(x)*a]).jacobian([x,y,a,b]).subs(dict(zip([x,y,a,b],z)))
assert (J4-J4*D.T*(D*J4*D.T).inv()*D*J4+K*(K.T*J4*K).inv()*K.T).applyfunc(sy.simplify)==sy.zeros(4)
R['nonlinear graph']=True
# Intrinsic spherical chart, arbitrary test jet.
t,r=sy.symbols('theta phi',real=True)
n=sy.Matrix([sy.sin(t)*sy.cos(r),sy.sin(t)*sy.sin(r),sy.cos(t)])
f=sy.Function('f')(t,r)
def A(i,h):return n[i].diff(t)*h.diff(t)+n[i].diff(r)*h.diff(r)/sy.sin(t)**2-n[i]*h
assert sy.trigsimp(sum(A(i,A(i,f)) for i in range(3))+f-f.diff(t,2)-sy.cot(t)*f.diff(t)-f.diff(r,2)/sy.sin(t)**2,method='fu')==0
for i,j in itertools.combinations(range(3),2):
 expr=A(i,A(j,f))-A(j,A(i,f))-n[i]*A(j,f)+n[j]*A(i,f)
 subs={sy.sin(t):2*u/(1+u*u),sy.cos(t):(1-u*u)/(1+u*u),sy.sin(r):2*v/(1+v*v),sy.cos(r):(1-v*v)/(1+v*v)}
 assert sy.cancel(sy.expand(expr).subs(subs))==0
R['chart identities']=True
# Test zero-only and general finite gauge models including extra directions.
for waves in [[],[(1,2,2)],[(1,0,0),(1,2,2),(-2,3,1)]]:
 d=2*len(waves)+1
 G=np.zeros((d*3,d));P=np.eye(d*3)
 for j,k in enumerate(waves):
  for h in [0,1]:
   i=1+2*j+h
   G[3*i:3*i+3,i+1-2*h]=np.array(k)*(-1)**h
   P[3*i:3*i+3,3*i:3*i+3]-=np.outer(k,k)/np.dot(k,k)
 ck('projector'+str(d),P,np.eye(3*d)[email omitted](G))
 assert np.linalg.matrix_rank(P)==2*d+1
 rho=np.arange(d)
 v=[email omitted](G.T@G)@rho
 ck('Gauss'+str(d),G.T@v,rho)
 ck('energy'+str(d),v@v,[email omitted](G.T@G)@rho)
for w in [.2,1,3]:
 ck('kinematic '+str(w),quad(lambda x:np.exp(-2*(x/w)**2)/(np.pi*w*w),-np.inf,np.inf)[0],1/(np.sqrt(2*np.pi)*w))
def svg(name):
 file=root/f'figures/ch41-{name}.svg';R[name]=sha(file)
 return BeautifulSoup(file.read_bytes(),'xml')
def pts(n):return np.asarray(re.findall(r'[-+]?\d*\.?\d+(?:[eE][-+]?\d+)?',n['d']),float).reshape(-1,2)
b=svg('legendre')
paths=[pts(i) for i in b.select('path[clip-path]') if '#425061' not in i['style']]
for i,box in enumerate(b.select('clipPath rect')):
 x,y,w,h=map(float,[box[k] for k in ['x','y','width','height']])
 def cal(p):return (p-[x,y])*[4/w,-4/h]+[-2,2]
 if not i:
  for j in range(3):ck('fiber'+str(j),cal(paths[j]).sum(axis=1),j-1,1e-6)
 else:
  marks=np.array([[float(g['x']),float(g['y'])] for g in b.select('g[clip-path] use')])
  ck('image points',cal(marks),[[-1,-1],[0,0],[1,1]],1e-6)
  ck('diagonal',np.diff(cal(paths[-1]),axis=1),0,1e-6)
b=svg('projector');P=np.eye(3)-np.outer([1,2,2],[1,2,2])/9
assert [t.text for t in b.select('text') if '/9' in t.text]==[f'{round(9*i)}/9' for i in P.ravel()]
def png(n):return np.asarray(Image.open(io.BytesIO(base64.b64decode(n['xlink:href'].split(',')[1]))).convert('RGB'),float)
pic,bar=map(png,b.select('image'))
for (i,j),v in np.ndenumerate(P):
 color=pic[int((2.5-i)*len(pic)/3),int((j+.5)*len(pic)/3)]
 ck('color'+str(i)+str(j),color,bar[round((1+v)*(len(bar)-1)/2),3],5)
b=svg('sphere');lines=[pts(p) for p in b.select('path[clip-path]')]
theta,phi=np.deg2rad([34,23]);eye=np.array([np.cos(phi)*np.cos(theta),np.cos(phi)*np.sin(theta),np.sin(phi)])
right=np.array([-np.sin(theta),np.cos(theta),0]);down=np.cross(right,eye)
def project(x,m):
 ox,oy,scale,k=m
 return [ox,oy]+scale*([email omitted]([right,down]).T)/(1-k*(x@eye))[:,None]
times=np.linspace(0,2*np.pi,721)
grid=[np.c_[np.cos(t)*np.cos(times),np.cos(t)*np.sin(times),np.sin(t)*np.ones_like(times)] for t in np.linspace(-np.pi/2,np.pi/2,9)]
lat=np.linspace(-np.pi/2,np.pi/2,201)
grid.extend([np.c_[np.cos(lat)*np.cos(t),np.cos(lat)*np.sin(t),np.sin(lat)] for t in np.arange(12)*np.pi/6])
m=least_squares(lambda m:(project(np.array([g[0] for g in grid[:9]]),m)-np.array([g[0] for g in lines[:9]])).ravel(),[287,217,105,.04]).x
sol=solve_ivp(lambda t,y:np.r_[y[3:],-(y[3:]@y[3:])*y[:3]],(0,2*np.pi),[1,0,0,0,.6,.8],t_eval=times,rtol=1e-12,atol=1e-14)
Q,V=sol.y[:3].T,sol.y[3:].T
ck('geodesic',Q,np.c_[np.cos(times),.6*np.sin(times),.8*np.sin(times)])
grid.append(Q)
grid.extend([np.array([Q[j],Q[j]+.3*V[j]]) for j in [0,90,180,270]])
assert len(lines)==len(grid)
for i,line in enumerate(lines):ck('3D'+str(i),cKDTree(project(grid[i],m)).query(line)[0],0,1e-5)
with sync_playwright() as p:
    browser=p.chromium.launch(channel='chrome',headless=True)
    R['browser']=browser.version
    pg=browser.new_page(viewport={'width':1440,'height':1000})
    for name in ['legendre','sphere','projector']:
        pg.goto((root/f'figures/ch41-{name}.svg').as_uri())
        pg.locator('svg').screenshot(path=str(dst/f'ch41-review-{name}.png'))
    for width in [1440,390]:
        pg.set_viewport_size(dict(width=width,height=960))
        pg.goto(page.as_uri())
        pg.wait_for_function('window.MathJax && MathJax.startup && MathJax.startup.promise')
        pg.evaluate('MathJax.startup.promise')
        state=pg.evaluate("""()=>[document.querySelectorAll('mjx-container').length,document.querySelectorAll('mjx-merror,[data-mjx-error]').length,document.documentElement.scrollWidth-innerWidth,document.querySelectorAll('details').length,[...document.images].filter(i=>!i.naturalWidth).length]""")
        R[str(width)]=state
        assert state[0]>=800 and state[1:]==[0,0,7,0],state
    browser.close()
assert sha(page)==R['html']
out=json.dumps(R,indent=2)
(dst/f"ch41-review-{R['html'][:8]}.json").write_text(out,'utf8')
print(out)






