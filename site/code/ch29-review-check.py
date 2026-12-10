"""Run from any directory. Independent Chapter 29 tests. No import from author."""
import hashlib, json, re, sys, itertools as it, math
from pathlib import Path
import numpy as np
import scipy, bs4
from scipy.special import roots_legendre
from scipy.linalg import expm
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
page=root/'chapters/ch29.html'
dst=root/'research'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
report=dict(sha256=sha(page),python=sys.version,numpy=np.__version__,scipy=scipy.__version__)
tags=re.findall(r'\\tag\{29\.(\d+)\}',page.read_text('utf8'))
assert list(map(int,tags))==list(range(1,len(tags)+1))
report['tags']=len(tags)
def check(key,x,limit=1e-11):
    report[key]=float(np.max(np.abs(x)))
    assert report[key]<limit,(key,report[key])
def svg(name):
    path=root/f'figures/ch29-{name}.svg'
    report[name+' sha256']=sha(path)
    return bs4.BeautifulSoup(path.read_bytes(),'xml')
def rect(s,k):
    r=s.select('clipPath rect')[k]
    return [float(r[a]) for a in ('x','y','width','height')]
def xy(tag):
    return [float(tag[a]) for a in ('x','y')]
def points(tag):
    return np.array([float(v) for v in re.findall(r'[-+]?\d+(?:\.\d+)?(?:e[-+]?\d+)?',tag['d'])]).reshape(-1,2)
s=svg('ring')
x,y,w,h=rect(s,0)
ring=[]
for L in range(1,7):
    B=range(2**L)
    C=np.zeros((L,len(B),len(B)))
    for j,b in it.product(range(L),B):
        if b>>j&1:C[j,b^(1<<j),b]=(-1)**((b%2**j).bit_count())
    for j,k in it.product(range(L),repeat=2):
        assert not (C[j]@C[k]+C[k]@C[j]).any()
        assert np.array_equal(C[j]@C[k].T+C[k].T@C[j],np.eye(len(B))*(j==k))
    if L<3:continue
    for N in range(L+1):
        basis=[b for b in B if b.bit_count()==N]
        H=np.zeros((len(basis),len(basis)))
        for j,b in it.product(range(L),basis):
            c=b^(1<<j)^(1<<((j+1)%L))
            if c in basis:H[basis.index(b),basis.index(c)]-=1
        E=np.linalg.eigvalsh(H)
        e=-2*np.cos((2*np.arange(L)+(1-N%2))*np.pi/L)
        check(f'ring {L},{N}',E-sorted(map(sum,it.combinations(e,N))))
        if L==6:ring.extend((N,v) for v in E)
for parity,color in enumerate(['#82c7ff','#f4b56a']):
    data=sorted(xy(u) for u in s.select('g[clip-path] use') if color in u.get('style',''))
    target=sorted([x+w*(n+.5+.09*(2*parity-1))/7,y+h*(4.5-v)/9] for n,v in ring if n%2==parity)
    assert len(data)==32
    check('ring SVG '+color,np.subtract(data,target),2e-6)
def continuum(order):
    z,q=roots_legendre(order)
    v=z+2
    t=np.tanh(v/2)**-1
    weight=np.outer(q*v,q*v)/(4*np.pi**2)
    prod=np.outer(t,t)
    out=[]
    for a in 2**np.arange(7):
        d=a*np.sinc(a*np.subtract.outer(v,v)/np.pi)
        b=a*np.sinc(a*np.add.outer(v,v)/np.pi)
        out.append(np.sum(weight*((prod-1)*d*d+(prod+1)*b*b))/a)
    return np.array(out+[np.dot(q,v*v*(t*t-1))/(4*np.pi)])
res=continuum(224)
report['continuum and bulk']=res.tolist()
check('Gauss orders 160 vs 224',res-continuum(160))
s=svg('kernels')
x,y,w,h=rect(s,0)
paths=[p for p in s.select('path[clip-path]') if any(c in p['style'] for c in ['#82c7ff','#f4b56a'])]
for p,shift in zip(paths[:2],[-2,2]):
    xx,yy=points(p).T
    t=1+2*(xx-x)/w
    f=lambda u:y+h*(1-np.sinc(8*(u+shift)/np.pi)**2/1.08)
    check('vertex '+str(shift),yy-f(t),5e-6)
    a=np.linspace(1,3,50001)
    check('polyline in points '+str(shift),np.interp(a,t,yy)-f(a),1)
