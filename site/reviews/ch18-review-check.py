"""Independent C18 checks. Run python book/reviews/ch18-review-check.py on Windows."""
from pathlib import Path
import hashlib,platform,json,re,xml.etree.ElementTree as ET
import numpy as np
from numpy import pi, exp, sqrt
from playwright.sync_api import sync_playwright
F=Path(__file__).resolve().parent
B=F.parent
def sha(f): return hashlib.sha256(f.read_bytes()).hexdigest()
source=B/'chapters/ch18.html'
digest=sha(source)
out=dict(hash=digest,python=platform.python_version(),numpy=np.__version__,precision='float64/complex128; hbar=1 except Fourier test (1.4); dimensionless; deterministic',tolerance='2e-10 integrals, 0.55 SVG point Euclidean curve-to-polyline deviation')
def verify(name,a,b):
    err=float(np.max(np.abs(np.asarray(a)-np.asarray(b))))
    out[name]=err
    assert err<2e-10,(name,err)
def norm(x,s): return exp(-x*x/(2*s*s))/(sqrt(2*pi)*s)
for n in [2048,4096]:
    x=np.linspace(-64,64,n,endpoint=False)
    h=1.4
    for r in [0,2,-2,3.8]:
        a,b,s,t=.8,-.9,1.3,.74
        u=exp(1j*(t+b*(x-a)/h+r*(x-a)**2/(4*s*s)))*sqrt(norm(x-a,s))
        p=2*pi*h*np.fft.fftfreq(n,128/n)
        v=np.fft.fft(np.fft.ifftshift(u))*128/n/sqrt(2*pi*h)
        analytic=(2*s*s/(pi*h*h))**.25*exp(1j*(t-p*a/h)-s*s*(p-b)**2/(h*h*(1-1j*r)))/sqrt(1-1j*r)
        pu=np.fft.fftshift(np.fft.ifft(p*np.fft.fft(np.fft.ifftshift(u))))
        vv=pu-b*u
        z=np.vdot((x-a)*u,vv)*128/n
        verify(f'fft-{n}-{r}',v,analytic)
        verify(f'moments-{n}-{r}',[np.vdot(u,u)*128/n,np.vdot(vv,vv)*128/n,z],[1,h*h*(1+r*r)/(4*s*s),h*(r+1j)/2])
        for tau in [.4,-.8]:
            w=np.fft.fftshift(np.fft.ifft(exp(-1j*tau*s*s*(p/h)**2)*np.fft.fft(np.fft.ifftshift(u))))
            verify(f'free-{n}-{r}-{tau}',np.sum(abs(w)**2*(x-a-2*tau*s*s*b/h)**2)*128/n,s*s*((1+r*tau)**2+tau*tau))
    s=1.3
    q=x*sqrt(norm(x,s))/s
    dq=np.fft.ifft(1j*p/h*np.fft.fft(q))
    verify(f'odd-{n}',[sum(x*x*q*q)*128/n,sum(abs(dq)**2)*128/n],[3*s*s,3/(4*s*s)])
for n in (501,801):
    x=np.linspace(-12,12,n)[:,None]
    m=x.T
    step=24/(n-1)
    g,d,rp=1.8,.7,-.6
    q=g*(m-x)
    density=norm(x,s)*g*norm(q,d)
    def avg(v): return np.sum(density*v)*step**2
    D=-g*(rp+1j)*q/(2*d*d)
    P=1j*x/(2*s*s)+D
    verify(f'pointer-{n}',[avg(1),avg((m-x)**2),avg(abs(D)**2),avg((m-x)*D),avg(m*P),avg(abs(P)**2)],[1,d*d/g**2,g*g*(1+rp**2)/(4*d*d),-(rp+1j)/2,-rp/2,1/(4*s*s)+g*g*(1+rp**2)/(4*d*d)])
    v=1/(1/s**2+g**2/d**2)
    mask=abs(m[0])<4
    mean=(density*x).sum(axis=0)/density.sum(axis=0)
    verify(f'conditional-{n}',mean[mask],(m*g*g*v/d**2)[0,mask])
    verify(f'conditional-var-{n}',((density*(x-mean)**2).sum(axis=0)/density.sum(axis=0))[mask],v)
    verify(f'swap-{n}',np.sum(norm(x,1)*norm(m,1)*(m-x)**2/4)*step**2,.5)
for R in [10,30,100]:
    u=np.linspace(-R,R,100001)
    f=np.sin(u)**2/pi
    verify(f'pupil-{R}',2*R/300000*(f[0]+f[-1]+4*f[1::2].sum()+2*f[2:-1:2].sum()),(R-np.sin(2*R)/2)/pi)
# Finite systems: stress both the mixture form and a nontrivial indirect apparatus.
seed=812603
rng=np.random.default_rng(seed)
out['seed']=seed
def random_matrix(m,n):
    return rng.normal(size=(m,n))+1j*rng.normal(size=(m,n))
def hermitian(n):
    matrix=random_matrix(n,n)
    return (matrix+matrix.conj().T)/2
