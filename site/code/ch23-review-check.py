"""Independent C23 mathematical, numerical and SVG checks."""
import hashlib,json,re,itertools as it,sys
from pathlib import Path
from fractions import Fraction
import numpy as np,scipy,bs4
from scipy.integrate import quad
from scipy.special import erfc
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
dst=root/'research'
page=root/'chapters/ch23.html'
sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
R=dict(html=sha(page),python=sys.version,numpy=np.__version__,scipy=scipy.__version__)
def check(key,x,tol=2e-11):
    R[key]=float(np.max(np.abs(x)))
    assert R[key]<tol,(key,R[key])
tags=re.findall(r'\\tag\{23\.(\d+)\}',page.read_text('utf8'))
assert list(map(int,tags))==list(range(1,31))
R['tags']=len(tags)
rng=np.random.default_rng(2362)
def rand(m,n):return rng.normal(size=(m,n))+1j*rng.normal(size=(m,n))
adj=lambda z:z.conj().T
unit=lambda v:v/np.linalg.norm(v)
def proj(v):return np.outer(v,v.conj())
def orth(m,n):return np.linalg.qr(rand(m,n))[0]
def reduceB(v):return [email omitted]()
for m,n in [(3,5),(7,4),(4,4)]:
    v=unit(rand(m,n))
    U,d,H=np.linalg.svd(v,full_matrices=False)
    check(f'Schmidt {m}',[email omitted](d)@H-v)
    check(f'marginal {m}',reduceB(v)[email omitted](d*d)@H.conj())
    K=orth(3*m,m).reshape(3,m,m)
    check(f'Kraus {m}',sum(reduceB(k@v) for k in K)-reduceB(v))
    V=orth(9,len(d))@np.diag(d)@H
    u=(V@adj(H)/d).conj()
    check(f'ensemble completeness {m}',adj(u)@u-np.eye(len(d)))
    check(f'ensemble realization {m}',(u@U.T).conj()@v-V)
    phi=unit(rand(len(d),1)[:,0])
    P=1/np.sum(np.abs(phi/d)**2)
    lmin=lambda p:np.linalg.eigvalsh(np.diag(d*d)-p*proj(phi))[0]
    check(f'positive boundary {m}',lmin(P))
    assert lmin(1.01*P)<0
for k in [1,2,5,25,150]:
    t=sum(Fraction(1,2**j) for j in range(1,k+1))
    assert t/k==Fraction(2**k-1,2**k*k)
R['finite steering truncations']=[1,2,5,25,150]
I=np.eye(2)
X=np.array([[0,1],[1,0]])
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1,-1])
S=unit(np.array([0.,1.,-1.,0.]))
kron=np.kron
check('singlet',np.array([[S@kron(a,b)@S for a in [X,Y,Z]] for b in [X,Y,Z]])+np.eye(3))
comm=lambda a,b:a@b-b@a
def chsh(a,b,c,d):return kron(a,c+d)+kron(b,c-d)
C=chsh(Z,X,(X+Z)/np.sqrt(2),(Z-X)/np.sqrt(2))
check('CHSH spectrum',np.linalg.eigvalsh(C)-2*np.sqrt(2)*np.array([-1.,0,0,1]))
check('CHSH saturation',C@S+np.sqrt(8)*S)
check('white mixture',np.trace(C@(.75*proj(S)+np.eye(4)/16))+3/np.sqrt(2))
for q in range(4):
    a,b,c,d=[orth(3,3) for _ in range(4)]
    a,b,c,d=[[email omitted]([-1,1,1])@adj(z) for z in [a,b,c,d]]
    V=chsh(a,b,c,d)
    check(f'CHSH square {q}',V@V-4*np.eye(9)+kron(comm(a,b),comm(c,d)))
    A,B,G,H=kron(a,np.eye(3)),kron(b,np.eye(3)),kron(np.eye(3),c),kron(np.eye(3),d)
    t=np.sqrt(2)+1
    forms=[t*(A-G)+B-H,t*(A-H)-B-G,t*(B-G)+A+H,t*(B+H)-A-G]
    check(f'Cirelson p95 {q}',V-(A@A+B@B+G@G+H@H)/np.sqrt(2)+sum(f@f for f in forms)/(8*t))
    v=unit(rand(3,1)[:,0])
    M=rand(3,3);M=M+adj(M)
    J=np.diag([.7,.4,.2])
    check(f'match {q}',M@J-J@(J@[email omitted](J)).T)
    coeff=a@b.T/np.sqrt(3)
    N=b@(adj(a)@M@a).T@adj(b)
    check(f'moving match {q}',M@coeff-coeff@N.T)
