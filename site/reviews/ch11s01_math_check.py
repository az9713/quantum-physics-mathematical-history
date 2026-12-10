"""Independent modern-mathematics checks for C11-S01. No author imports."""
from pathlib import Path
import math,json,hashlib,re
import numpy as np
import sympy as S
import mpmath as mp
from scipy.integrate import quad
from scipy.linalg import eigh
from scipy.special import erf
import xml.etree.ElementTree as ET

B=Path(__file__).resolve().parents[1]
data=json.loads((B/'code/ch11s01-results.json').read_text())
checks=0
def ok(x):
    global checks
    assert bool(x)
    checks+=1
def cq(f,a,b):
    return quad(lambda x:float(np.real(f(x))),a,b,epsabs=3e-13,epsrel=3e-13,limit=500)[0]+1j*quad(lambda x:float(np.imag(f(x))),a,b,epsabs=3e-13,epsrel=3e-13,limit=500)[0]

# Retarded response independently from phase-averaged Hamilton impulse terms.
mp.mp.dps=55
I=mp.mpf('.8');aa=mp.mpf('1.3');kappa=mp.mpf('.4');omega_r=mp.mpf('1.1')
omega=omega_r+kappa*I;z=mp.mpc('.7','.9')
amp=mp.sqrt(2*aa*I);amprime=aa/amp
for v in [mp.mpf('0'),mp.mpf('.3'),mp.mpf('1.2')]:
    def impulse(th):
        di0=amprime*mp.cos(th);dt0=-amp*mp.sin(th)
        div=amprime*mp.cos(th+omega*v);dtv=-amp*mp.sin(th+omega*v)
        return div*dt0-dtv*di0+v*kappa*dtv*dt0
    avg=mp.quad(impulse,[0,2*mp.pi])/(2*mp.pi)
    ok(abs(avg-(aa*mp.sin(omega*v)+aa*I*kappa*v*mp.cos(omega*v)))<mp.mpf('1e-48'))
integrated=mp.quad(lambda v:mp.exp(1j*z*v)*(aa*mp.sin(omega*v)+aa*I*kappa*v*mp.cos(omega*v)),[0,mp.inf])
target=aa*(omega/(omega*omega-z*z)-I*kappa*(omega*omega+z*z)/(omega*omega-z*z)**2)
ok(abs(integrated-target)<mp.mpf('1e-36'))

# Symbolic derivative-to-difference remainder for a complex multivariate test.
v,h=S.symbols('v h',real=True);p,q=S.symbols('p q',real=True)
G=lambda p,q:p**3*q+S.I*p*q*q
base=G(p,q);path=G(p+2*h*v,q-h*v)
direction=2*S.diff(base,p)-S.diff(base,q)
rem=h*S.integrate((1-v)*(4*S.diff(base,p,2)-4*S.diff(base,p,q)+S.diff(base,q,2)).subs({p:p+2*h*v,q:q-h*v},simultaneous=True),(v,0,1))
ok(S.expand((G(p+2*h,q-h)-base)/h-direction-rem)==0)

# Independent S_T through direct elementary exponentials, including its limit.
def st(E,T):return T if abs(E)<1e-14 else np.expm1(1j*E*T)/(1j*E)
def double_integral(EF,EI,EJ,T):
    inner=lambda t:t if abs(EJ-EI)<1e-14 else np.expm1(1j*(EJ-EI)*t)/(1j*(EJ-EI))
    return cq(lambda t:np.exp(1j*(EF-EJ)*t)*inner(t),0,T)
for EF,EI,EJ,T in [(1.,0.,2.3,.7),(0.,0.,1.2,1.1),(0.,0.,0.,.8),(1.1,.3,.3,.9)]:
    val=double_integral(EF,EI,EJ,T)
    ok(abs(val)<=T*T/2+1e-13)
    if EJ!=EI:
        represented=(st(EF-EI,T)-st(EF-EJ,T))/(1j*(EJ-EI))
        ok(abs(val-represented)<2e-13)
    if EF==EI==EJ:ok(abs(val-T*T/2)<2e-14)

