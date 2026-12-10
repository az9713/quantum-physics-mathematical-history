"""Independent C13 symbolic, numerical and actual-SVG checks. No author imports."""
from pathlib import Path
import json, math, hashlib, re
import xml.etree.ElementTree as ET
import numpy as np
import sympy as S
import mpmath as mp
from scipy.integrate import quad, solve_ivp
from scipy.linalg import eigh_tridiagonal
from numpy.polynomial.legendre import leggauss

B=Path(__file__).resolve().parents[1]
checks=0
def ok(x):
    global checks
    assert bool(x)
    checks+=1
data=json.loads((B/'code/ch13-results.json').read_text())
records={r['id']:r for r in data['figures']}

# Independent symbolic Hermite construction/differential equation/orthogonality.
x=S.symbols('x',real=True)
polys=[S.Integer(1)]
for n in range(1,9):polys.append(S.expand(2*x*polys[-1]-S.diff(polys[-1],x)))
for n,p in enumerate(polys):
    ok(S.expand(S.diff(p,x,2)-2*x*S.diff(p,x)+2*n*p)==0)
    ok(S.expand(p-S.hermite(n,x))==0)
    for k in range(n):
        ok(S.integrate(p*polys[k]*S.exp(-x*x),(x,-S.oo,S.oo))==0)
mp.mp.dps=75
tails=[]
for n,p in enumerate(polys[:3]):
    fun=S.lambdify(x,p,'mpmath')
    density=lambda v:fun(v)**2*mp.exp(-v*v)/(mp.sqrt(mp.pi)*2**n*mp.factorial(n))
    ok(abs(mp.quad(density,[-mp.inf,0,mp.inf])-1)<mp.mpf('1e-65'))
    tail=2*mp.quad(density,[mp.sqrt(2*n+1),mp.inf]);tails.append(str(tail))
    ok(abs(tail-records['13.1']['exterior_weights'][n])<mp.mpf('2e-14'))

# Two-mode continuity checked from its complex wave, not the printed formulas.
tau=S.symbols('tau',real=True)
psi=S.sin(S.pi*x)*S.exp(-S.I*tau)+S.sin(2*S.pi*x)*S.exp(-4*S.I*tau)
rho=S.expand_complex(psi*S.conjugate(psi))
current=S.expand_complex(2/S.pi**2*S.im(S.conjugate(psi)*S.diff(psi,x)))
ok(S.trigsimp(S.diff(rho,tau)+S.diff(current,x))==0)
left=S.integrate(S.expand_trig(rho),(x,0,S.Rational(1,2)))
ok(S.trigsimp(S.expand_complex(left-S.Rational(1,2)-4*S.cos(3*tau)/(3*S.pi)))==0)
ok(S.trigsimp(current.subs(x,S.Rational(1,2))-4*S.sin(3*tau)/S.pi)==0)

# Independently derive all position and cosine-potential matrix elements by
# Gaussian quadrature; this matrix is also used in the independent ODE.
nodes,weights=leggauss(160)
grid=(nodes+1)/2;weights=weights/2
indices=np.arange(1,81)
waves=np.sqrt(2)*np.sin(np.pi*indices[:,None]*grid[None,:])
cmat=(waves*(weights*np.cos(2*np.pi*grid)))@waves.T
xmat=(waves*(weights*(grid-.5)))@waves.T
ok(abs(cmat[0,0]+.5)<3e-14)
ok(abs(cmat[2,0]-.5)<3e-14)
ok(np.max(abs(np.delete(cmat[:,0],[0,2])))<4e-14)
ok(abs(xmat[1,0]+16/(9*np.pi**2))<3e-14)
for m in range(1,16):
    for n in range(1,16):
        exact=-8*m*n/(np.pi**2*(m*m-n*n)**2) if (m+n)%2 else 0.
        ok(abs(xmat[m-1,n-1]-exact)<4e-14)