x,y,w,h=rect(s,1)
ticks=s.select('#axes_2 g[id^="ytick_"]')
scale=np.polyfit([float(t.text) for t in ticks],[xy(t.use)[1] for t in ticks],1)
xx,yy=points(paths[2]).T
check('log x',xx-x-w*np.log10(2**np.arange(7)/.8)/2,1e-6)
check('variance y',np.r_[yy,points(paths[3])[0,1]]-np.polyval(scale,res),2e-5)
check('symbols',np.array([xy(u) for u in s.select('#axes_2 g[clip-path] use')])-points(paths[2]),1e-6)
# Integrate squared velocity and strain on a finite interval, retaining all excursions from n<=2.
a=.83
v=np.array([1.,3.])
b=np.diag(np.sqrt(np.arange(1,6)),1)
A=np.array([np.kron(b,np.eye(6)),np.kron(np.eye(6),b)])
z,q=roots_legendre(48)
K=U=0
for u,r in zip((1+z)*a/2,q*a/2):
    vel=sum(-1j*np.sqrt(j/np.pi)*np.sin(j*u)*(m-m.T) for m,j in zip(A,v))
    strain=sum(np.sqrt(j/np.pi)*np.cos(j*u)*(m+m.T) for m,j in zip(A,v))
    K+=.5*r*vel@vel
    U+=.5*r*strain@strain