# Rebuild the finite atom+two-mode model using photon-first basis ordering and
# direct creation/annihilation edges, rather than a tensor-product generator.
Dip=np.zeros((4,4),complex)
for r,s,w in [(0,2,1),(1,2,1),(0,3,1),(1,3,-2.5)]:Dip[r,s]=Dip[s,r]=w
atom=np.array([0.,1.,3.,5.]);wa,wb=2.,1.
def model(cut):
    states=[(m,na,nb) for na in range(cut+1) for nb in range(cut+1-na) for m in range(4)]
    lookup={s:j for j,s in enumerate(states)}
    energies=np.array([atom[m]+wa*na+wb*nb for m,na,nb in states])
    V=np.zeros((len(states),len(states)),complex)
    for col,(m,na,nb) in enumerate(states):
        for mode,om,number in [(0,wa,na),(1,wb,nb)]:
            for newatom in range(4):
                if Dip[newatom,m]==0:continue
                if number:
                    occ=[na,nb];occ[mode]-=1
                    V[lookup[(newatom,*occ)],col]+=-1j*math.sqrt(om*number)*Dip[newatom,m]
                if na+nb<cut:
                    occ=[na,nb];occ[mode]+=1
                    V[lookup[(newatom,*occ)],col]+=1j*math.sqrt(om*(number+1))*Dip[newatom,m]
    return states,lookup,energies,V
states,lookup,energies,V=model(2)
II=lookup[(0,1,0)];FF=lookup[(1,0,1)]
ok(np.max(abs(V-V.conj().T))==0)
parity=np.diag([(-1)**(na+nb) for m,na,nb in states])
ok(np.max(abs(parity@V+V@parity))==0)
products=V[FF,:]*V[:,II]
nonzero=np.flatnonzero(abs(products)>1e-14)
ok(len(nonzero)==4)
T=data['finite_time']['time'];xi=data['finite_time']['xi']
second=-sum(products[j]*double_integral(energies[FF],energies[II],energies[j],T) for j in nonzero)
saved_second=complex(*data['finite_time']['second_order_coefficient'])
ok(abs(second-saved_second)<2e-14)
on_shell=sum(products[j]/(energies[II]-energies[j]) for j in nonzero)
ok(abs(on_shell)<3e-15)
evals,evecs=eigh(np.diag(energies)+xi*V)
exact=np.exp(1j*energies[FF]*T)*np.sum(evecs[FF,:]*evecs[II,:].conj()*np.exp(-1j*evals*T))
saved_exact=complex(*data['finite_time']['exact_amplitude'])
ok(abs(exact-saved_exact)<3e-15)
normV=np.linalg.svd(V,compute_uv=False)[0]
parity_bound=(abs(xi)*normV*T)**4/24
ok(abs(exact-xi*xi*second)<=parity_bound)
ok(abs(normV-data['finite_time']['norm_V'])<3e-14)
# A larger cutoff has exactly the same second coefficient, not necessarily the
# same full amplitude. No removal of the cutoff is inferred.
ss,ll,ee,V3=model(3);ii=ll[(0,1,0)];ff=ll[(1,0,1)]
pp=V3[ff,:]*V3[:,ii]
second3=-sum(pp[j]*double_integral(ee[ff],ee[ii],ee[j],T) for j in np.flatnonzero(abs(pp)>1e-14))
ok(abs(second3-second)<1e-14)

# Exact profiles, independently using |integrated exponential|^2.
er=data['energy_resolution'];es=np.array(er['energy'])
profile_error=0.
for it,T in enumerate(er['times']):
    expected=np.array([abs(st(E,T))**2/(2*np.pi*T) for E in es])
    profile_error=max(profile_error,float(max(abs(expected-er['profiles'][it]))))
