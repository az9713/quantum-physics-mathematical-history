"""Independent C12 checks; uses polynomial differential actions, not author normal-order code."""
from pathlib import Path
from collections import Counter
import itertools, math, json, hashlib
import re
import xml.etree.ElementTree as ET
import numpy as np
import sympy as S
from scipy.integrate import quad

B=Path(__file__).resolve().parents[1]
checks=0
def ok(x):
    global checks
    assert bool(x)
    checks+=1
def cyclic(word,letter):
    return Counter(word[j+1:]+word[:j] for j,ch in enumerate(word) if ch==letter)
def action(word,n):
    power=n;coefficient=1;momenta=0
    for ch in reversed(word):
        if ch=='Q':power+=1
        else:
            coefficient*=power;power-=1;momenta+=1
    return S.Integer(coefficient)*(-S.I)**momenta,power
def poly_action(poly,n):
    ans={}
    for w,c in poly.items():
        coef,power=action(w,n)
        ans[power]=S.expand(ans.get(power,0)+c*coef)
    return {p:c for p,c in ans.items() if c!=0}
def sum_poly(*polys):
    out=Counter()
    for p in polys:
        for w,c in p.items():out[w]+=c
    return {w:S.expand(c) for w,c in out.items() if c!=0}
def scl(poly,c):return {w:c*v for w,v in poly.items()}
def bracket(letter,poly):
    return sum_poly({letter+w:c for w,c in poly.items()},{w+letter:-c for w,c in poly.items()})

for length in range(8):
    for letters in itertools.product('PQ',repeat=length):
        word=''.join(letters);cp=cyclic(word,'P');cq=cyclic(word,'Q')
        ok(not sum_poly(bracket('P',cp),bracket('Q',cq)))
        dq=Counter(word[:j]+word[j+1:] for j,ch in enumerate(word) if ch=='Q')
        dp=Counter(word[:j]+word[j+1:] for j,ch in enumerate(word) if ch=='P')
        for n in [0,2,7,11]:
            ok(poly_action(sum_poly({word+'P':1},{'P'+word:-1},scl(dq,-S.I)),n)=={})
            ok(poly_action(sum_poly({word+'Q':1},{'Q'+word:-1},scl(dp,S.I)),n)=={})

for r in range(6):
    for s in range(6):
        # Coincident words at r=0 must have all their averaging weights added.
        avgp={}
        for j in range(s+1):
            w='P'*(s-j)+'Q'*r+'P'*j;avgp[w]=avgp.get(w,0)+S.Rational(1,s+1)
        avgq={}
        for j in range(r+1):
            w='Q'*(r-j)+'P'*s+'Q'*j;avgq[w]=avgq.get(w,0)+S.Rational(1,r+1)
        for n in range(12):
            ok(poly_action(sum_poly(avgp,scl(avgq,-1)),n)=={})
            ok(poly_action(sum_poly(scl(bracket('Q',avgp),-S.I),scl(cyclic('P'*s+'Q'*r,'P'),-1)),n)=={})
            ok(poly_action(sum_poly(scl(bracket('P',avgp),-S.I),cyclic('P'*s+'Q'*r,'Q')),n)=={})
bj={'PPQQ':S.Rational(1,3),'PQQP':S.Rational(1,3),'QQPP':S.Rational(1,3)}
weyl={''.join(w):S.Rational(1,6) for w in set(itertools.permutations('PPQQ'))}
for n in range(10):ok(poly_action(sum_poly(bj,scl(weyl,-1),{'':S.Rational(1,6)}),n)=={})

# Actual finite trace counterexample: reversal conjugates, rotation preserves.
PP=S.diag(1,2,3);QQ=S.Matrix([[0,1,S.I],[1,0,1],[-S.I,1,0]])
word=PP*PP*QQ*QQ*PP*QQ
ok(S.trace(word)==-2*S.I)
ok(S.trace(word.conjugate().T)==2*S.I)
ok(S.trace(PP*QQ*QQ*PP*QQ*PP)==S.trace(word))

