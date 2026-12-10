"""Independent tests for C17. Run with Python, Windows Chrome, Playwright, numpy, sympy."""
from pathlib import Path
import platform,hashlib,math,json,xml.etree.ElementTree as ET
import sympy as sy
import numpy as np
from playwright.sync_api import sync_playwright
F=Path(__file__).resolve().parent
root=F.parent
file=root/'chapters/ch17.html'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
out=dict(hash=sha(file),python=platform.python_version(),numpy=np.__version__,sympy=sy.__version__,seed=170017,units='dimensionless; symbolic hbar positive; numerical hbar 1',precision='exact symbolic or binary64/complex128',tolerances='2e-11 absolute for numerical equalities, 0.4 SVG points')
def check(name,a,b):
    err=np.max(np.abs(np.array(a)-np.array(b)))
    assert err<2e-11,(name,err)
    out[name]=float(err)
def zero(name,value):
    assert sy.simplify(sy.expand(value))==0,name
    out[name]='exact zero'
x,h,l,y=sy.symbols('x h l y',positive=True)
u=sy.Function('u')(x)
X=lambda f:x*f
P=lambda f:-sy.I*h*sy.diff(f,x)
def power(op,n,f):
    for _ in range(n): f=op(f)
    return f
def bracket(a,b,f): return (a(b(f))-b(a(f)))/(sy.I*h)
def op(x_power,p_power,d):
    return lambda f:bracket(lambda z:x**x_power*z,lambda z:power(P,p_power,z),f)/d
A,B=op(3,2,6),op(2,3,6)
zero('forced A',A(u)-x*x*P(u)+sy.I*h*x*u)
zero('forced B',B(u)-x*P(P(u))+sy.I*h*P(u))
base=x*x*P(P(u))-2*sy.I*h*x*P(u)
zero('first quartic',op(3,3,9)(u)-base+2*h*h*u/3)
zero('second quartic',bracket(A,B,u)/3-base+h*h*u/3)
zero('AB',A(B(u))-x**3*power(P,3,u)+3*sy.I*h*x*x*P(P(u))+h*h*x*P(u))
zero('BA',B(A(u))-x**3*power(P,3,u)+6*sy.I*h*x*x*P(P(u))+7*h*h*x*P(u)-sy.I*h**3*u)
s=sy.diff(l*sy.sinh(x/l),x)
Pi=lambda f:P(f/sqrt_s)/sqrt_s
sqrt_s=sy.sqrt(s)
zero('new CCR',Pi(u)*l*sy.sinh(x/l)-Pi(u*l*sy.sinh(x/l))-sy.I*h*u)
V=sy.I*h*sy.log(sqrt_s)
zero('Jordan (3) and (4)',Pi(s*u)+sy.diff(V,x)*u-P(u))
zero('printed plus discrepancy',P(u/s)+sy.diff(V,x)*u/s-Pi(u)-2*sy.diff(V,x)*u/s)
a=sy.Function('a')(y)
v=sy.Function('v')(y)
D=lambda f:sy.sqrt(a)*sy.diff(sy.sqrt(a)*f,y)
zero('second order transport',D(D(v))-a*a*v.diff(y,2)-2*a*a.diff(y)*v.diff(y)-(a*a.diff(y,2)/2+a.diff(y)**2/4)*v)
Fmap=l*sy.sinh(x/l)
state=sy.sqrt(s)*v.subs(y,Fmap)
explicit=(1+y**2/l**2)*v.diff(y,2)+2*y/l**2*v.diff(y)+(2*l**2+y**2)/(4*l**2*(l**2+y**2))*v
zero('sinh direct second derivative',sy.trigsimp(state.diff(x,2)/sy.sqrt(s)-explicit.subs(y,Fmap)))
z=sy.Matrix([[2,1+sy.I],[1-sy.I,-3]])
J=sy.Matrix([[0,1],[1,0]])
for scale in (1,2,7):
    b=scale*sy.Matrix([[1,sy.I],[sy.I,1]])/sy.sqrt(2)
    transformed=b*z*b.inv()
    zero(f'scalar unitary {scale}',(transformed-transformed.H).norm())
bad=sy.diag(1,2)
assert bad*J*bad.inv()!=(bad*J*bad.inv()).H
out['nonscalar metric counterexample']=True
for m in range(13):
    c=sy.Symbol('c')
    zero(f'ordered {m}',sum(sy.binomial(m,k)*(sy.I*h*c)**k for k in range(m+1))-(1+sy.I*h*c)**m)
rng=np.random.default_rng(out['seed'])
def samples(*size):return rng.standard_normal(size)+1j*rng.standard_normal(size)
def unitary(n):return np.linalg.qr(samples(n,n))[0]
for n in [2,5,11,19]:
    V,U,T=[unitary(n) for k in range(3)]
    check(f'composition-{n}',(T.conj().T@U)@(U.conj().T@V),T.conj().T@V)
    K=samples(n,n)
    E=np.eye(n)
    der=lambda Z:K@Z-Z@K
    L=sum(der(np.outer(e,E[0]))@np.outer(E[0],e) for e in E)
    check(f'derivation-{n}',L@U-U@L,der(U))
    g=samples(n)
    g/=np.linalg.norm(g)
    theta=.713
    co,si=np.cos(theta),np.sin(theta)
    W=np.block([[np.array([[co]]),-si*g.conj()[None,:]],[si*g[:,None],E+(co-1)*np.outer(g,g.conj())]])
    check(f'four-block-{n}',W.conj().T@W,np.eye(n+1))
    DFT=np.fft.fft(E,norm='ortho')
    check(f'DFT-{n}',DFT.conj().T@DFT,E)
    z=np.exp(2j*np.pi/n)
    C=np.diag(z**np.arange(n))
    S=np.roll(E,1,axis=0)
    check(f'clock-{n}',C@S,z*S@C)
