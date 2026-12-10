"""Independent mathematical/numerical C10 checks; imports no author code."""
from pathlib import Path
from collections import Counter
from fractions import Fraction
import itertools, math, json, hashlib
import re
import xml.etree.ElementTree as ET
import numpy as np
import sympy as sp
import mpmath as mp
from scipy.integrate import quad
from scipy.optimize import brentq

B=Path(__file__).resolve().parents[1]
checks=0
def ok(x):
    global checks
    assert bool(x)
    checks+=1

# Enumerate particles by weak compositions, independently of cartesian lists.
def comp(N,G):
    if G==1:
        yield (N,)
    else:
        for j in range(N+1):
            for tail in comp(N-j,G-1):yield (j,)+tail
for G in range(1,8):
    for N in range(9):
        hist=Counter(tuple(sorted(v)) for v in comp(N,G))
        ok(sum(hist.values())==math.comb(N+G-1,N))
        ok(sum(math.factorial(N)//math.prod(math.factorial(j) for j in v) for v in comp(N,G))==G**N)
        for v,multiplicity in hist.items():
            p=Counter(v)
            ok(multiplicity==math.factorial(G)//math.prod(math.factorial(j) for j in p.values()))

# Exact fixed-N recurrence and conditioning on two excited modes.
q=[Fraction(1),Fraction(2,5),Fraction(3,7)]
Z=[sum((math.prod(a**j for a,j in zip(q,v)) for v in comp(N,3)),Fraction(0)) for N in range(12)]
for N in range(1,12):
    ok(N*Z[N]==sum(sum(a**r for a in q)*Z[N-r] for r in range(1,N+1)))
    p=sum((q[1]**i*q[2]**j for i in range(N+1) for j in range(N+1-i)),Fraction(0))*(1-q[1])*(1-q[2])
    ok(p/((1-q[1])*(1-q[2]))==Z[N])

# Geometric cumulants and energy fourth-moment formula, symbolic differentiation.
x=sp.symbols('x',positive=True)
f=x/(1-x)
D=lambda v:sp.factor(x*sp.diff(v,x))
c2=D(f); c3=D(c2); c4=D(c3)
ok(sp.factor(c2-f-f*f)==0)
ok(sp.factor(c3-f-3*f*f-2*f**3)==0)
ok(sp.factor(c4-f-7*f*f-12*f**3-6*f**4)==0)
t=sp.symbols('t')
a,b,c=sp.symbols('a b c')
ok(sp.expand(sp.series(sp.exp(a*t*t/2+b*t**3/6+c*t**4/24),t,0,5).removeO()).coeff(t,4)*24==3*a*a+c)

# Conservative entropy and critical-shell bounds, including small integer cases.
for N in range(1,32):
    for G in range(1,17):
        f0=N/G
        exact=math.log(math.comb(N+G-1,N))
        lead=G*((1+f0)*math.log1p(f0)-f0*math.log(f0))
        bound=3+math.log(N+G)+math.log(N)+math.log(G)+math.log1p(f0)
        ok(abs(exact-lead)<=bound)
for radius in range(1,17):
    ss=sum(1/(i*i+j*j+k*k) for i in range(-radius,radius+1) for j in range(-radius,radius+1) for k in range(-radius,radius+1) if 0<i*i+j*j+k*k<=radius*radius)
    ok(ss<=26*radius)
ok(sum(1/j**2 for j in range(1,10001))<2)

data=json.loads((B/'research/ch10-numerics.json').read_text())

# Independent quadrature with p=sqrt(x): handles the critical endpoint by a
# removable value and uses no polylog/zeta routine in bulk-curve checks.
def bose_quad(s,alpha):
    def integrand(v):
        if v==0:
            return 2. if alpha==0 and s==1.5 else 0.
        y=v*v+alpha
        return 2*v**(2*s-1)*math.exp(-y)/(-math.expm1(-y))
    cuts=[0.,math.sqrt(alpha),1.,3.,8.,math.inf] if 0<alpha<1 else [0.,1.,3.,8.,math.inf]
    cuts=sorted(set(cuts))
    return sum(quad(integrand,l,r,epsabs=3e-11,epsrel=3e-11,limit=250)[0] for l,r in zip(cuts,cuts[1:]))/math.gamma(s)
zeta3=bose_quad(1.5,0)
zeta5=bose_quad(2.5,0)
ok(abs(zeta3-data['zeta']['3/2'])<3e-12)
ok(abs(zeta5-data['zeta']['5/2'])<3e-12)
bulk=np.asarray(data['bulk_curve'])
bulkmax=0.
for row in bulk:
    temp,alpha,ground,energy,pressure,heat=row
    eta=zeta3/temp**1.5
    g3=bose_quad(1.5,alpha)
    g5=bose_quad(2.5,alpha)
    if temp>1:
        ok(abs(g3-eta)<1e-11)
        cv=3.75*g5/g3-2.25*g3/bose_quad(.5,alpha)
    else:
        cv=3.75*zeta5/zeta3*temp**1.5
    expected=[max(1-temp**1.5,0),1.5*temp*g5/eta,g5/eta,cv]
    bulkmax=max(bulkmax,float(max(abs(np.array(expected)-row[2:]))))
ok(bulkmax<2e-10)

# Direct power series, with explicit remainder, for every dilute saved point.
def bose_series(s,z):
    if z==0:return 0.
    terms=[]
    for ell in range(1,2000):
        terms.append(z**ell/ell**s)
        if z**(ell+1)/((ell+1)**s*(1-z))<1e-17:return math.fsum(terms)
    raise AssertionError('series limit')
classicalmax=0.
for eta,z,pr,approx,bound in data['classical_curve']:
    eta2=bose_series(1.5,z);pr2=bose_series(2.5,z)/eta
    ok(abs(eta2-eta)<2e-14)
    classicalmax=max(classicalmax,abs(pr2-pr))
    ok(abs(pr2-approx)<=bound)
    aa=2**-1.5
    ok(abs(z-eta+aa*eta*eta)<=(2*aa*aa+3**-1.5)*eta**3/(1-eta))
    entropy=2.5*pr2-math.log(z)
    ok(abs(entropy-(2.5-math.log(eta)))<=3.5*aa*eta/(1-eta))

# Independent lattice degeneracies from convolution of the 1D squared-integer
# histogram, rather than the author's three-dimensional array enumeration.
finite_residual=0.
finite_ground_change=0.
for row in data['finite_box_curve']:
    N,temp,alpha,cut=row['N'],row['T_over_Tc'],row['minus_log_z'],row['cube_cut']
    b=math.pi*(zeta3/N)**(2/3)/temp
    one=np.bincount(np.arange(-cut-2,cut+3,dtype=int)**2)
    degeneracy=np.convolve(np.convolve(one,one),one)
    qq=np.arange(1,len(degeneracy))
    ex=np.sum(degeneracy[1:]/np.expm1(alpha+b*qq))
    ground=1/math.expm1(alpha)
    residual=abs(ground+ex-N)
    finite_residual=max(finite_residual,residual/N)
    tail=6*math.exp(-b*cut*cut)/(b*cut)*(1+math.sqrt(math.pi/b))**2
    ok(tail/N<1e-15)
    ok(abs(tail-row['occupation_tail_bound'])<1e-28)
    ok(abs(ground/N-row['N0_over_N'])<2e-15)
ok(finite_residual<4e-12)

# Finite fixed-mean response independently obtained by differentiating the
# constraint with high-precision implicit roots, compared with the covariance.
mp.mp.dps=60
eps=list(map(mp.mpf,['0','.7','1.8','4.2']))
number=mp.mpf('11.3')
def finite_state(T):
    alpha=mp.findroot(lambda al:sum(1/mp.expm1(al+e/T) for e in eps)-number,(mp.mpf('.02'),mp.mpf('.12')))
    ff=[1/mp.expm1(alpha+e/T) for e in eps]
    return ff,sum(e*v for e,v in zip(eps,ff))
T=mp.mpf('1.17')
ff,en=finite_state(T)
cov=[v*(1+v) for v in ff]
A=sum(e*e*v for e,v in zip(eps,cov));BB=sum(e*v for e,v in zip(eps,cov));C=sum(cov)
response=(A-BB*BB/C)/T**2
derivative=mp.diff(lambda temp:finite_state(temp)[1],T)
ok(abs(response-derivative)<mp.mpf('1e-45'))

# Printed illustrative solutions recomputed with decimal SI inputs.
h=mp.mpf('6.62607015e-34');kb=mp.mpf('1.380649e-23');mass=mp.mpf('1.44316e-25');density=mp.mpf('1e20')
Tc=h*h/(2*mp.pi*mass*kb)*(density/mp.zeta(mp.mpf('1.5')))**(mp.mpf(2)/3)
ok(abs(Tc-mp.mpf(str(data['solution_values']['Tc_K'])))<mp.mpf('1e-20'))
ok(abs(mp.sqrt(1+mp.mpf(1)/1000)-mp.mpf(str(data['solution_values']['mean_ground1000_relative_sd'])))<mp.mpf('1e-14'))

# Actual SVG coordinates, including retained vertices after SVG simplification.
NS={'s':'http://www.w3.org/2000/svg'}
svg_vertices=0
svg_error=0.
def coords(path):
    return np.array([float(v) for v in re.findall(r'[-+]?(?:\d*\.\d+|\d+)(?:[eE][-+]?\d+)?',path.get('d'))]).reshape(-1,2)
def geometry(filename,ident,xx,yy,logx=False,logy=False):
    global svg_error,svg_vertices
    root=ET.parse(B/'figures'/filename).getroot()
    group=next(g for g in root.iter() if g.get('id')==ident)
    points=coords(group.find('s:path',NS))
    xx=np.log10(xx) if logx else np.asarray(xx)
    yy=np.log10(yy) if logy else np.asarray(yy)
    # Matplotlib preserves first/last coordinates, simplifying only interiors.
    recovered=xx[0]+(points[:,0]-points[0,0])*(xx[-1]-xx[0])/(points[-1,0]-points[0,0])
    indices=np.array([np.argmin(abs(xx-v)) for v in recovered])
    expectedx=points[0,0]+(xx[indices]-xx[0])*(points[-1,0]-points[0,0])/(xx[-1]-xx[0])
    expectedy=points[0,1]+(yy[indices]-yy[0])*(points[-1,1]-points[0,1])/(yy[-1]-yy[0])
    error=max(max(abs(expectedx-points[:,0])),max(abs(expectedy-points[:,1])))
    svg_error=max(svg_error,float(error));svg_vertices+=len(points)
    ok(error<3e-6)
    return points

for ident,col in [('line2d_13',3),('line2d_30',4),('line2d_50',5)]:
    geometry('ch10-thermodynamics.svg',ident,bulk[:,0],bulk[:,col])
geometry('ch10-thermodynamics.svg','line2d_15',bulk[:,0],1.5*bulk[:,0])
cl=np.asarray(data['classical_curve'])
geometry('ch10-classical-fluctuations.svg','line2d_16',cl[:,0],cl[:,2])
baseline=geometry('ch10-classical-fluctuations.svg','line2d_17',cl[:,0],cl[:,3])
mean=np.geomspace(.01,1000,250)
for ident,G in [('line2d_100',1),('line2d_101',10),('line2d_102',100)]:
    geometry('ch10-classical-fluctuations.svg',ident,mean,1+mean/G,True,True)

fins=data['finite_box_curve']
for N,ident1,ident2 in [(100,'line2d_15','line2d_39'),(1000,'line2d_16','line2d_40'),(10000,'line2d_17','line2d_41')]:
    rows=[v for v in fins if v['N']==N]
    temps=np.array([v['T_over_Tc'] for v in rows])
    geometry('ch10-condensation.svg',ident1,temps,[v['N0_over_N'] for v in rows])
    geometry('ch10-condensation.svg',ident2,temps,[-v['T_over_Tc']*v['minus_log_z'] for v in rows])
tt=np.linspace(.01,1.65,250)
geometry('ch10-condensation.svg','line2d_14',tt,np.maximum(1-tt**1.5,0))
short=bulk[bulk[:,0]<=1.65]
geometry('ch10-condensation.svg','line2d_42',short[:,0],-short[:,0]*short[:,1])

# Bose-function figure values independently reconstructed by quadrature.
zz=np.r_[np.linspace(0,.95,100),1-np.geomspace(.05,1e-6,70),1.]
for s,ident in [(1.5,'line2d_13'),(2.5,'line2d_14')]:
    yy=[bose_quad(s,-math.log(z)) if 0<z<1 else (0 if z==0 else bose_quad(s,0)) for z in zz]
    geometry('ch10-bose-functions.svg',ident,zz,yy)
alphas=np.geomspace(1e-4,3,180)
for s,ident in [(.5,'line2d_97'),(1,'line2d_98'),(1.5,'line2d_99')]:
    geometry('ch10-bose-functions.svg',ident,alphas,[bose_quad(s,al) for al in alphas],True,True)

# Check the actual bar widths and not just plotted numeric labels.
root=ET.parse(B/'figures/ch10-counting.svg').getroot()
widths={c:[] for c in ['#dec48e','#e6a7bd']}
for path in root.findall('.//s:path',NS):
    for color in widths:
        if f'fill: {color}' in path.get('style',''):
            pp=coords(path);widths[color].append(float(np.ptp(pp[:,0])))
ok(len(widths['#dec48e'])==len(widths['#e6a7bd'])==10)
ok(max(widths['#dec48e'])-min(widths['#dec48e'])<1e-6)
weights=data['finite_count']['labeled_weights']
ok(np.max(abs(np.array(widths['#e6a7bd'])/widths['#dec48e'][0]-weights))<2e-7)

# Actual rigorous-envelope polygon against the same coordinate axes as baseline.
root=ET.parse(B/'figures/ch10-classical-fluctuations.svg').getroot()
poly=next(g for g in root.iter() if g.get('id')=='PolyCollection_1')
pp=coords(poly.find('.//s:path',NS))
use=poly.find('.//s:use',NS)
pp=pp+np.array([float(use.get('x','0')),float(use.get('y','0'))])
sx=(baseline[-1,0]-baseline[0,0])/(cl[-1,0]-cl[0,0])
sy=(baseline[-1,1]-baseline[0,1])/(cl[-1,3]-cl[0,3])
for point in pp:
    eta=cl[0,0]+(point[0]-baseline[0,0])/sx
    idx=int(np.argmin(abs(cl[:,0]-eta)))
    yval=cl[0,3]+(point[1]-baseline[0,1])/sy
    ok(min(abs(yval-(cl[idx,3]-cl[idx,4])),abs(yval-(cl[idx,3]+cl[idx,4])))<2e-8)

print(json.dumps({'assertions':checks,'bulk_quadrature_max_difference':bulkmax,
 'dilute_series_pressure_max_difference':classicalmax,'expanded_lattice_max_relative_number_residual':finite_residual,
 'finite_response_derivative_difference':str(abs(response-derivative)),
 'actual_SVG_curve_vertices_checked':svg_vertices,'maximum_SVG_coordinate_residual_points':svg_error,
 'Tc_K_independent':str(Tc),'html_sha256':hashlib.sha256((B/'chapters/ch10.html').read_bytes()).hexdigest()},indent=2))