ok(profile_error<1e-13)
tail_error=0.
for T,tail,bound in zip(er['tail_times'],er['tails'],er['upper_bounds']):
    xx=mp.mpf(str(er['window_halfwidth']))*mp.mpf(str(T))
    value=1-2/mp.pi*(mp.si(xx)+(mp.cos(xx)-1)/xx)
    tail_error=max(tail_error,float(abs(value-tail)))
    ok(0<=value<=bound+mp.mpf('1e-14'))
ok(tail_error<2e-14)
# Integral normalization regulator formula and a nontrivial approximate identity.
for a in [.04,.3,1.1]:
    numerical=quad(lambda u:2*math.exp(-a*u)*(np.sinc(u/np.pi)**2),0,np.inf,epsabs=1e-11,limit=500)[0]
    analytic=2*math.atan(2/a)-a/2*math.log1p(4/(a*a))
    ok(abs(numerical-analytic)<2e-10)
for T in [2.,8.,32.]:
    numerical=quad(lambda E:2*abs(st(E,T))**2/(2*np.pi*T)*math.exp(-E*E),0,10,epsabs=3e-12,limit=500)[0]
    analytic=erf(T/2)-2/(math.sqrt(math.pi)*T)*(1-math.exp(-T*T/4))
    ok(abs(numerical-analytic)<2e-11)

# Actual two-time coefficient in a compact continuum window with one intermediate
# energy EJ=2, EI=0, unit matrix-element product and w=(1-4E²)². Its predicted
# coefficient rate is 2*pi*|-1/2|²=pi/2, not a full finite-coupling rate theorem.
coefficient_rates=[]
for T in [8.,32.,128.,512.]:
    def integrand(E):
        b2=.5j*(st(E,T)-st(E-2,T))
        return (1-4*E*E)**2*abs(b2)**2/T
    value=quad(integrand,-.5,.5,epsabs=2e-11,epsrel=2e-11,limit=1000)[0]
    d=T**(-1/3)
    guarantee=2*np.pi*(2*d*d+2/(np.pi*T*d))+4/(9*T)+(2/3)*np.sqrt(2*np.pi/T)
    ok(abs(value-np.pi/2)<=guarantee)
    coefficient_rates.append(value)
ok(abs(coefficient_rates[-1]-np.pi/2)<abs(coefficient_rates[0]-np.pi/2))

# All interference-grid values from the two explicit intermediate energies.
ir=data['interference'];max_interference_error=0.
for idx,u in enumerate(ir['incoming_energy']):
    outgoing=u-1
    route2=1/(u-3)+1/(-outgoing-3)
    route3=-2.5*(1/(u-5)+1/(-outgoing-5))
    total=route2+route3
    computed=[route2,route3,total,u*outgoing**3*total**2,u*outgoing**3*(route2**2+route3**2)]
    saved=[ir[key][idx] for key in ['level2','level3','total','reduced_coherent','separate_squares']]
    max_interference_error=max(max_interference_error,float(max(abs(np.array(computed)-saved))))
ok(max_interference_error<3e-13)
ok(abs(ir['exact_u2_total'])==0 and ir['exact_u2_separate_squares']==25/8)

# Exact prefactors, recoil root and Jacobian.
hb,eps,vol,c,w1,w2=S.symbols('hb eps vol c w1 w2',positive=True)
pref=(2*S.pi/hb)*(hb**2*w1*w2/(4*eps**2*vol**2))*(vol*w2**2/((2*S.pi)**3*hb*c**3))*(vol/c)
ok(S.simplify(pref-w1*w2**3/(16*S.pi**2*eps**2*c**4))==0)
for r in [1e-6,.001,.04]:
    for cosine in [-1.,-.3,0.,.7,1.]:
        incoming=2.0;Omega=1.4
        A=1-2*r*incoming*cosine
        outgoing=2*(Omega-r*incoming**2)/(A+math.sqrt(A*A+4*r*(Omega-r*incoming**2)))
        ok(outgoing>0)
        ok(abs(outgoing+r*(incoming*incoming+outgoing*outgoing-2*incoming*outgoing*cosine)-Omega)<2e-15)
        ok(1+2*r*(outgoing-incoming*cosine)>0)