def comm(A,B): return A@B-B@A
def center(A,x): return A@x-x*np.vdot(x,A@x)
def var(A,x): return np.linalg.norm(center(A,x))
slacks=[]
for trial in range(12):
    A,B0,M=hermitian(3),hermitian(3),hermitian(2)
    weights=np.arange(1,8)/28
    states=random_matrix(3,7)
    states/=np.linalg.norm(states,axis=0)
    X=states*sqrt(weights)
    rho=[email omitted]().T
    u,v=center(A,X),center(B0,X)
    z=np.vdot(u,v)
    verify(f'form-{trial}',[z,2j*z.imag,np.linalg.norm(u)**2],[np.trace(rho@A@B0)-np.trace(rho@A)*np.trace(rho@B0),np.trace(rho@comm(A,B0)),np.trace(rho@A@A)-np.trace(rho@A)**2])
    assert abs(z)<=np.linalg.norm(u)*np.linalg.norm(v)+1e-13
    V=np.linalg.qr(random_matrix(6,6))[0]
    x=random_matrix(6,1).ravel()
    x/=np.linalg.norm(x)
    H,K=np.kron(A,np.eye(2)),np.kron(B0,np.eye(2))
    N=V.conj()[email omitted](np.eye(3),M)@V-H
    D=V.conj().T@K@V-K
    verify(f'comm-{trial}',comm(H,K)+comm(N,K)+comm(H,D)+comm(N,D),0)
    err,disturbance=np.linalg.norm(N@x),np.linalg.norm(D@x)
    slacks.append(err*disturbance+err*var(K,x)+var(H,x)*disturbance-.5*abs(np.vdot(x,comm(H,K)@x)))
out['minimum_tested_noise_slack']=float(min(slacks))
assert min(slacks)>-1e-12
models={'gaussians':[[lambda x:norm(x,1)],[lambda x:norm(x,.5),lambda x:norm(x,sqrt(1.25)),lambda x:norm(x,sqrt(1.25))],[lambda x:1+x*x,lambda x:1+4*x+5*x*x,lambda x:1-4*x+5*x*x]],'aperture':[[lambda x:np.sinc(x/pi)**2/pi,pi,-pi],[lambda x:(x-np.sin(2*x)/2)/pi,lambda x:x/pi]]}
with sync_playwright() as pw:
    browser=pw.chromium.launch(channel='chrome',headless=True)
    out['browser']=browser.version
    page=browser.new_page(viewport=dict(width=1450,height=700))
    for name,panels in models.items():
        file=B/f'figures/ch18-{name}.svg'
        out[name]=sha(file)
        page.goto(file.as_uri())
        page.locator('svg').screenshot(path=F/f'ch18-review-{name}.png')
        axes=[a for a in ET.parse(file).iter() if a.get('id','').startswith('axes_')]
        for j,(ax,functions) in enumerate(zip(axes,panels,strict=True)):
            def scale(k):
                data=[(float(t.find('.//{*}text').text.replace(chr(8722),'-')),float(t.find('.//{*}use').get(k))) for t in ax.iter() if t.get('id','').startswith(k+'tick_')]
                return np.polyfit(*zip(*data),1)
            dx,ox=scale('x')
            dy,oy=scale('y')
            lines=ax.findall('./{*}g/{*}path[@clip-path]')
            for i,(path,fun) in enumerate(zip(lines,functions,strict=True)):
                coords=np.array(path.get('d').replace('M',' ').replace('L',' ').split(),float).reshape(-1,2)
                xx,yy=coords.T
                if callable(fun):
                    z=np.linspace(xx.min(),xx.max(),12001)
                    curve=z+1j*(oy+dy*fun((z-ox)/dx))
                    points=xx+1j*yy
                    starts=points[:-1]
                    seg=np.diff(points)
                    good=abs(seg)>0
                    starts,seg=starts[good],seg[good]
                    def dist(c):
                        delta=c[:,None]-starts
                        return np.min(abs(delta-seg*np.clip((delta/seg).real,0,1)),axis=1).max()
                    err=max(dist(c) for c in np.array_split(curve,32))
                else: err=max(abs(xx-ox-dx*fun))
                out[f'{name}-{j}-{i}']=[len(xx),float(err)]
                assert err<.55,(name,j,i,err)
    out['chapter']=[]
    for width in [1440,390]:
        page.set_viewport_size(dict(width=width,height=890))
        page.goto(source.as_uri())
        page.evaluate("() => MathJax.startup.promise.then(() => true)")
        status=page.evaluate("""() => ({width:innerWidth,overflow:document.documentElement.scrollWidth-innerWidth,
           math:document.querySelectorAll('mjx-container').length,errors:document.querySelectorAll('mjx-merror,[data-mjx-error]').length,
           solutions:document.querySelectorAll('.problem details').length,
           images:[...document.images].every(i=>i.complete&&i.naturalWidth>0)})""")
        out['chapter'].append(status)
        assert status['math']>=514 and not status['errors'] and status['overflow']<=0 and status['solutions']==5 and status['images'],status
    browser.close()
assert sha(source)==digest
print(json.dumps(out,indent=2))
(F/f'ch18-review-results-{digest[:10]}.json').write_text(json.dumps(out,indent=2))