assert {i*(k+l)+j*(k-l) for i,j,k,l in it.product([-1,1],repeat=4)}=={-2,2}
R['selected products']=[]
for x,y in it.product(range(2),repeat=2):
    pairs=[(r,r*(-1)**(i*j)) for i,j in it.product(range(2),repeat=2) for r in [-1,1] if (i,j)==(x,y)]
    assert len(pairs)==2 and tuple(map(sum,zip(*pairs)))==(0,0)
    R['selected products'].append(sum(a*b for a,b in pairs)/2)
for p in [.013,.25,.5,.82]:
    check(f'plus steering {p}',np.array([np.sqrt(1-p),np.sqrt(p)])@np.diag(np.sqrt([p,1-p]))-np.sqrt(p*(1-p)))
for angle in [.3,1.7,4.]:
    v=unit(np.array([1.,0.,0.,np.exp(1j*angle)]))
    check(f'phase {angle}',[v.conj()@kron(X,X)@v-np.cos(angle),v.conj()@kron(X,Y)@v-np.sin(angle)])
e0=np.array([1.,0,0,0]);e1=kron(np.array([.5,np.sqrt(.75)]),np.array([.5,np.sqrt(.75)]))
joint=np.vstack([e0,e1])/np.sqrt(2)
check('trace norm',sum(np.linalg.svd(joint@adj(joint)-I/2,compute_uv=False))-.25)
for d in [1,3]:
    val=quad(lambda x:np.exp(-x*x)*x**(d-1),np.sqrt(d),np.inf,epsabs=1e-14)[0]/quad(lambda x:np.exp(-x*x)*x**(d-1),0,np.inf,epsabs=1e-14)[0]
    R[f'tail {d}D']=val
    check(f'tail formula {d}',val-erfc(np.sqrt(d))-(2*np.sqrt(3/np.pi)*np.exp(-3) if d==3 else 0))
# Direct coordinate-space quadrature of a sampled bipartite state and its two derivative arrays.
for r in [0,np.log(2),-.61]:
    s,t=np.exp(r),np.exp(-r)
    x,w=np.polynomial.legendre.leggauss(196);x*=13;w*=13
    a,b=np.meshgrid(x,x,indexing='ij')
    u=(a+b)/np.sqrt(2);v=(a-b)/np.sqrt(2)
    z=np.exp(-u*u/(4*s*s)-v*v/(4*t*t))*np.sqrt(np.outer(w,w)/(2*np.pi*s*t))
    F=np.stack([a,1j*(u/s**2+v/t**2)/np.sqrt(8),b,1j*(u/s**2-v/t**2)/np.sqrt(8)])*z
    F=F.reshape(4,-1)
    cov=(F.conj()@F.T).real
    check(f'norm {r}',np.sum(z*z)-1)
    check(f'pure covariance {r}',cov@kron(I,1j*Y)@cov-kron(I,1j*Y)/4)
    check(f'purity {r}',np.linalg.norm(z.T@z)**2-1/np.cosh(2*r))
    check(f'energy {r}',(cov[1,1]+cov[3,3])/2-np.cosh(2*r)/4)
    check(f'conditional {r}',np.linalg.det(cov[:2,:2]-cov[:2,2:]@np.linalg.inv(cov[2:,2:])@cov[2:,:2])-1/(4*np.cosh(2*r)**2))
    for c in [-2.,0.,2.]:
        f=np.array([1,c,-1,c]);g=np.array([1,c,-1,-c])
        check(f'matched {r} {c}',f@cov@f-2*t*t-c*c/(2*s*s))
        check(f'unmatched {r} {c}',g@cov@g-2*t*t-c*c/(2*t*t))
# For the sampled r=log 2 state (real correlated Gaussian), differentiate the output shear.
s,t=2.,.5
a,b=np.meshgrid(x,x,indexing='ij')
def wave(a,b):
    return np.exp(-(a+b)**2/(8*s*s)-(a-b)**2/(8*t*t))/np.sqrt(2*np.pi*s*t)
base=wave(a,b)
def dQ(a,b):return (-(a+b)/(4*s*s)+(a-b)/(4*t*t))*wave(a,b)
for g in [-1.7,.4,2.]:
    noise=((b+g*a)/g-a)*base
    eps=1.e-7
    dx_U=wave(a+1j*eps,b+g*a-g*(a+1j*eps)).imag/eps
    dx=wave(a+1j*eps,b).imag/eps
    kick=dx_U-dx
    check(f'pointer kick {g}',kick+g*dQ(a,b))
    V=np.outer(w,w)
    check(f'pointer noise {g}',np.sum(V*noise**2)-17/8/g**2)
    check(f'pointer disturbance {g}',np.sum(V*kick**2)-17*g*g/32)
