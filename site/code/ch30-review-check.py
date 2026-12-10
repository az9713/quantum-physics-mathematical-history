"""Independent C30 checks. No import of author code or result tables."""
import scipy,numpy as np,hashlib,platform,json,re,itertools
from pathlib import Path
from scipy.integrate import quad
from scipy.special import zeta,xlogy
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1];dst=root/'research';page=root/'chapters/ch30.html'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
R=dict(html=sha(page),python=platform.python_version(),numpy=np.__version__,scipy=scipy.__version__)
def check(label,x,y,tol=1e-10):
 v=float(np.max(abs(np.asarray(x)-np.asarray(y))));R[label]=v
 assert v<tol,(label,v)
# Independent grouped negative-binomial convolution from squared-radius multiplicities.
def shells(K):
 m=np.bincount(np.arange(-K,K+1)**2)
 return np.convolve(m,np.convolve(m,m))
def law(L):
 N=int((10+np.pi**1.5*zeta(1.5))*L**3)
 p=np.array([1.])
 for r,g in enumerate(shells(8*L)):
  if not r or not g:continue
  x=np.exp(-r/L**2)
  v=[np.exp(g*np.log1p(-x))]
  for j in range(N):
   v.append(v[-1]*(j+g)*x/(j+1))
   if v[-1]<1e-38 and j>g*x/(1-x):break
  p=np.convolve(p,v)[:N+1]
 p/=p.sum();n=N-np.arange(len(p));m=p@n
 return [p@((n-m)**2),m*(m+1)]
V=np.array([law(l) for l in range(1,5)]);R['variance']=V.tolist()
a=shells(80)[1:];low=np.dot(a,1/np.arange(1.,len(a)+1)**2);high=low+24/80+2/(3*80**3)
R['band']=[low,high]
# Canonical cycles via diagonal occupation enumeration and forward/backward transitions.
for sign in (1,-1):
 x=np.array([.24,.32,.61,.75]);Z=[1.]
 for N in range(1,5):
  occ=np.array([o for o in itertools.product(range(N+1 if sign>0 else 2),repeat=4) if sum(o)==N])
  w=(x**occ).prod(1);Z.append(w.sum())
  check(f'cycle {sign} {N}',sum(sign**(l-1)*sum(x**l)*Z[N-l] for l in range(1,N+1)),Z[N]*N)
  check(f'mean {sign} {N}',sum(sign**(l-1)*x**l*Z[N-l] for l in range(1,N+1)),w@occ)
  fw=w@(occ[:,:-1]*(1+sign*occ[:,1:]));bw=w@(occ[:,1:]*(1+sign*occ[:,:-1]))
  check(f'balance {sign} {N}',fw*x[1:],bw*x[:-1])
  check(f'commutator {sign} {N}',fw-bw,w@(occ[:,:-1]-occ[:,1:]))
# Full excitation map by pair annihilation overlaps at fixed total momentum.
K=np.arange(-2,3);M=3
def states(d,M):
 if d==0:yield ();return
 for n in range(M+1):
  for aux in states(d-1,M-n):yield (n,)+aux
rows=list(states(4,M+2));idx={o:i for i,o in enumerate(rows)}
cols=[i for i,o in enumerate(rows) if sum(o)<=M]
for N in (16,64,256):
 pairs={};H=np.zeros((len(rows),len(rows)))
 for i,o in enumerate(rows):
  n=np.insert(o,2,N-sum(o));H[i,i]=n@(K*K)
  for a,b in itertools.product(range(5),repeat=2):
   m=n.copy();coef=m[a];m[a]-=1;coef*=m[b];m[b]-=1
   if coef<=0:continue
   key=(K[a]+K[b],tuple(m))
   pairs.setdefault(key,[]).append((i,np.sqrt(coef)))
 for entries in pairs.values():
  for (i,u),(j,v) in itertools.product(entries,repeat=2):H[i,j]+=u*v/(2*N)
 H-=np.eye(len(rows))*(N-1)/2
 Q=np.zeros_like(H)
 for i,o in enumerate(rows):
  Q[i,i]=np.dot(o,[5,2,2,5])
  for a,b in [(0,3),(1,2)]:
   m=np.array(o);m[a]+=1;m[b]+=1
   if tuple(m) in idx:Q[i,idx[tuple(m)]]=Q[idx[tuple(m)],i]=np.sqrt(m[a]*m[b])
 err=np.linalg.norm((H-Q)[:,cols],2);R[f'norm {N}']=float(err)
 assert err<64*5**4*7**2/np.sqrt(N)
for B in [-1.,0.,1.]:
 A=2.;j=np.arange(50);H=np.diag(2*A*j)+B*(np.diag(j[1:],1)+np.diag(j[1:],-1))
 e,U=np.linalg.eigh(H);E=np.sqrt(A*A-B*B)
 check(f'pair {B}',[e[0],j@(U[:,0]**2)],[E-A,(A/E-1)/2])