# Doubled oscillator satisfies the equations and diagonal condition but not CCR.
size=7
aa=S.zeros(size)
for j in range(1,size):aa[j-1,j]=S.sqrt(j)
q0=(aa+aa.T)/S.sqrt(2);p0=S.I*(aa.T-aa)/S.sqrt(2)
A=S.sqrt(3)*S.eye(2)/2+S.Matrix([[0,1],[1,0]])/2
Q=S.kronecker_product(q0,A);P=S.kronecker_product(p0,A)
W=S.kronecker_product(S.diag(*[S.Rational(2*j+1,2) for j in range(size)]),S.eye(2))
cc=Q*P-P*Q
ok(S.simplify(cc[:10,:10]-S.I*S.kronecker_product(S.eye(5),A*A))==S.zeros(10))
ok(all(cc[j,j]==S.I for j in range(10)))
ok(S.simplify(S.I*(W*Q-Q*W)-P)==S.zeros(2*size))
ok(S.simplify(S.I*(W*P-P*W)+Q)==S.zeros(2*size))

# Independent complex Hermitian example, exact eigenvector coefficients to order3.
levels=[S.Integer(j) for j in [0,3,7,12,19]]
V=S.Matrix([[1,1+S.I,0,2,1],[1-S.I,-2,3,S.I,0],[0,3,2,1,2-S.I],[2,-S.I,1,1,2],[1,0,2+S.I,2,-1]])
for n in range(5):
    e=S.eye(5)[:,n];u=S.zeros(5,1)
    for k in range(5):
        if k!=n:u[k]=V[k,n]/(levels[n]-levels[k])
    E1=V[n,n];E2=(V*u)[n];v=S.zeros(5,1)
    for k in range(5):
        if k!=n:v[k]=S.simplify(((V*u)[k]-E1*u[k])/(levels[n]-levels[k]))
    E3=S.simplify((V*v)[n]);z=S.zeros(5,1)
    for k in range(5):
        if k!=n:z[k]=S.simplify(((V*v)[k]-E1*v[k]-E2*u[k])/(levels[n]-levels[k]))
    res=(S.diag(*levels)-levels[n]*S.eye(5))*z+V*v-E1*v-E2*u-E3*e
    ok(all(S.simplify(c)==0 for c in res))
    direct=sum(V[n,k]*V[k,l]*V[l,n]/((levels[n]-levels[k])*(levels[n]-levels[l])) for k in range(5) for l in range(5) if k!=n and l!=n)-E1*sum(V[n,k]*V[k,n]/(levels[n]-levels[k])**2 for k in range(5) if k!=n)
    ok(S.simplify(E3-direct)==0)

# All finite angular ladders through j=7/2: Hermiticity, CCR and Casimir.
for twicej in range(8):
    j=S.Rational(twicej,2);ms=[-j+k for k in range(twicej+1)]
    Jz=S.diag(*ms);Jp=S.zeros(twicej+1)
    for k,m in enumerate(ms[:-1]):Jp[k+1,k]=S.sqrt(j*(j+1)-m*(m+1))
    Jm=Jp.T;Jx=(Jp+Jm)/2;Jy=(Jp-Jm)/(2*S.I)
    ok(S.simplify(Jx*Jy-Jy*Jx-S.I*Jz)==S.zeros(twicej+1))
    ok(S.simplify(Jz*Jp-Jp*Jz-Jp)==S.zeros(twicej+1))
    ok(S.simplify(Jx*Jx+Jy*Jy+Jz*Jz-j*(j+1)*S.eye(twicej+1))==S.zeros(twicej+1))

# Noncommuting matrix Maxwell example verifies the symmetrized energy flux.
x,t=S.symbols('x t',real=True)
AA=S.Matrix([[0,1],[1,0]]);BB=S.diag(1,-1)
Ey=AA*S.cos(x-t)+BB*S.cos(x+t)
Bz=AA*S.cos(x-t)-BB*S.cos(x+t)
u=(Ey*Ey+Bz*Bz)/2;flux=(Ey*Bz+Bz*Ey)/2
ok(S.simplify(S.diff(u,t)+S.diff(flux,x))==S.zeros(2))
ok(S.simplify(Ey*Bz-(Ey*Bz).conjugate().T)!=S.zeros(2))