# Actual fixed-point iteration at the edge and interior of the proved region.
pert_errors=[]
for g in [-.375,-.3,-.1,.1,.3,.375]:
    eta=np.zeros(79)
    for j in range(1000):
        full=np.r_[1.,eta]
        d=g*(cmat@full)[0]
        new=(d*eta-g*(cmat@full)[1:])/(indices[1:]**2-1)
        if np.linalg.norm(new-eta)<1e-17:break
        eta=new
    eta=new
    ok(j<1000)
    ok(np.linalg.norm(eta)<=2*abs(g)/3+1e-14)
    lead=np.zeros(79);lead[1]=-g/16
    ok(np.linalg.norm(eta-lead)<=5*g*g/9+1e-14)
    E=1+g*(cmat@np.r_[1.,eta])[0]
    approx=1-g/2-g*g/32
    ok(abs(E-approx)<=5*abs(g)**3/9)
    # Independent odd-label Jacobi realization rather than full matrix eigh.
    odd=np.arange(1,81,2,dtype=float)
    diag=odd*odd;diag[0]-=g/2
    direct=eigh_tridiagonal(diag,np.full(len(odd)-1,g/2),select='i',select_range=(0,0))[0][0]
    ok(abs(E-direct)<4e-12)
    pert_errors.append(float(abs(E-approx)))

# High-precision reduced parity Jacobi matrix, compared with all saved residuals.
max_mp_difference=mp.mpf(0)
for r in records['13.3']['high_precision_checks']:
    g=mp.mpf(r['g']);nn=6
    H=mp.diag([mp.mpf((2*j+1)**2) for j in range(nn)])
    H[0,0]-=g/2
    for j in range(nn-1):H[j,j+1]=H[j+1,j]=g/2
    vals,vectors=mp.eigsy(H)
    mu=vals[0];res2=g*g*vectors[nn-1,0]**2/4
    width=res2/(mp.mpf(23)/8-mu)
    max_mp_difference=max(max_mp_difference,abs(mu-mp.mpf(r['mu'])))
    ok(abs(mu-mp.mpf(r['mu']))<mp.mpf('1e-65'))
    ok(abs(res2/mp.mpf(r['full_residual_squared'])-1)<mp.mpf('1e-55'))
    ok(abs(width/mp.mpf(r['residual_lower_bound_width'])-1)<mp.mpf('1e-55'))
    # Larger parity section's energy falls within the residual interval.
    HH=mp.diag([mp.mpf((2*j+1)**2) for j in range(10)]);HH[0,0]-=g/2
    for j in range(9):HH[j,j+1]=HH[j+1,j]=g/2
    deeper=mp.eigsy(HH,eigvals_only=True)[0]
    ok(mu-width<=deeper<=mu)

# Full physical-picture ODE; author used interaction-picture oscillatory matrix.
# Independently integrated potential matrix above, tighter tolerances.
pulse_diffs=[]
def first_amplitude(omega):
    return -.01j*(16/(9*np.pi**2))*quad_complex(omega)
def quad_complex(omega):
    re=quad(lambda s:math.cos(3*s)*math.cos(omega*s),0,12,epsabs=1e-13)[0]
    im=quad(lambda s:math.sin(3*s)*math.cos(omega*s),0,12,epsabs=1e-13)[0]
    return re+1j*im
for r in records['13.4']['finite_basis_checks']:
    omega=r['omega_star']
    first=first_amplitude(omega)
    ok(abs(abs(first)**2-r['P2_first_order'])<2e-16)
    for N in [12,24]:
        energies=np.arange(1,N+1,dtype=float)**2
        potential=-.01*xmat[:N,:N]
        def rhs(t,y):return -1j*(energies*y+math.cos(omega*t)*(potential@y))
        initial=np.zeros(N,complex);initial[0]=1
        sol=solve_ivp(rhs,(0,12),initial,method='DOP853',rtol=8e-13,atol=1e-14)
        ok(sol.success)
        final=sol.y[:,-1]
        ok(abs(np.vdot(final,final).real-1)<1e-11)
        weight=float(abs(final[1])**2)
        difference=abs(weight-r[f'P2_N{N}']);pulse_diffs.append(difference)
        ok(difference<2e-12)
        rem=math.expm1(.06)-.06
        ok(abs(weight-abs(first)**2)<=2*abs(first)*rem+rem*rem)