# Check the actual saved SVG vertices against the independently checked arrays,
# with absolute y normalization read from the plot's own major ticks.
NS={'s':'http://www.w3.org/2000/svg'}
svg_vertices=0;svg_residual=0.
def points(path):
    return np.array([float(v) for v in re.findall(r'[-+]?(?:\d*\.\d+|\d+)(?:[eE][-+]?\d+)?',path.get('d'))]).reshape(-1,2)
def check_svg(file,ident,axis_number,xx,yy,logx=False,logy=False):
    global svg_vertices,svg_residual
    root=ET.parse(B/'figures'/file).getroot()
    group=next(g for g in root.iter() if g.get('id')==ident)
    pp=points(group.find('s:path',NS))
    xx=np.log10(xx) if logx else np.asarray(xx)
    yy=np.log10(yy) if logy else np.asarray(yy)
    recover=xx[0]+(pp[:,0]-pp[0,0])*(xx[-1]-xx[0])/(pp[-1,0]-pp[0,0])
    ix=np.array([np.argmin(abs(xx-v)) for v in recover])
    expectedx=pp[0,0]+(xx[ix]-xx[0])*(pp[-1,0]-pp[0,0])/(xx[-1]-xx[0])
    axis=next(g for g in root.iter() if g.get('id')==f'matplotlib.axis_{axis_number}')
    ticks=[]
    for tick in axis:
        if not tick.get('id','').startswith('ytick_'):continue
        label=tick.find('.//s:text',NS)
        if label is None:continue
        string=''.join(''.join(label.itertext()).split()).replace('\u2212','-')
        val=float(string[2:]) if logy and string.startswith('10') else float(string)
        path=tick.find('.//s:path',NS)
        y=points(path)[0,1] if path is not None else float(tick.find('.//s:use',NS).get('y'))
        ticks.append((val,y))
    (v0,p0),(v1,p1)=ticks[0],ticks[-1]
    expectedy=p0+(yy[ix]-v0)*(p1-p0)/(v1-v0)
    error=float(max(max(abs(expectedx-pp[:,0])),max(abs(expectedy-pp[:,1]))))
    ok(error<3e-6)
    svg_vertices+=len(pp);svg_residual=max(svg_residual,error)
for n,ident in enumerate(['line2d_33','line2d_34','line2d_35']):
    check_svg('ch11s01-energy-resolution.svg',ident,2,er['energy'],er['profiles'][n])
check_svg('ch11s01-energy-resolution.svg','line2d_102',4,er['tail_times'],er['tails'],True,True)
check_svg('ch11s01-energy-resolution.svg','line2d_103',4,er['tail_times'],er['upper_bounds'],True,True)
for ident,key in [('line2d_27','level2'),('line2d_28','level3'),('line2d_29','total')]:
    check_svg('ch11s01-interference.svg',ident,2,ir['incoming_energy'],ir[key])
check_svg('ch11s01-interference.svg','line2d_67',4,ir['incoming_energy'],ir['reduced_coherent'])
check_svg('ch11s01-interference.svg','line2d_68',4,ir['incoming_energy'],ir['separate_squares'])

print(json.dumps({'assertions':checks,'second_order_coefficient_independent':[second.real,second.imag],
 'finite_amplitude_difference':float(abs(exact-saved_exact)),
 'independent_error':float(abs(exact-xi*xi*second)),'independent_parity_remainder_bound':float(parity_bound),
 'profile_max_difference':profile_error,'tail_max_difference':tail_error,
 'interference_max_difference':max_interference_error,
 'compact_window_coefficient_rates_T8_32_128_512':coefficient_rates,'predicted_coefficient_rate':math.pi/2,
 'actual_SVG_vertices_checked':svg_vertices,'maximum_SVG_coordinate_residual_points':svg_residual,
 'html_sha256':hashlib.sha256((B/'chapters/ch11-s01.html').read_bytes()).hexdigest()},indent=2))