# Thermal quadratic-observable covariance from explicit Fock-state action norms,
# including unequal occupations and complex matrix elements. No matrix F built.
nbar=np.array([.1,.4,.2]);r=nbar/(1+nbar)
occ=np.indices((36,36,36)).reshape(3,-1).T
prob=np.prod((1-r)*r**occ,axis=1)
coeff=np.array([[1,.5+.2j,.1j],[.5-.2j,2,.4],[-.1j,.4,-.3]])
diag=[email omitted](coeff).real
norm2=diag*diag
for j in range(3):
    for k in range(3):
        if j!=k:norm2+=abs(coeff[j,k])**2*occ[:,k]*(occ[:,j]+1)
mean=float(prob@diag);var=float(prob@norm2-mean**2)
expected=float(np.sum(abs(coeff)**2*nbar[:,None]*(1+nbar[None,:])))
ok(abs(var-expected)<2e-13)

data=json.loads((B/'research/ch12-computation-results.json').read_text(encoding='utf-8'))
window_error=0.
def overlap(r,f):return f if r==0 else np.expm1(2j*np.pi*r*f)/(2j*np.pi*r)
def window(M,f):
    rr=np.arange(1,M)
    coef=np.expm1(2j*np.pi*rr*f)/(2j*np.pi*rr)
    return float(M*f*f+2*np.sum((M-rr)*abs(coef)**2))
for key,entry in data['spatial_windows'].items():
    M,f=key.split(',');M=int(M);f=float(f)
    tr=window(M,f);window_error=max(window_error,abs(tr-entry['trace_gamma2']))
    ok(0<=M*f-tr<=entry['deficit_bound']+2e-13)
    ok(abs(tr-entry['trace_gamma2'])<4e-12)
    if M<=16:
        gamma=np.array([[overlap(k-j,f) for k in range(M)] for j in range(M)])
        ok(np.min(np.linalg.eigvalsh(gamma))>-3e-14)
        ok(np.max(np.linalg.eigvalsh(gamma))<1+3e-14)
        # Independent quadrature of a nontrivial overlap element.
        val=quad(lambda y:math.cos(2*np.pi*(M-1)*y),0,f,epsabs=1e-13)[0]+1j*quad(lambda y:math.sin(2*np.pi*(M-1)*y),0,f,epsabs=1e-13)[0]
        ok(abs(val-gamma[0,-1])<3e-14)
for f in [.01,.1,.25,.37,.9]:
    rr=np.arange(1,100001,dtype=float)
    finite=np.sum(np.sin(np.pi*rr*f)**2/rr**2)
    ok(abs(finite-np.pi**2*f*(1-f)/2)<1/100000)

# Coupled-mode exact values and the stated first-order slopes.
eta=.6;wp=math.sqrt(1+eta);wm=math.sqrt(1-eta)
sol=data['problem_modes_eta_0.6']
for key,val in [('omega_plus_over_omega0',wp),('omega_minus_over_omega0',wm),('ground_energy_over_hbaromega0',(wp+wm)/2),('E10_over_hbaromega0',(3*wp+wm)/2),('E01_over_hbaromega0',(wp+3*wm)/2)]:ok(abs(val-sol[key])<2e-15)

# Read actual SVG coordinates and their actual major-axis calibration.
NS={'s':'http://www.w3.org/2000/svg'}
svg_vertices=0;svg_residual=0.;bar_count=0
def points(path):
    return np.array([float(v) for v in re.findall(r'[-+]?(?:\d*\.\d+|\d+)(?:[eE][-+]?\d+)?',path.get('d'))]).reshape(-1,2)
def axis_calibration(root,axis_number,log=False):
    axis=next(g for g in root.iter() if g.get('id')==f'matplotlib.axis_{axis_number}')
    ticks=[]
    for tick in axis:
        if not tick.get('id','').startswith('ytick_'):continue
        text=tick.find('.//s:text',NS)
        if text is None:continue
        string=''.join(''.join(text.itertext()).split()).replace('\u2212','-')
        val=float(string[2:]) if log and string.startswith('10') else float(string)
        path=tick.find('.//s:path',NS)
        yy=points(path)[0,1] if path is not None else float(tick.find('.//s:use',NS).get('y'))
        ticks.append((val,yy))
    return ticks[0],ticks[-1]
