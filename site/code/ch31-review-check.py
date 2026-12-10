"""Independent C31 review using exterior-power compounds and Gram checks."""
import scipy,numpy as np,hashlib,platform,json,re,itertools
from scipy.linalg import expm
from scipy.optimize import brentq
from pathlib import Path
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1];dst=root/'research';page=root/'chapters/ch31.html'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
R=dict(html=sha(page),python=platform.python_version(),numpy=np.__version__,scipy=scipy.__version__)
def check(label,x,y,tol=1e-10):
 v=float(np.max(abs(np.asarray(x)-np.asarray(y))));R[label]=v
 assert v<tol,(label,v)
ev=np.linalg.eigvalsh
def wedge(h,N):
 # one-body sum via exact linear coefficient of minors at identity
 m=len(h);basis=list(itertools.combinations(range(m),N));T=np.zeros((len(basis),len(basis)),complex)
 I=np.eye(m)
 for j,col in enumerate(basis):
  for r in range(N):
   A=I[:,col].astype(complex);A[:,r]=h[:,col[r]]
   T[:,j]+=np.linalg.det(A[np.array(basis)])
 return T,np.array([[int(2*i in b)+int(2*i+1 in b) for i in range(m//2)] for b in basis])
def hub(h,N,U):
 T,n=wedge(np.kron(h,np.eye(2)),N);return T+np.diag((n==2)@np.array(U)),T,n
H,T,n=hub(np.array([[0,-.05,0],[-.05,0,-.05],[0,-.05,0]]),3,[1]*3)
check('trimer',ev(H)[:8],[-.0148525769891]*2+[-.0049752469181]*2+[0]*4)
check('trimer norm',np.linalg.norm(T,2),np.sqrt(.02))
P=(n==1).all(1);K=-(T@T)[np.ix_(P,P)]
check('trimer projected',ev(K),[-.015]*2+[-.005]*2+[0]*4)
for t in [.01,.1,1.,2j]:
 H,T,n=hub(np.array([[0,-t],[-np.conj(t),0]]),2,[1,1])
 G=8*abs(t)**2/(np.sqrt(1+16*abs(t)**2)+1)
 check('dimer '+str(t),ev(H),[-G,0,0,0,1,1+G])
 w,U=np.linalg.eigh(H);p=np.sum(abs(U[(n==2).any(1),0])**2)
 check('double '+str(t),p,(1-1/np.sqrt(1+16*abs(t)**2))/2)
 assert 0<=4*abs(t)**2-G<=16*abs(t)**4
# Demonstrate lack of Hermiticity of unamended hypothesis.
R['counterexample']=np.sort(np.linalg.eigvals([[0,-1.9],[.1,1]])).tolist()
assert min(R['counterexample'])>0
rng=np.random.default_rng(310042);ratios=[]
for m in (1,3,5):
 for scale in (0,.02,.25,.499):
  X=rng.normal(size=(9,9))+1j*rng.normal(size=(9,9));X=X+X.conj().T;X[:m,:m]=0
  X*=scale/np.linalg.norm(X,2);d=np.linspace(1,3,9-m);H=X+np.diag(np.r_[np.zeros(m),d])
  e,W=np.linalg.eigh(H);K=-(X[:m,m:]/d)@X[m:,:m]
  assert e[m-1]<1-scale and e[m]>=1-scale-1e-13
  err=max(abs(e[:m]-ev(K)));leak=max(np.linalg.norm(W[m:,:m],axis=0)/np.linalg.norm(W[:m,:m],axis=0))
  assert err<=scale**3/(1-scale)**2+1e-13 and leak<=scale/(1-scale)+1e-13
  if scale:ratios.append([err*(1-scale)**2/scale**3,leak*(1-scale)/scale])
R['projection ratios']=np.max(ratios,axis=0).tolist()
# Full shared ligand by exterior square, distinct channel by two-channel tensor hopping.
def ratio(t,j):
 if j==0:
  H,_,_=hub(np.array([[0,0,-t],[0,0,-t],[-t,-t,3]]),2,[8,8,4]);e=ev(H);gap=e[1]-e[0]
  return gap/(4*t**4/9*(1/8+2/10))
 h=np.array([[0,-t],[-t,3]]);u=np.eye(2);a=np.kron(h,u)+np.kron(u,h)
 def bottom(D):
  b=a.copy();b[3,3]=D;return ev(b)[0]
 return (bottom(7)-bottom(9))/(-4*t**4/9*(1/7-1/9))
for j in [0,1]:
 for t in [.06,.11,.2]:
  g=3;rho=g/(4*[2*np.sqrt(2),2][j]);bound=g/2*(t/rho)**6/(1-(t/rho)**2)
  assert abs(ratio(t,j)-1)*4*t**4/9*[1/8+.2,1/7-1/9][j]<bound
# Arbitrary MBZ representatives. Project the adjacency between even and odd cosets.
A=np.array([0,2,4,6]);B=A+1;k=np.pi/4*np.array([4,1,6,3])
C=(np.abs((A[:,None]-B[None,:]+4)%8-4)==1).astype(float)
f=np.exp(1j*A[:,None]*k)/2;g=np.exp(-1j*B[:,None]*k)/2
check('coset',f.T@C@g,np.diag(2*np.cos(k)))
# Finite spin tensor products and pair cutoff.
def spins(S):
 m=np.arange(S,-S-1,-1);a=np.diag(np.sqrt((S-m[1:])*(S+m[1:]+1)),1)
 return (a+a.T)/2,(a-a.T)/2j,np.diag(m)
def embed(A,j,N):
 return np.kron(np.kron(np.eye(2**j),A),np.eye(2**(N-j-1)))
def Heis(N,edges):
 return sum(embed(s,i,N)@embed(s,j,N) for i,j in edges for s in spins(.5))
for N in (3,4,6):
 H=Heis(N,[(i,(i+1)%N) for i in range(N)])
 assert ev(H)[0]>=-N*.5-1e-12
 if N%2==0:assert ev(H)[0]<=-N/4+1e-12
 if N==4:
  v=np.eye(16)[[5,6,9,10,3,12]]
  a=(v[0]+v[3]-v[1]-v[2])/2;b=(v[0]+v[3]-v[4]-v[5])/2
  check('RVB',[a@b,np.linalg.norm(H@(a+b)+2*(a+b)),np.linalg.norm(H@(a-b))],[.5,0,0])
for S in (.5,1,1.5,2,3):
 h=sum(np.kron(s,s) for s in spins(S));D=int(2*S+1)
 for K in range(D-1):
  # second oscillator in descending local (ascending global) order
  I=[r*D+D-1-s for r in range(K+1) for s in range(K+1)]
  a=np.diag(np.sqrt(np.arange(1,K+1)),1);q=np.kron(a,a)
  x=np.arange(K+1);Q=S*(q+q.T+np.diag((x[:,None]+x).ravel()-S))
  assert np.linalg.norm(h[np.ix_(I,I)]-Q,2)<=3*K*K+2*K+1e-12
# Measure the dressed transition in the exact electronic basis.
for t in [.01,.4,2.]:
 H,T,n=hub(np.array([[0,-t],[-t,0]]),2,[1.,1.])
 eig,V=np.linalg.eigh(H);gs=V[:,0]
 Sz,_=wedge(np.diag([.5,-.5,-.5,.5]),2)
 trip=Sz@gs;triplet_weight=np.linalg.norm(trip)**2
 check(f'dressed {t}',[triplet_weight,np.linalg.norm(H@trip)],[(1+1/np.sqrt(1+16*t*t))/2,0])
# Contract source factors as full four spin operators with a fixed ligand singlet.
pauli=np.array(spins(.5))*2
def dot(i,j):return sum(embed(s,i,4)@embed(s,j,4) for s in pauli)
B=np.kron(np.eye(4),np.array([[0,1,-1,0]]).T/np.sqrt(2))
A=dot(0,2);C=dot(1,3);D=4*Heis(2,[(0,1)]);I=np.eye(16)
for x in (0,.2,.7,1):
 P=((3+x*x)*I+(1-x*x)*A)/4
 Z=B.T@P@(I+C)@B
 check(f'factor {x}',Z,((3+x*x)*np.eye(4)-(1-x*x)*D)/4)
 if 0<x<1:assert np.linalg.norm(P@P-P)>1e-4
# Full spinor model and finite-penalty spectral estimate.
for G in [2.01,10,80]:
 for theta in [0,.5,1.6,np.pi]:
  H=np.block([[G*(np.eye(2)-pauli[2])/2,-1j*np.eye(2)],[1j*np.eye(2),G*(np.eye(2)-np.cos(theta)*pauli[2]-np.sin(theta)*pauli[0])/2]])
  assert np.max(abs(ev(H)[:2]-np.array([-1.,1])*np.cos(theta/2)))<2/(G-2)
# The ideal pair susceptibility as a thermal covariance of the full spin matrices.
for beta in [.1,1.,10.]:
 Z=embed(pauli[2]/2,0,2)+embed(pauli[2]/2,1,2)
 rho=expm(-beta*Heis(2,[(0,1)]));rho/=rho.trace()
 check(f'chi {beta}',beta*np.trace(rho@Z@Z),2*beta/(np.exp(beta)+3))
# Midpoint mesh reduced by independent reflection of each coordinate.
def mid(d,L):
 x=np.cos((2*np.arange(L//2)+1)*np.pi/L)/d
 y=x
 for j in range(1,d):y=np.add.outer(y,x)
 w=np.sqrt((1-y)*(1+y));return [w.mean(),(.5/w-.5).mean()]
check('2d',mid(2,800),[.842052580210,.196147433558],1e-11)
check('3d',mid(3,160),[.902841996738,.078349071724],1e-11)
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

names=['dimer','ligand','spinwave']
for name in names:
 file=root/f'figures/ch31-{name}.svg';R[name]=sha(file)
 soup=BeautifulSoup(file.read_bytes(),'xml')
 R[name+' labels']=list(t.text for t in soup.select('text') if ' / ' in t.text or 'ligand hopping' in t.text)
 for i,g in enumerate(soup.select('g[id^="axes_"]')):
  X=axis(g,'x',i and name=='spinwave');Y=axis(g,'y',i and name=='dimer')
  paths=[p for p in g.select('path[clip-path]') if re.search('#(5ed8cc|f6c86d|ef96a5)',p.get('style',''))]
  assert len(paths)=={'dimer':[2,2],'ligand':[2,2],'spinwave':[1,3]}[name][i],(name,len(paths))
  for j,p in enumerate(paths):
   px,py=np.array(re.findall(r'[-+]?\d*\.?\d+(?:[eE][-+]?\d+)?',p['d']),float).reshape(-1,2).T
   x=X(px);y=Y(py);key=f'{name}{i}{j}'
   if name=='dimer':
    t=np.round(x,3);check(key+' grid',t,x,1e-7)
    gap=8*t**2/(1+np.sqrt(1+16*t*t))
    v=np.log10(16*t**4 if j else gap**2) if i else (1-4*t*t if j else gap/(4*t*t))
   if name=='ligand':
    t=.01+.49*np.rint((x-.01)*149/.49)/149
    if not j:check(key+' grid',t,x,1e-7)
    v=1 if j else [ratio(z,i) for z in t]
   if name=='spinwave':
    if not i:v=np.sqrt(np.maximum(0,1-np.cos(x*np.pi/2)**4))
    else:
     L=np.array([[256,512,1024,2048],[100,200,400,800],[40,80,120,160]])[j]
     check(key+' grid',x,np.log10(L),1e-7)
     v=[mid(j+1,l)[1] for l in L]
   check(key,y,v,5e-6)
with sync_playwright() as p:
    browser=p.chromium.launch(channel='chrome',headless=True)
    R['browser']=browser.version
    pg=browser.new_page(viewport={'width':1440,'height':1000})
    for name in names:
        pg.goto((root/f'figures/ch31-{name}.svg').as_uri())
        pg.locator('svg').screenshot(path=str(dst/f'ch31-review-{name}.png'))
    for width in [1440,390]:
        pg.set_viewport_size(dict(width=width,height=960))
        pg.goto(page.as_uri())
        pg.wait_for_function('window.MathJax && MathJax.startup && MathJax.startup.promise')
        pg.evaluate('MathJax.startup.promise')
        state=pg.evaluate("""()=>[document.querySelectorAll('mjx-container').length,document.querySelectorAll('mjx-merror,[data-mjx-error]').length,document.documentElement.scrollWidth-innerWidth,document.querySelectorAll('details').length,[...document.images].filter(i=>!i.naturalWidth).length]""")
        R[str(width)]=state
        assert state[0]>=600 and state[1:]==[0,0,6,0],state
    browser.close()
assert sha(page)==R['html']
out=json.dumps(R,indent=2)
(dst/f"ch31-review-{R['html'][:8]}.json").write_text(out,'utf8')
print(out)