# Canonical finite-cutoff algebra and ordered-product defect independently exact.
for size in range(1,12):
    a=S.zeros(size)
    for j in range(1,size):a[j-1,j]=S.sqrt(j)
    Q=(a+a.T)/S.sqrt(2);P=S.I*(a.T-a)/S.sqrt(2)
    defect=S.eye(size);defect[-1,-1]-=size
    ok(S.simplify(Q*P-P*Q-S.I*defect)==S.zeros(size))
Qfull=S.zeros(3)
for j in range(2):Qfull[j,j+1]=Qfull[j+1,j]=S.sqrt(S.Rational(j+1,2))
ok((Qfull*Qfull)[:2,:2]-Qfull[:2,:2]**2==S.diag(0,1))

# Exact 2-level rotating-frame exponential and gauge/current product-rule signs.
delta,v,hb=S.symbols('delta v hb',real=True,nonzero=True)
K=S.Matrix([[-hb*delta/2,v],[v,hb*delta/2]])
ok(K*K==(v*v+hb*hb*delta*delta/4)*S.eye(2))
q=S.symbols('q',real=True);tt=S.symbols('tt',real=True)
chi=x*x*tt+x*tt*tt
wave=S.exp(-x*x)*S.exp(-S.I*tt)
A=x+tt
primed=S.exp(S.I*q*chi)*wave
pi=lambda f:-S.I*S.diff(f,x)-q*A*f
pip=lambda f:-S.I*S.diff(f,x)-q*(A+S.diff(chi,x))*f
ok(S.simplify(pip(primed)-S.exp(S.I*q*chi)*pi(wave))==0)
ok(S.simplify(pip(pip(primed))-S.exp(S.I*q*chi)*pi(pi(wave)))==0)
ok(S.simplify(S.I*S.diff(primed,tt)-S.exp(S.I*q*chi)*(S.I*S.diff(wave,tt)-q*S.diff(chi,tt)*wave))==0)

# Inspect serialized SVG paths using the actual axis tick calibration, not a
# guessed y normalization. The SVG simplifier retains a subset of data vertices.
NS={'s':'http://www.w3.org/2000/svg'}
svg_vertices=0
svg_errors={}
def point_array(path):
    return np.array([float(v) for v in re.findall(r'[-+]?(?:\d*\.\d+|\d+)(?:[eE][-+]?\d+)?',path.get('d'))]).reshape(-1,2)
def svg_curve(file,ident,axis_number,xlimits,formula,tolerance,logy=False):
    global svg_vertices
    root=ET.parse(B/'figures'/file).getroot()
    group=next(g for g in root.iter() if g.get('id')==ident)
    path=group.find('s:path',NS)
    if path is not None:
        points=point_array(path);clipref=path.get('clip-path')
    else:
        path=group.find('.//s:path',NS);points=point_array(path)
        use=group.find('.//s:use',NS)
        if use is not None:points+=np.array([float(use.get('x','0')),float(use.get('y','0'))])
        clipped=next(g for g in group.iter() if g.get('clip-path'))
        clipref=clipped.get('clip-path')
    clipid=clipref[5:-1]
    clip=next(g for g in root.iter() if g.get('id')==clipid).find('s:rect',NS)
    xx=xlimits[0]+(points[:,0]-float(clip.get('x')))*(xlimits[1]-xlimits[0])/float(clip.get('width'))
    axis=next(g for g in root.iter() if g.get('id')==f'matplotlib.axis_{axis_number}')
    calibration=[]
    for tick in axis:
        if not tick.get('id','').startswith('ytick_'):continue
        text=tick.find('.//s:text',NS)
        if text is None:continue
        string=''.join(''.join(text.itertext()).split()).replace('\u2212','-')
        val=float(string[2:]) if logy and string.startswith('10') else float(string)
        line=tick.find('.//s:path',NS)
        if line is not None:
            yy=point_array(line)[0,1]
        else:
            yy=float(tick.find('.//s:use',NS).get('y'))
        calibration.append((val,yy))
    (v0,p0),(v1,p1)=calibration[0],calibration[-1]
    ys=v0+(points[:,1]-p0)*(v1-v0)/(p1-p0)
    if logy:ys=10**ys
    exact=np.array([formula(v) for v in xx])
    error=float(max(abs(ys-exact))) if exact.ndim==1 else float(max(np.min(abs(ys[:,None]-exact),axis=1)))
    svg_errors[f'{file}:{ident}']=error;svg_vertices+=len(xx)
    if error>=tolerance:raise AssertionError((file,ident,error,tolerance))
    ok(error<tolerance)

