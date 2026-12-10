"""Independent finite checks. Does not import or run the chapter computation."""
from pathlib import Path
import hashlib, json, math, re, xml.etree.ElementTree as ET
from collections import Counter
from itertools import product
import numpy as np
from scipy.integrate import quad
from scipy.stats import norm
from scipy.linalg import null_space
from scipy.integrate import solve_ivp
from playwright.sync_api import sync_playwright
P=Path(__file__).resolve().parent
B=P.parent
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
chapter=B/'chapters/ch24.html'
out={'sha':sha(chapter)}
rng=np.random.default_rng(235201)
def c(shape):return rng.normal(size=shape)+1j*rng.normal(size=shape)
def err(a,b):
    e=float(np.max(abs(a-b)));assert e<2e-10,e
    return e
def adj(x):return x.conj().T
def dens(n):
    f=c((n,n));f=f@adj(f);return f/np.trace(f)
# Realize instrument as a unitary via null space, appending arbitrary reference
d=3;n=5;k=2
V=np.linalg.qr(c((d*n,d)))[0]
U=np.column_stack([V,null_space(adj(V))])
K=V.reshape(n,d,d)
R=dens(k*d)
iso=np.kron(np.eye(k),V)
joint=(iso@R@adj(iso)).reshape(k,n,d,k,n,d)
checks=[err(adj(U)@U,np.eye(n*d))]
for block in [[0,4],[1,2,3]]:
    M=[np.kron(np.eye(k),K[j]) for j in block]
    mat=sum(m@R@adj(m) for m in M)
    assert np.linalg.eigvalsh(mat)[0]>=-1e-13
    checks.append(err(mat.reshape(k,d,k,d),sum(joint[:,j,:,:,j,:] for j in block)))
    unit=np.linalg.qr(c((len(M),len(M))))[0]
    alt=np.einsum('ij,jab->iab',unit,np.array(M))
    checks.append(err(sum(m@R@adj(m) for m in alt),mat))
out['finite']=checks
# A correlated ready apparatus cannot be replaced by its marginal:
# CNOT target bit reads the initial parity.
cnot=np.eye(4)[[0,1,3,2]]
out["correlated"]=[]
for v in [[1,0,0,1],[0,1,1,0]]:
    R=np.outer(v,v)/2
    err(np.trace(R.reshape(2,2,2,2),axis1=1,axis2=3),np.eye(2)/2)
    err(np.trace(R.reshape(2,2,2,2),axis1=0,axis2=2),np.eye(2)/2)
    out["correlated"].append(float(np.trace(cnot@R@[email omitted]([0,1,0,1]))))
assert out["correlated"]==[0,1]
# Conditional readout, including limiting priors and finite negative pulses.
out["posterior"]=[]
for g in [-2,0,.7,3]:
    for p in [0,.35,.5,1]:
        prob=quad(lambda y:p*norm.pdf(y-g)+(1-p)*norm.pdf(y+g),0,np.inf)[0]
        eps=norm.cdf(-g)
        err(prob,p+(1-2*p)*eps)
        resid=quad(lambda y:(1-p)*norm.pdf(y+g),0,np.inf)[0]/prob
        err(resid,(1-p)*eps/prob)
        out['posterior'].append([g,p,prob,resid])
        err(quad(lambda y:math.sqrt(norm.pdf(y-g)*norm.pdf(y+g)),-12,12)[0],np.exp(-g*g/2))
# Arbitrary complex amplitudes and phases, reduced vs global witness.
for _ in range(10):
    a,b=c(2);a,b=np.array([a,b])/np.linalg.norm([a,b])
    f,g=c(5),c(5);f/=np.linalg.norm(f);g/=np.linalg.norm(g)
    v=np.r_[a*f,b*g]
    rho=np.trace(np.outer(v,v.conj()).reshape(2,5,2,5),axis1=1,axis2=3)
    err(rho[0,1],a*b.conj()*np.vdot(g,f))
    err(np.linalg.eigvalsh(rho-np.diag(np.diag(rho))),np.array([-1,1])*abs(a*b*np.vdot(g,f)))
    W=np.zeros((10,10),complex);W[:5,5:]=np.exp(1j*np.angle(a*b.conj()))*np.outer(f,g.conj())
    err(np.vdot(v,(W+adj(W))@v),2*abs(a*b))
# Everett product words: true squared weights and Chebyshev bound.
for n in range(1,12):
    for p in [0,.07,.48,.9,1]:
        x=np.arange(n+1)
        wt=np.array([math.comb(n,int(k))*p**int(k)*(1-p)**int(n-k) for k in x])
        err(wt.sum(),1);err(wt@((x/n-p)**2),p*(1-p)/n)
        assert wt[abs(x/n-p)>=.2].sum()<=p*(1-p)/n/.04+1e-12