rhow=wave(a,b)*np.sqrt(np.outer(w,w))
A0=(1/s**2+1/t**2)/8
B0=(1/t**2-1/s**2)/4
kernel=np.exp(-A0*(a*a+b*b)+B0*B0*(a+b)**2/(8*A0))*np.sqrt(np.pi/(2*A0))/(2*np.pi*s*t)
check('kernel',rhow.T@rhow-kernel*np.sqrt(np.outer(w,w)))
cond=w*wave(1.,x)**2;cond/=cond.sum()
check('conditioned mean',x@cond-15/17)
check('conditioned variance',(x-x@cond)**2@cond-8/17)
for s in [.5,2]:
    for p in [0,.8,2.]:
        val=quad(lambda u:np.exp(-u*u/(4*s*s))*np.cos(p*u),-np.inf,np.inf,epsabs=1e-12,epsrel=1e-12)[0]/((2*np.pi*s*s)**.25*np.sqrt(2*np.pi))
        check(f'Fourier s={s} p={p}',val-(2*s*s/np.pi)**.25*np.exp(-s*s*p*p))
# Rates on arbitrary binary tables and setting-independent deterministic extrema
for _ in range(50):
    P=rng.random((2,2));P/=P.sum()
    assert abs(np.array([1,-1])@[email omitted]([1,-1])-(4*P[0,0]-2*P[0].sum()-2*P[:,0].sum()+1))<1e-14
R['binary tables']=50
R['sources']={f.name:sha(f) for f in dst.glob('ch23-review-*.png') if f.stem[-1].isdigit()}
def svg(name):
    p=root/f'figures/ch23-{name}.svg'
    R[name]=sha(p)
    doc=bs4.BeautifulSoup(p.read_bytes(),'xml')
    for i,ax in enumerate(doc.select('g[id^="axes_"]')):
        rect=doc.select('clipPath rect')[i]
        x,y,w,h=[float(rect[k]) for k in ['x','y','width','height']]
        paths=[p for p in ax.select('path[clip-path]') if 'stroke-width: 1.5' in p['style']]
        assert len(paths)==(2 if name=='covariance' and i else 3)
        for j,p in enumerate(paths):
            xx,yy=np.array(re.findall(r'[-+]?\d+(?:\.\d+)?(?:e[-+]?\d+)?',p['d']),float).reshape(-1,2).T
            key=f'{name} {i},{j}'
            if name=='covariance' and not i:
                r=[0,.75,1.5][j]
                a=7.2*(xx-x)/w-3.6;b=3.6-7.2*(yy-y)/h
                f=lambda a,b:((a+b)**2*np.exp(-2*r)+(a-b)**2*np.exp(2*r))/2
                check(key,f(a,b)-1,2e-6)
                check(key+' chord',f((a[1:]+a[:-1])/2,(b[1:]+b[:-1])/2)-1,.04)
                continue
            if name=='covariance':
                ticks=[float(t.use['y']) for t in ax.select('g[id^="ytick_"]')[:3]]
                fn=lambda t:ticks[1]+(-1)**j*(ticks[0]-ticks[1])*np.log10(np.cosh(4*t))
            elif not i:
                fn=lambda t:y+h*(1.07-[-np.cos(np.pi*t),-1+2*t,-np.cos(np.pi*t)/3][j])/2.14
            else:
                fn=lambda t:y+h*(3.05-[2*(np.cos(np.pi*t/2)+np.sin(np.pi*t/2)),2.,np.sqrt(8)][j])/1.2
            t=(xx-x)/w
            check(key,yy-fn(t),6e-6)
            grid=np.linspace(0,1,60001)
            check(key+' chord',np.interp(grid,t,yy)-fn(grid),.8)
for name in ['bell','covariance']:svg(name)
with sync_playwright() as p:
    browser=p.chromium.launch(channel='chrome',headless=True)
    R['browser']=browser.version
    pg=browser.new_page(viewport={'width':1440,'height':1000})
    for name in ['bell','covariance']:
        pg.goto((root/f'figures/ch23-{name}.svg').as_uri())
        pg.locator('svg').screenshot(path=str(dst/f'ch23-review-{name}.png'))
    for width in [1440,390]:
        pg.set_viewport_size(dict(width=width,height=960))
        pg.goto(page.as_uri())
        pg.wait_for_function('window.MathJax && MathJax.startup && MathJax.startup.promise')
        pg.evaluate('MathJax.startup.promise')
        state=pg.evaluate("""()=>[document.querySelectorAll('mjx-container').length,document.querySelectorAll('mjx-merror,[data-mjx-error]').length,document.documentElement.scrollWidth-innerWidth,document.querySelectorAll('details').length,[...document.images].filter(i=>!i.naturalWidth).length]""")
        R[str(width)]=state
        assert state[0]>=445 and state[1:]==[0,0,7,0],state
    browser.close()
assert sha(page)==R['html']
out=json.dumps(R,indent=2)
(dst/f"ch23-review-{R['html'][:8]}.json").write_text(out,'utf8')
print(out)