def curve(file,ident,axis_number,xx,yy,logx=False,logy=False):
    global svg_vertices,svg_residual
    root=ET.parse(B/'figures'/file).getroot()
    group=next(g for g in root.iter() if g.get('id')==ident)
    pp=points(group.find('s:path',NS))
    xx=np.log10(xx) if logx else np.asarray(xx)
    yy=np.log10(yy) if logy else np.asarray(yy)
    recovered=xx[0]+(pp[:,0]-pp[0,0])*(xx[-1]-xx[0])/(pp[-1,0]-pp[0,0])
    idx=np.array([np.argmin(abs(xx-v)) for v in recovered])
    expectedx=pp[0,0]+(xx[idx]-xx[0])*(pp[-1,0]-pp[0,0])/(xx[-1]-xx[0])
    (v0,p0),(v1,p1)=axis_calibration(root,axis_number,logy)
    expectedy=p0+(yy[idx]-v0)*(p1-p0)/(v1-v0)
    error=float(max(max(abs(expectedx-pp[:,0])),max(abs(expectedy-pp[:,1]))))
    ok(error<3e-6);svg_residual=max(svg_residual,error);svg_vertices+=len(pp)
etas=np.linspace(-.96,.96,501);pl=np.sqrt(1+etas);mi=np.sqrt(1-etas)
for ident,axis,ys in [('line2d_33',2,pl),('line2d_34',2,mi),('line2d_71',4,1.5*pl+.5*mi),('line2d_72',4,.5*pl+1.5*mi),('line2d_73',4,2+etas/2),('line2d_74',4,2-etas/2)]:
    curve('ch12-modes.svg',ident,axis,etas,ys)
ms=np.array([2**j for j in range(1,13)])
ratios=np.array([window(M,.25)/(M*.25) for M in ms])
lower=np.array([max(0,1-(2/np.pi**2*(M/(M-1)+1+math.log(M-1)))/(M*.25)) for M in ms])
curve('ch12-fluctuations.svg','line2d_47',2,ms,ratios,True)
curve('ch12-fluctuations.svg','line2d_48',2,ms,lower,True)
occup=np.geomspace(.01,10,250)
curve('ch12-fluctuations.svg','line2d_154',4,occup,occup*(1+occup),True,True)
curve('ch12-fluctuations.svg','line2d_155',4,occup,occup*occup,True,True)
root=ET.parse(B/'figures/ch12-cutoff.svg').getroot()
for axis_idx,N in enumerate([4,8,16],1):
    axis=next(g for g in root.iter() if g.get('id')==f'axes_{axis_idx}')
    (v0,p0),(v1,p1)=axis_calibration(root,2*axis_idx)
    bars=[p for p in axis.findall('.//s:path',NS) if any(c in p.get('style','') for c in ['fill: #67e8f9','fill: #fda4af'])]
    ok(len(bars)==N)
    for j,path in enumerate(bars):
        ys=v0+(points(path)[:,1]-p0)*(v1-v0)/(p1-p0)
        target=1 if j<N-1 else 1-N
        ok(max(min(abs(y),abs(y-target)) for y in ys)<5e-7)
        ok(abs(max(ys)-min(ys)-abs(target))<5e-7)
        ok(('fill: #fda4af' in path.get('style'))==(j==N-1))
        bar_count+=1

print(json.dumps({'assertions':checks,'complex_unequal_mode_mean':mean,'complex_unequal_mode_variance':var,
 'analytic_covariance':expected,'max_saved_window_trace_difference':window_error,
 'actual_SVG_curve_vertices_checked':svg_vertices,'actual_cutoff_bars_checked':bar_count,'maximum_SVG_coordinate_residual_points':svg_residual,
 'html_sha256':hashlib.sha256((B/'chapters/ch12.html').read_bytes()).hexdigest()},indent=2))