# Characteristic function of momentum squared for the finite free pulse.
out['pulse']=[]
for T in [.014,.79,4]:
    mass,sigma,hbar=2.4,.8,1.8
    delta=(hbar/(2*sigma))**2*T/(2*mass*hbar)
    sq=quad(lambda z:4*math.sin(delta*z*z/2)**2*norm.pdf(z),-11,11,epsabs=1e-13)[0]
    err(sq,2-2*((1+2j*delta)**(-.5)).real)
    assert sq<=3*delta**2
    out['pulse'].append([T,sq**.5,math.sqrt(3)*delta])
# Environment dimension 2^N vs frequency degeneracy including exact zero terms.
out['phase']=[]
# Exact full periods for distinct, degenerate, and all-zero frequencies.
out['clusters']=[]
for freq in ([0,0,0],[0,3,3,-2,7],[3,-3,0,0],[-4,8,12]):
    p=np.arange(1,len(freq)+1,dtype=float);p/=p.sum()
    z=np.exp(-2j*np.pi*np.outer(np.arange(67)/67,freq))@p
    w={j:sum(v for k,v in zip(freq,p) if k==j) for j in freq}
    err(z.mean(),w.get(0,0));err(np.mean(abs(z)**2),sum(v*v for v in w.values()))
    out['clusters'].append([freq,float(z.mean().real),float(np.var(z))])
# Lüders compatibility with and without off-diagonal mixing.
out['compatibility']=[]
for theta in [0,.13,.9,np.pi/2]:
    u=np.array([np.cos(theta),0,np.sin(theta)])
    Q=np.outer(u,u);P0=np.diag([1,1,0]);Id=np.eye(3)
    delta=Q@P0@Q+(Id-Q)@P0@(Id-Q)-P0
    bad=sum(np.linalg.norm((Id-P0)@e@P0)**2 for e in [Q,Id-Q])
    comm=np.linalg.norm(P0@Q-Q@P0)
    err(bad,comm**2);err(np.linalg.norm(delta),comm)
    out['compatibility'].append([theta,bad,comm])
for n in range(1,13):
    weights=Counter(sum(s) for s in product([-1,1],repeat=n))
    avg=sum(w*w for w in weights.values())/4**n
    assert avg==math.comb(2*n,n)/4**n
    z=np.linspace(0,2*np.pi,4*n+1,endpoint=False)
    g=sum(v*np.exp(1j*w*z) for w,v in weights.items())/2**n
    err(g,np.cos(z)**n);err(np.mean(abs(g)**2),avg);err(g.mean(),weights[0]/2**n)
    out['phase'].append([n,avg,weights[0]/2**n])
# Entangled Gaussian velocities from position derivatives, ODE vs closed flow.
D=np.array([[1,1],[1,-1]])/np.sqrt(2);A=np.array([.25-.4j,.25+.4j])
def rhs(t,q):
    z=D@q
    return D@(-2*np.imag(A/(1+2j*A*t))*z)
out['flow']=[]
for t in [-4,-.2,1.2,3]:
    q=rng.normal(size=2)
    actual=solve_ivp(rhs,[0,t],q,method='DOP853',rtol=1e-12,atol=1e-13).y[:,-1]
    out['flow'].append(err(actual,D@(abs(1+2j*A*t)*(D@q))))
# Quantile identity checked through the guidance ODE, including the
# separatrix and pure branches. This integration is independent of CDF inversion.
out['pointer_ode']=[]
for p in [0.,.35,.5,1.]:
    us=np.array([.01,.33,.64,.65,.66,.97])
    def motion(t,y):
        right=p*np.exp(-.5*(y-t)**2);left=(1-p)*np.exp(-.5*(y+t)**2)
        return (right-left)/(right+left)
    ts=np.linspace(0,4,51)
    path=solve_ivp(motion,[0,4],norm.ppf(us),method='DOP853',rtol=1e-13,atol=1e-14,t_eval=ts)
    assert path.success and np.all(np.diff(path.y,axis=0)>0)
    out['pointer_ode'].append(err(p*norm.cdf(path.y-ts)+(1-p)*norm.cdf(path.y+ts),us[:,None]))
# Nonuniformity witness plus direct finite-interval estimate.
for n in [11,16,99,250]:
    x=np.linspace(-.5,.5,1001)
    assert np.max(abs(np.log(np.cos(x))+x*x/2)-(16/147)*x**4)<1e-14
    t=np.pi*np.sqrt(n)
    assert abs(np.cos(2*t/np.sqrt(n))**n-np.exp(-2*t*t))>.99999