for n,ident,axis in [(0,'line2d_19',2),(1,'line2d_40',4),(2,'line2d_61',6)]:
    poly=S.lambdify(x,polys[n],'numpy')
    fn=lambda z,n=n,poly=poly:float(poly(z)**2*math.exp(-z*z)/(math.sqrt(math.pi)*2**n*math.factorial(n)))
    svg_curve('ch13-oscillator-tails.svg',ident,axis,(-4.5,4.5),fn,2e-8)
for time,ident in [(0,'line2d_21'),(math.pi/6,'line2d_22'),(math.pi/3,'line2d_23')]:
    fn=lambda z,time=time:float(abs(math.sin(math.pi*z)*np.exp(-1j*time)+math.sin(2*math.pi*z)*np.exp(-4j*time))**2)
    svg_curve('ch13-box-current.svg',ident,2,(0,1),fn,5e-8)
fn=lambda z:2/math.pi**2*(math.sin(2*math.pi*z)*math.pi*math.cos(math.pi*z)-math.sin(math.pi*z)*2*math.pi*math.cos(2*math.pi*z))
svg_curve('ch13-box-current.svg','line2d_45',4,(0,1),fn,3e-8)
svg_curve('ch13-box-current.svg','line2d_65',6,(0,2*math.pi/3),lambda z:.5+4/(3*math.pi)*math.cos(3*z),2e-8)
def jacobi_energy(g):
    odd=np.arange(1,18,2,dtype=float)
    dd=odd*odd;dd[0]-=g/2
    return float(eigh_tridiagonal(dd,np.full(len(odd)-1,g/2),select='i',select_range=(0,0))[0][0])
svg_curve('ch13-perturbation.svg','line2d_21',2,(-.33,.33),jacobi_energy,2e-9)
svg_curve('ch13-perturbation.svg','line2d_22',2,(-.33,.33),lambda z:1-z/2-z*z/32,2e-9)
svg_curve('ch13-perturbation.svg','line2d_47',4,(-.33,.33),lambda z:abs(jacobi_energy(z)-(1-z/2-z*z/32)),2e-11,True)
svg_curve('ch13-perturbation.svg','line2d_48',4,(-.33,.33),lambda z:5*abs(z)**3/9,2e-9,True)
def pulse_formula(om):
    def f(d):return 12*np.exp(6j*d)*np.sinc(6*d/np.pi)
    amp=-.01j*8/(9*np.pi**2)*(f(3+om)+f(3-om))
    return float(abs(amp)**2)
svg_curve('ch13-pulse.svg','line2d_29',2,(1.8,4.2),pulse_formula,3e-12)
def pulse_bounds(om):
    weight=pulse_formula(om);rem=math.expm1(.06)-.06
    err=2*math.sqrt(weight)*rem+rem*rem
    return [max(0,weight-err),weight+err]
svg_curve('ch13-pulse.svg','PolyCollection_1',2,(1.8,4.2),pulse_bounds,4e-12)

print(json.dumps({'assertions':checks,'oscillator_exterior_weights_independent':tails,
 'max_mp_ground_energy_difference':str(max_mp_difference),
 'max_independent_finite_pulse_weight_difference':max(pulse_diffs),
 'actual_SVG_curve_vertices_checked':svg_vertices,'actual_SVG_data_errors':svg_errors,
 'html_sha256':hashlib.sha256((B/'chapters/ch13.html').read_bytes()).hexdigest()},indent=2))