for eps in [.1,.01,.001]:
    u=np.linspace(-15,15,8001)
    gamma=np.exp(-u*u/4)/np.sqrt(4*np.pi)
    test=np.exp(-eps*u*u)
    check(f'Gaussian test {eps}',np.trapezoid(gamma*test,u),1/np.sqrt(1+4*eps))
    check(f'square test {eps}',np.trapezoid(gamma**2*test,u)/np.sqrt(eps),1/np.sqrt(8*np.pi*eps*(1+2*eps)))
    # Test Phi(x,y)=exp(-x^2-y^2) on the diagonal after exact x integration.
    check(f'diagonal {eps}',np.trapezoid(gamma*np.exp(-eps*u*u/2),u)*np.sqrt(np.pi/2),np.sqrt(np.pi/(2+4*eps)))
for n in (1024,4096):
    xx=np.linspace(-12,12,n)
    us=[np.pi**(-.25)*np.exp(-xx*xx/2)]
    us.append(np.sqrt(2)*xx*us[0])
    for j in range(1,11): us.append(np.sqrt(2/(j+1))*xx*us[-1]-np.sqrt(j/(j+1))*us[-2])
    check(f'hermite-{n}',np.array(us)@np.array(us).T*24/(n-1),np.eye(12))
    ell=1.3
    yy=ell*np.sinh(xx/ell)
    psi=np.exp(-xx**2/2)*np.pi**(-.25)
    check(f'point-{n}',np.trapezoid(abs(psi/np.sqrt(np.cosh(xx/ell)))**2*np.sqrt(1+(yy/ell)**2),xx),1)
M=1.6
p1,p2=.33,3.7
E1,E2=p1**2/(2*M),p2**2/(2*M)
nodes,wt=np.polynomial.legendre.leggauss(120)
energy=(E2+E1)/2+(E2-E1)*nodes/2
prob=wt*(E2-E1)/2*M/np.sqrt(2*M*energy)/(p2-p1)
check('energy weights',[prob.sum(),prob@energy],[1,(p1**2+p1*p2+p2**2)/(6*M)])
with sync_playwright() as pw:
    browser=pw.chromium.launch(channel='chrome')
    out['chrome']=browser.version
    page=browser.new_page(viewport=dict(width=1440,height=800))
    for name in ('interference','ordered'):
        path=root/f'figures/ch17-{name}.svg'
        out[name]=sha(path)
        page.goto(path.as_uri())
        page.locator('svg').screenshot(path=F/f'ch17-review-{name}.png')
        axis=ET.parse(path).find(".//{*}g[@id='axes_1']")
        def scale(k):
            data=[]
            for tick in axis.iter():
                if not tick.get('id','').startswith(k+'tick_'): continue
                label=tick.find('.//{*}text')
                if label is None: continue
                spans=label.findall('./{*}tspan')
                value=(spans[-1].text if spans else label.text).replace(chr(8722),'-')
                data.append((float(value),float(tick.find('.//{*}use').get(k))))
            return np.polyfit(*zip(*data),1)
        dx,ox=scale('x')
        dy,oy=scale('y')
        lines=axis.findall('./{*}g/{*}path[@clip-path]')
        assert len(lines)==3
        for i,line in enumerate(lines):
            arr=np.array(line.get('d').replace('M',' ').replace('L',' ').split(),float).reshape(-1,2)
            if name=='ordered':
                m=np.arange(13)
                expected=np.stack([ox+dx*m,oy+dy*2*m*np.log10([.5,1,1.25][i])],axis=1)
                err=float(abs(arr-expected).max())
                marks=[(float(e.get('x')),float(e.get('y'))) for e in list(axis.iter()) if e.get('id') and line in list(e) for e in e.findall('.//{*}use')]
                assert len(marks)==13 and abs(np.array(marks)-expected).max()<.001
            else:
                u=np.linspace(0,1,5001)
                prob=abs(np.cos(np.pi*u)+[1,1j,-1][i]*np.sin(np.pi*u))**2/2
                err=float(abs(np.interp(ox+dx*u,*arr.T)-oy-dy*prob).max())
            out[f'{name}-{i}']=[len(arr),err]
            assert err<.4,(name,err)
    for width in [1440,390]:
        page.set_viewport_size(dict(width=width,height=900))
        page.goto(file.as_uri())
        page.evaluate("() => MathJax.startup.promise.then(() => true)")
        data=page.evaluate("""() => [document.querySelectorAll('mjx-container').length,document.querySelectorAll('mjx-merror,[data-mjx-error]').length,document.documentElement.scrollWidth-innerWidth,document.querySelectorAll('details').length,[...document.images].every(i=>i.complete&&i.naturalWidth)]""")
        out[str(width)]=data
        assert data[0]>=633 and data[1:]==[0,0,6,True],data
    browser.close()
assert sha(file)==out['hash']
(F/('ch17-review-results-'+out['hash'][:10]+'.json')).write_text(json.dumps(out,indent=2))
print(json.dumps(out,indent=2))