# Directed rotor: derive angular current at a set of angular positions.
for n,m in [(1,-1),(3,-4),(0,1)]:
    theta=np.linspace(0,2*np.pi,50)
    u,v=np.sqrt(.75)*np.exp(1j*n*theta),.5*np.exp(1j*m*theta)
    err(np.imag((1j*n*u+1j*m*v)/(u+v)),(.75*n+.25*m+np.sqrt(3)/4*(n+m)*np.cos((m-n)*theta))/(1+np.sqrt(3)/2*np.cos((m-n)*theta)))
# Recover coordinate calibration from SVG tick labels and grid lines, then test
# literal SVG vertices. Matplotlib can simplify collinear runs before saving.
def numbers(s):return np.array([float(x) for x in re.findall(r'[-+]?\d+(?:\.\d+)?(?:e[+-]?\d+)?',s)])
def geometry(key):
    svg=B/f'figures/ch24-{key}.svg'
    report={'sha':sha(svg),'panels':[]}
    xml=ET.parse(svg)
    for j in range(2):
        panel=xml.find(".//*[@id='axes_%s']"%(j+1))
        coeff=[]
        for i,axis in enumerate('xy'):
            pts=[]
            for tick in panel.iter():
                if not tick.get('id','').startswith(axis+'tick_'):continue
                text=tick.find('.//{*}text')
                val=float(''.join(text.itertext()).replace('−','-'))
                pts.append((numbers(tick.find('.//{*}path').get('d'))[i],val))
            coord,label=np.array(pts).T
            fit=np.polyfit(coord,label,1)
            assert np.max(abs(np.polyval(fit,coord)-label))<1e-6
            coeff.append(fit)
        values=[]
        for g in panel:
            if not g.get('id','').startswith('line2d_'):continue
            p=g.find('{*}path')
            if p is None:continue
            xy=numbers(p.get('d')).reshape(-1,2)
            x,y=[np.polyval(coeff[i],xy[:,i]) for i in range(2)]
            a=len(values)
            if key=='environment':
                mask=(x>=-1e-6)&(x<=[12,2][j]+1e-6)
                x,y=x[mask],y[mask]
                if a==3:delta=y-np.exp(-2*x*x)
                else:
                    n=[4,16,64][a]
                    alt=sum(math.comb(n,k)*np.cos(2*x*(n-2*k)/np.sqrt(n)) for k in range(n+1))/2**n
                    delta=y-alt
            elif j==0:
                if a<12:
                    u=[.03,.1,.2,.35,.5,.6,.64,.66,.7,.8,.9,.97][a]
                    delta=.65*norm.cdf(y+x)+.35*norm.cdf(y-x)-u
                else:delta=y-([1,-1][a-12])*x
            elif a<3:
                f=.65*norm.pdf(x+3);h=.35*norm.pdf(x-3)
                delta=y-[f+h,f,h][a]
            else:delta=x
            values.append([len(x),float(max(abs(delta)))])
        report['panels'].append(values)
    return report
for key in ['environment','pointer']:
    out[key]=geometry(key)
    assert [len(v) for v in out[key]['panels']]==([4,4] if key=='environment' else [14,4])
    assert max(e for row in out[key]['panels'] for n,e in row)<1e-6
    print(key,out[key])
with sync_playwright() as api:
    browser=api.chromium.launch()
    page=browser.new_page(viewport=dict(width=1440,height=1050))
    page.goto(chapter.as_uri());page.evaluate('MathJax.startup.promise')
    for key in ['environment','pointer']:
        page.locator('#fig-'+key+' img').screenshot(path=str(P/f'ch24-review-{key}.png'))
    out['math']=page.locator('mjx-container').count()
    out['errors']=page.locator('[data-mml-node="merror"]').count()
    assert out['math']>0 and out['errors']==0
    out['views']={}
    for width in [1440,390,794]:
        page.set_viewport_size(dict(width=width,height=1050))
        if width==794:page.emulate_media(media='print')
        out['views'][width]=page.evaluate("""() => ({
          overflow: document.documentElement.scrollWidth-innerWidth,
          broken: [...document.images].filter(im=>!im.naturalWidth).length,
          solutions: document.querySelectorAll('details.solution').length
        })""")
        assert out['views'][width]==dict(overflow=0,broken=0,solutions=6)
    out['print']=page.evaluate("""() => {
        const d=[...document.querySelectorAll('details.solution')];
        d.forEach((el,i)=>el.open=!!(i%2));
        const states=()=>d.map(el=>el.open);
        const before=states();
        dispatchEvent(new Event('beforeprint'));
        const during=states();
        dispatchEvent(new Event('afterprint'));
        return {before,during,after:states()};
    }""")
    assert all(out['print']['during']) and out['print']['before']==out['print']['after']
    browser.close()
assert sha(chapter)==out['sha']
(P/'ch24-review-results.json').write_text(json.dumps(out,indent=2))