# SVG data calibration and all stored path vertices, including line simplification.
def axis(g,k,log):
 samples=[]
 for t in g.select(f'g[id^="{k}tick_"]'):
  if not t.find('text'):continue
  tx=t.find('text').text.strip().replace('−','-')
  if log:
   b,e=tx.split();v=float(e)+(np.log10(float(b.split('×')[0])) if '×' in b else 0.)
  else:v=float(tx)
  samples.append((float(t.find('use')[k]),v))
 return np.poly1d(np.polyfit(*np.array(samples).T,1))
def radial(u,depl):
 if not u:return 0.
 a=1+u*u/2;e=u*np.sqrt(1+u*u/4)
 return u*u/(4*np.pi**2*(a+e))/(e if depl else 1.)
names=['condensate','distinguishability','correlations','bogoliubov']
for name in names:
 file=root/f'figures/ch30-{name}.svg';R[name]=sha(file)
 for i,g in enumerate(BeautifulSoup(file.read_bytes(),'xml').select('g[id^="axes_"]')):
  lx=i and name in ('condensate','bogoliubov');ly=i and name=='condensate'
  X=axis(g,'x',lx);Y=axis(g,'y',ly)
  paths=[p for p in g.select('path[clip-path]') if re.search('#(82c7ff|f4b56a|9cd5b1)',p.get('style',''))]
  assert len(paths)=={'condensate':[2,2],'distinguishability':[2,1],'correlations':[3,1],'bogoliubov':[3,2]}[name][i]
  for j,p in enumerate(paths):
   px,py=np.array(re.findall(r'[-+]?\d*\.?\d+(?:[eE][-+]?\d+)?',p['d']),float).reshape(-1,2).T
   x=X(px);y=Y(py);key=f'{name}{i}{j}'
   if lx:x=10**x
   if name=='condensate':
    if not i and not j:check(key,[min(y),max(y)],[low,high],1e-6);continue
    check(key+' L',x,np.arange(1,5),1e-6)
    ref=np.log10(V[:,j]) if i else V[:,0]/np.arange(1.,5.)**4
   if name=='distinguishability':
    x[np.abs(x-1)<1e-7]=1
    l=(1+x)/2
    ref=np.abs(np.sinc(x/(2*np.pi))) if i else (.5+.5*np.sqrt(1-x*x) if j else -xlogy(l,l)-xlogy(1-l,1-l))
   if name=='correlations':
    if i:ref=1-1.5*np.array([quad(lambda z:1-z*z,min(1,t/2),1)[0] for t in x])
    elif j==2:ref=1-np.array([quad(lambda z:3*z*z*np.sinc(t*z/np.pi),0,1)[0] for t in x])**2
    else:ref=1+(-1)**j*np.exp(-2*np.pi*x*x)
   if name=='bogoliubov':
    ref=np.array([quad(radial,0,t,args=(j==0,),epsabs=1e-12)[0] for t in x]) if i else [x*np.sqrt(1+x*x/4),x,x*x/2][j]
   check(key,y,ref,2e-6)
# Barrier ODE propagated from the origin with arbitrary normalization.
from scipy.integrate import solve_ivp
for k in [.01,1,9,81]:
 radius=1.7
 u,v,moment=solve_ivp(lambda x,Y:[Y[1],k*Y[0],x*k*Y[0]],(0,radius),[0,1,0],method='DOP853',rtol=1e-12,atol=1e-14).y[:,-1]
 a=radius-np.tanh(np.sqrt(k)*radius)/np.sqrt(k)
 check(f'barrier {k}',[radius-u/v,moment/v],[a,a])
with sync_playwright() as p:
    browser=p.chromium.launch(channel='chrome',headless=True)
    R['browser']=browser.version
    pg=browser.new_page(viewport={'width':1440,'height':1000})
    for name in names:
        pg.goto((root/f'figures/ch30-{name}.svg').as_uri())
        pg.locator('svg').screenshot(path=str(dst/f'ch30-review-{name}.png'))
    for width in [1440,390]:
        pg.set_viewport_size(dict(width=width,height=960))
        pg.goto(page.as_uri())
        pg.wait_for_function('window.MathJax && MathJax.startup && MathJax.startup.promise')
        pg.evaluate('MathJax.startup.promise')
        state=pg.evaluate("""()=>[document.querySelectorAll('mjx-container').length,document.querySelectorAll('mjx-merror,[data-mjx-error]').length,document.documentElement.scrollWidth-innerWidth,document.querySelectorAll('details').length,[...document.images].filter(i=>!i.naturalWidth).length]""")
        R[str(width)]=state
        assert state[0]>=600 and state[1:]==[0,0,7,0],state
    browser.close()
assert sha(page)==R['html']
out=json.dumps(R,indent=2)
(dst/f"ch30-review-{R['html'][:8]}.json").write_text(out,'utf8')
print(out)





