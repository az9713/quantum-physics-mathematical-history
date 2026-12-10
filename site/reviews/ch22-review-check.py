"""Independent C22 checks. Does not import or execute author routines."""
from pathlib import Path
import hashlib, json, math, itertools, platform, re
import numpy as np
from scipy.integrate import quad
from scipy.special import expit
from scipy.optimize import bisect
from PIL import Image, ImageOps, ImageDraw

BASE=Path(__file__).resolve().parents[1]
OUT=BASE/'reviews'
res={'environment':platform.python_version(),'method':'radial-variable quadrature; bisection, independent of author code'}
def moment(a,q,t):
    # y=v^2 eliminates square-root endpoint singularities.
    f=lambda v:2*v**(2*a+1)*expit((q-v*v)/t)
    cut=math.sqrt(max(q,0)+45*t)
    return quad(f,0,cut,epsabs=1e-12,epsrel=1e-12,points=[math.sqrt(q)] if q>0 else None)[0]+quad(f,cut,np.inf,epsabs=1e-13)[0]
def root(t): return bisect(lambda q:1.5*moment(.5,q,t)-1,-100,3,xtol=2e-13)
def bound(a,t):
    fall=math.prod(a-i for i in range(5)); A=1/(2*t)
    er=lambda r:quad(lambda x:x**r*math.exp(-x),A,np.inf,epsabs=1e-30)[0]
    return 2*abs(fall)*2**(5-a)*t**6+t*(2*er(0)+(2+2*abs(a))*t*er(1)+t*t*er(2)+abs(a*(a-1)*(a-2))/3*t**3*er(3))
samples=[]
for t in [.005,.02,.05,.1,.5,1,2]:
    q=root(t); pressure=moment(1.5,q,t)
    samples.append({'theta':t,'q':q,'pressure':pressure,'number_residual':abs(1.5*moment(.5,q,t)-1)})
res['roots']=samples
fixed=[]
for t in [.01,.02,.05,.1]:
    q=root(t);q4=1-math.pi**2*t*t/12-math.pi**4*t**4/80
    sn=q4**1.5+math.pi**2*t*t/(8*math.sqrt(q4))+7*math.pi**4*t**4/(640*q4**2.5)
    c0=3/(2*math.sqrt(2))*(.5-1/(math.e+1))
    b=(abs(sn-1)+1.5*q4**1.5*bound(.5,t/q4))/c0
    fixed.append({'theta':t,'error':abs(q-q4),'bound':b,'pass':abs(q-q4)<=b})
res['fixed_density_bound']=fixed
heat=[]
for t in [.01,.025,.05]:
    q=root(t)
    # D(EF)=3n/(2EF); n=EF=kB=1.
    kr=[quad(lambda x:1.5*math.sqrt(max(0,q+t*x))*(t*x)**r*expit(x)*expit(-x)*t,-q/t,45,epsabs=1e-13,points=[0])[0] for r in range(3)]
    cv=(kr[2]-kr[1]**2/kr[0])/t**2
    heat.append({'theta':t,'Cv_over_NkB':cv,'ratio_to_leading':cv/(math.pi**2*t/2)})
res['heat_capacity']=heat
checks=[]
for a in [.5,1.5]:
    for t in [.01,.02,.05,.1,.2,.5]:
        exact=moment(a,1,t)
        approx=1/(a+1)+math.pi**2*a*t*t/6+7*math.pi**4*a*(a-1)*(a-2)*t**4/360
        err=abs(exact-approx); b=bound(a,t)
        checks.append({'a':a,'t':t,'error':err,'bound':b,'pass':err<=b})
res['sommerfeld']=checks
# Unrelated energies, including degeneracy: enumeration of Bernoulli outcomes.
energy=[0,0,.25,1.3,2.9,8.0]; beta=.63; z=4.7
weights=[]; canon=[0.]*7
for occ in itertools.product([0,1],repeat=6):
    w=math.exp(-beta*sum(e*n for e,n in zip(energy,occ)))
    canon[sum(occ)]+=w; weights.append(z**sum(occ)*w)
rec=[1.]
for n in range(1,7):
    rec.append(sum((-1)**(l-1)*sum(math.exp(-beta*l*e) for e in energy)*rec[n-l] for l in range(1,n+1))/n)
res['finite']={'trace_product_error':abs(sum(weights)-math.prod(1+z*math.exp(-beta*e) for e in energy)), 'recurrence_error':max(abs(a-b) for a,b in zip(canon,rec))}
# Virial comparison using occupation integrals, not fugacity series.
def fs(s,z,eta):
    return quad(lambda v:2*v**(2*s-1)*z*math.exp(-v*v)/(1+eta*z*math.exp(-v*v)),0,np.inf,epsabs=2e-13)[0]/math.gamma(s)
vir=[]
for eta in [1,-1]:
    for x in [.005,.03,.08,.125]:
        zz=bisect(lambda z:fs(1.5,z,eta)-x,1e-8,.25,xtol=1e-14)
        ratio=fs(2.5,zz,eta)/x
        a=2**-1.5;b=3**-1.5;c=2**-2.5;d=3**-2.5;d0=1-1/(3*math.sqrt(2))
        z0=x+eta*a*x*x+(2*a*a-b)*x**3
        Q=lambda z:z-eta*c*z*z+d*z**3
        R=abs(z0-eta*a*z0*z0+b*z0**3-x)+4/(3*4**1.5)*z0**4
        poly=1+eta*c*x+(1/8-2/3**2.5)*x*x
        B=abs(Q(z0)/x-poly)+(2*R/d0+4/(3*4**2.5)*(x/d0)**4)/x
        vir.append({'eta':eta,'x':x,'z':zz,'ratio':ratio,'error':abs(ratio-poly),'bound':B,'pass':abs(ratio-poly)<=B})
res['virial']=vir
# Original phase integral removes all endpoint singularities analytically.
res['phase_integral']=[{'A':A,'integral':quad(lambda u:2*math.pi,0,math.sqrt(A))[0],'expected':2*math.pi*math.sqrt(A)} for A in [.03,1,7]]
res['trap_counts']=[{'S':S,'number':sum((s+1)*(s+2)//2 for s in range(S+1)), 'energy':sum(s*(s+1)*(s+2)//2 for s in range(S+1))} for S in [0,1,3,10,30]]
res['chapter_sha256']=hashlib.sha256((BASE/'chapters/ch22.html').read_bytes()).hexdigest()
res['svg']={}
for f in sorted((BASE/'figures').glob('ch22-*.svg')):
    text=f.read_text();res['svg'][f.name]={'sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'nan_inf':bool(re.search(r'\b(?:nan|inf)\b',text,re.I)),'text_labels':re.findall(r'<text[^>]*>(.*?)</text>',text,re.S)}
(OUT/'ch22-review-results.json').write_text(json.dumps(res,indent=2))
for k,pattern in enumerate(['ch22_fermi1926_p*.png','ch22_dirac1926_p*.png','ch22_fermi_it_pdf*.png']):
    files=sorted((BASE/'sources/primary').glob(pattern))
    for j in range(0,len(files),4):
        sheet=Image.new('RGB',(1250,1860),'white')
        for i,f in enumerate(files[j:j+4]):
            im=ImageOps.contain(Image.open(f).convert('RGB'),(625,910))
            sheet.paste(im,(i%2*625,i//2*930));ImageDraw.Draw(sheet).text((i%2*625,i//2*930),f.name,fill='red')
        sheet.save(OUT/f'ch22-review-source-{k}-{j//4}.png')
print(json.dumps({k:res[k] for k in ['chapter_sha256','roots','finite','sommerfeld','virial']},indent=2))