D=a*np.sinc(a*np.subtract.outer(v,v)/np.pi)
S=a*np.sinc(a*np.add.outer(v,v)/np.pi)
W=np.outer(v,v)/np.pi**2
for idx,m in enumerate([np.array([.25,.5]),np.zeros(2)]):
    prob=np.kron(*[np.array([1-n+n*n,n-2*n*n,n*n,0,0,0]) for n in m])
    E=K+U
    mean=[email omitted]()
    var=prob@(E@E).diagonal()-mean**2
    check('mean '+str(idx),mean-a/np.pi*np.dot(v,m+.5))
    check('variance '+str(idx),var-np.sum(W*(D**2*np.outer(m,1+m)+.5*S**2*(np.outer(m,m)+np.outer(1+m,1+m)))))
    K1=K-np.diag(np.diag(K));U1=U-np.diag(np.diag(U))
    # Only simultaneous two-mode changes for BHJ cross term.
    mask=np.fromfunction(lambda i,j:(i//6!=j//6)&(i%6!=j%6),K.shape)
    T=K1*mask;V=U1*mask
    check('mixed '+str(idx),prob@(T@V+V@T).diagonal()+W[0,1]*(D[0,1]**2-S[0,1]**2)/2)
    report['direct variance '+str(idx)]=float(var.real)
report['correlated product vs factorized']=[(1+9)/2,2*2]
for det in [0,2.,100.]:
    for t in [.01,np.pi,100.]:
        H=np.array([[det/2,1j],[-1j,-det/2]])
        nu=np.hypot(det/2,1)
        check(f'Rabi {det},{t}',abs(expm(-1j*t*H)[0,1])**2-(np.sin(nu*t)/nu)**2)
# Direct count and energy tests for correlated occupations and both statistics.
D0=np.diag(np.sqrt(v/np.pi))
CA=D0@D@D0
CB=D0@S@D0
window=(D-S)/np.pi
for kind,states in [('correlated',[(0,0),(1,1)]),('fixed',[(2,0),(0,2)])]:
    occ=np.array(states,dtype=float)
    joint=occ.T@occ/2
    cov=joint-np.outer(occ.mean(axis=0),occ.mean(axis=0))
    indices=[6*i+j for i,j in states]
    def diagvar(op):
        return (op@op).diagonal()[indices].mean()-op.diagonal()[indices].mean()**2
    def parts(n):
        i,j=n
        return CA[0,1]**2*(i+j+2*i*j)+CB[0,1]**2*(1+i+j+2*i*j)+sum(np.diag(CB)**2*(n*n+n+1)/2)
    check(kind+' energy',diagvar(E)-np.diag(CA)@[email omitted](CA)-np.mean([parts(n) for n in occ]))
    count=sum(window[i,j]*A[i].T@A[j] for i,j in it.product(range(2),repeat=2))
    check(kind+' number',diagvar(count)-np.diag(window)@[email omitted](window)-window[0,1]**2*(occ.sum(axis=1).mean()+2*joint[0,1]))
car=np.array([[[0.,1.],[0.,0.]],[[1.,0.],[0.,-1.]]])
ferm=[np.kron(car[0],np.eye(2)),np.kron(car[1],car[0])]
count=sum(window[i,j]*ferm[i].T@ferm[j] for i,j in it.product(range(2),repeat=2))
for b in it.product(range(2),repeat=2):
    k=b[0]*2+b[1]
    check(f'fermion count {b}',(count@count)[k,k]-count[k,k]**2-window[0,1]**2*(b[0]-b[1])**2)
from fractions import Fraction
rng=np.random.default_rng(35001)
def zrand(shape):return rng.normal(size=shape)+1j*rng.normal(size=shape)
u=np.linalg.qr(zrand((3,3)))[0]
for N in [2,3]:
    T=np.linalg.matrix_power(np.eye(1),1)
    for _ in range(N):T=np.kron(T,u)
    for anti in [True,False]:
        tuples=list((it.combinations if anti else it.combinations_with_replacement)(range(3),N))
        def ket(labels):
            out=np.zeros(3**N)
            for seq in sorted(set(it.permutations(labels))):
                sign=(-1)**sum(seq[i]>seq[j] for i,j in it.combinations(range(N),2)) if anti else 1
                out[np.ravel_multi_index(seq,(3,)*N)]=sign
            return out/np.linalg.norm(out)
        M=np.stack(list(map(ket,tuples))).T
        def amplitude(r,c):
            m=u[np.ix_(r,c)]
            if anti:return np.linalg.det(m)
            per=sum(math.prod(m[i,j] for i,j in enumerate(p)) for p in it.permutations(range(N)))
            return per/math.sqrt(math.prod(math.factorial(a.count(k)) for a in [r,c] for k in range(3)))
        check(f'tensor power {N} anti={anti}',M.T@[email omitted]([[amplitude(r,c) for c in tuples] for r in tuples]))
for d in range(1,12):
    for m in range(1,d+1):
        for N in range(9):
            v=Fraction(math.comb(m+N-1,N),math.comb(d+N-1,N))
            assert v==math.prod(Fraction(m+i,d+i) for i in range(N))
            assert 0<=math.log(v/Fraction(m,d)**N)<=N*(N-1)*(1/m+1/d)/2+1e-14
report['exact count cases']=66*9
# Two finite modes in three spatial cells. Represent the compressed energy also on the symmetric tensor square.
R=u[:,:2]
G=np.array([[2.,-1,3],[-1,.5,7],[3,7,4]])
field=np.einsum('ij,jkl->ikl',R,A)
adj=lambda x:x.conj().T
rho=[adj(f)@f for f in field]
K=R@adj(R)
normal=sum(G[i,j]*adj(field[i])@adj(field[j])@field[j]@field[i] for i,j in it.product(range(3),repeat=2))/2
raw=sum(G[i,j]*(rho[i]@rho[j]-K[i,j]*adj(field[i])@field[j]) for i,j in it.product(range(3),repeat=2))/2
I=[12,7,2]
check('self term',(normal-raw)[np.ix_(I,I)])
S2=np.array([[1,0,0],[0,1/np.sqrt(2),0],[0,1/np.sqrt(2),0],[0,0,1]])
T=np.kron(R,R)@S2
check('compressed pair',normal[np.ix_(I,I)]-adj(T)@np.diag(G.ravel())@T)
def herm(shape):
    z=zrand(shape+(3,3))
    return z+z.conj().swapaxes(-1,-2)
E,H=herm((2,3))
D,F=herm((2,3,3))
for d in [D,F]:d[2,2]=-d[0,0]-d[1,1]
def curl(d):return np.stack([d[i,j]-d[j,i] for i,j in [(1,2),(2,0),(0,1)]])
def cross(a,b):return np.stack([a[i]@b[j]-a[j]@b[i] for i,j in [(1,2),(2,0),(0,1)]])
def flux(a,b):return cross(a,b)-cross(b,a)
def stress(a):
    return np.array([[a[i]@a[j]+a[j]@a[i]-(i==j)*sum(a@a) for j in range(3)] for i in range(3)])
de,dh=curl(F),-curl(D)
check('Poynting',sum(de@E+E@de+dh@H+H@dh)+sum((flux(D[i],H)+flux(E,F[i]))[i] for i in range(3)))
check('stress',flux(de,H)+flux(E,dh)-sum((stress(E+D[i])-stress(E-D[i])+stress(H+F[i])-stress(H-F[i]))[:,i]/2 for i in range(3)))
# Six Cartesian directions integrate quadratic polynomials exactly after spherical normalization.
powers=[]
for n in np.r_[np.eye(3),-np.eye(3)]:
    rad=n[:,None,None]*sum(n[:,None,None]*E)-E
    magnetic=cross(E,n[:,None,None]*np.eye(3))
    powers.append(sum(n[:,None,None]*flux(rad,magnetic))/2)
check('radiation',np.mean(powers,axis=0)-2*sum(E@E)/3)
with sync_playwright() as p:
    browser=p.chromium.launch(channel='chrome',headless=True)
    report['browser']=browser.version
    pg=browser.new_page(viewport={'width':1440,'height':1000})
    for name in ['ring','kernels']:
        pg.goto((root/f'figures/ch29-{name}.svg').as_uri())
        pg.locator('svg').screenshot(path=str(dst/f'ch29-review-{name}.png'))
    for width in [1440,390]:
        pg.set_viewport_size(dict(width=width,height=960))
        pg.goto(page.as_uri())
        pg.wait_for_function('window.MathJax && MathJax.startup && MathJax.startup.promise')
        pg.evaluate('MathJax.startup.promise')
        state=pg.evaluate("""()=>[document.querySelectorAll('mjx-container').length,document.querySelectorAll('mjx-merror,[data-mjx-error]').length,document.documentElement.scrollWidth-innerWidth,document.querySelectorAll('details .solution').length,[...document.images].filter(i=>!i.naturalWidth).length]""")
        report[str(width)]=state
        assert state[0]>900 and state[1:]==[0,0,6,0],state
    browser.close()
assert sha(page)==report['sha256']
report['source zooms']={f.name:sha(f) for f in dst.glob('ch29-review-eq*.png')}
output=json.dumps(report,indent=2)
(dst/('ch29-review-'+sha(page)[:8]+'.json')).write_text(output,'utf8')
print(output)


