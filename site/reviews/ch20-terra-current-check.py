"""Independent C20 verification. Run in an environment with sympy, mpmath, numpy and Playwright Chromium."""
from pathlib import Path
import hashlib,json,sys
from itertools import product
import numpy as np
import mpmath as m
import sympy as s
from sympy.physics.wigner import clebsch_gordan as cg
from functools import lru_cache
from xml.etree import ElementTree as et
from playwright.sync_api import sync_playwright
d=Path(__file__).resolve().parent;b=d.parent
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
r={'numpy':np.__version__,'sympy':s.__version__,'mpmath':m.__version__,'units':'radial and field tests hbar=m=c=1, SVGs in axis units; deterministic','python':sys.version,'chapter':sha(b/'chapters/ch20.html')}
i=s.I;I=s.eye(4);K=s.kronecker_product
sig=[s.Matrix([[0,1],[1,0]]),s.Matrix([[0,-i],[i,0]]),s.diag(1,-1)]
rho=[K(a,s.eye(2)) for a in sig];S=[K(s.eye(2),a) for a in sig]
A=[rho[0]*a for a in S];B=rho[2];G=[B]+[B*a for a in A]
for u,v in product(range(4),repeat=2):
 assert G[u]*G[v]+G[v]*G[u]==I*(2 if u==v==0 else -2 if u==v else 0)
C=i*G[2]
for g in G:assert C*g.conjugate()==-g*C
for a in A+[B]:assert rho[1]*a*rho[1]==-a
for a in S:assert rho[1]*a==a*rho[1]
U=s.Matrix([[1,0,1,0],[0,1,0,1],[1,0,-1,0],[0,1,0,-1]])/s.sqrt(2)
n=s.Matrix([s.Rational(1,3),s.Rational(2,3),s.Rational(-2,3)])
dot=lambda n,L:sum([x*f for x,f in zip(n,L)],s.zeros(L[0].rows))
a=(5*s.eye(2)+3*dot(n,sig))/4
u=(3*s.eye(2)-4*i*sig[1])/5
J=a*u
lift=s.simplify(U*s.diag(J,J.H.inv())*U)
assert s.simplify(lift.H*B*lift)==B
q=[s.eye(2)]+sig
L=s.Matrix(4,4,lambda j,k:s.trace(q[j]*J*q[k]*J.H)/2)
L=s.simplify(L)
assert L.T*s.diag(1,-1,-1,-1)*L==s.diag(1,-1,-1,-1) and L.det()==1
for k in range(4):assert s.simplify(lift.inv()*G[k]*lift-dot(L.row(k),G))==s.zeros(4)
p=s.Matrix([1,2,2]);M=4;E=5
h=dot(p,A)+M*B
for sign in (1,-1):
 P=(I+sign*h/E)/2
 X=dot(p,sig)/(E+M)
 mat=s.sqrt(s.Rational(E+M,2*E))*(s.eye(2).col_join(X) if sign>0 else (-X).col_join(s.eye(2)))
 assert s.simplify(mat.H*mat)==s.eye(2) and s.simplify(mat*mat.H)==P
 assert P*B==sign*(sign*E*B-dot(p,G[1:])+M*I)/(2*E)
 assert s.simplify(h*mat-sign*E*mat)==s.zeros(4,2)
r['clifford']='exact simultaneous boost and rotation, conjugation, Dirac sign map, both normalized spin sums'
xx,yy,zz=xyz=s.symbols('xx yy zz',real=True)
def angular(j,f):
 a,b=(j+1)%3,(j+2)%3
 return -i*(xyz[a]*f.diff(xyz[b])-xyz[b]*f.diff(xyz[a]))
def signed(f):
 return -B*(f+sum((S[j]*angular(j,f)for j in range(3)),s.zeros(4,1)))
def first(f):return zz*signed(f)-signed(zz*f)
for col in range(4):
 f=I[:,col]*(xx+yy**2+xx*zz+yy*zz**2)
 assert s.expand(first(f)-i*B*(xx*S[1]-yy*S[0])*f)==s.zeros(4,1)
 sf=dot(xyz,S)*f
 assert s.expand(first(signed(f))-signed(first(f))-zz*f-2*angular(2,sf)-S[2]*sf)==s.zeros(4,1)
# Rebuild P,Q in source coordinates from Hamilton vector multiplication.
def quat(x,y):
 v,w=x[:3,0],y[:3,0]
 return (x[3]*w+y[3]*v-v.cross(w)).col_join(s.Matrix([x[3]*y[3]-v.dot(w)]))
ps=[];qs=[]
for j in range(3):
 ps.append(s.Matrix.hstack(*(quat(-I[:,j],I[:,k])for k in range(4))))
 qs.append(s.Matrix.hstack(*(quat(I[:,k],I[:,j])for k in range(4))))
raw=[[-4,-3,2,1],[3,-4,-1,2],[-2,1,-4,3],[4,-3,2,-1],[3,4,-1,-2],[-2,1,4,-3]]
for a,rows in zip(ps+qs,raw):assert a==s.Matrix.vstack(*(s.sign(x)*I[abs(x)-1,:] for x in rows))
for j,k in product(range(3),repeat=2):
 for mats in [ps,qs]:assert mats[j]*mats[k]==(-I if j==k else s.LeviCivita(j,k,3-j-k)*mats[3-j-k])
 assert ps[j]*qs[k]==qs[k]*ps[j]
basis=[I]+ps+qs+[a*v for a,v in product(ps,qs)]
assert s.Matrix.hstack(*(x.reshape(16,1)for x in basis)).rank()==16
nil=ps[0]+i*ps[1]
assert nil!=s.zeros(4) and nil**2==s.zeros(4)
assert (I+nil).T*(I+nil)==I and (I+nil).det()==1
r['Bose P227']='6 signed arrays, 27 identities, rank 16, nonzero nilpotent'
# Landau: differential operators on the polynomial remaining after Gaussian removal.
x=s.symbols('x',real=True)
for sign in [-1,1]:
 for k in range(8):
  f=s.hermite(k,x)/s.sqrt(2**k*s.factorial(k))
  px=-i*(s.diff(f,x)-x*f);py=-sign*x*f
  assert s.expand(px+i*sign*py+ i*s.sqrt(2*k)*(s.hermite(k-1,x)/s.sqrt(2**(k-1)*s.factorial(k-1)) if k else 0))==0
  assert s.expand(px-i*sign*py-i*s.sqrt(2*k+2)*s.hermite(k+1,x)/s.sqrt(2**(k+1)*s.factorial(k+1)))==0
r['Landau']='both signs, n=0..7, raising and lowering including phases'
# Independent scalar harmonic product using exact CG coefficients, including extremes.
H=s.Rational(1,2)
@lru_cache(None)
def coef(k,m,t):
 l=k if k>0 else -k-1
 return cg(l,H,abs(k)-H,m-t,t,m) if abs(m-t)<=l else s.S.Zero
def orbital(k):return k if k>0 else -k-1
@lru_cache(None)
def scalar(l,mu,v,L):
 if abs(mu)>l or abs(mu+v)>L:return s.S.Zero
 return s.sqrt(s.Rational(2*l+1,2*L+1))*cg(l,1,L,0,0,0)*cg(l,1,L,mu,v,mu+v)
@lru_cache(None)
def amp(k,m,v,kf):
 return s.simplify(sum(coef(kf,m+v,t)*coef(k,m,t)*scalar(orbital(k),m-t,v,orbital(kf))for t in [H,-H]))
count=0
for k in list(range(1,6))+list(range(-5,0)):
 j=abs(k)-H;l=orbital(k)
 for m2 in range(-int(2*j),int(2*j)+1,2):
  m0=H*m2
  for t in [H,-H]:
   z=s.sqrt((j+2*t*m0)/(2*j)) if k<0 else -2*t*s.sqrt((j+1-2*t*m0)/(2*j+2))
   assert coef(k,m0,t)==z
   for L in (l-1,l+1):
    if L<0:continue
    for v in [-1,1,0]:
     mu=m0-t
     if abs(mu)>l or abs(mu+v)>L:continue
     if v==0:
      p0=max(l,L);target=s.sqrt((p0**2-mu**2)/((2*l+1)*(2*L+1)))
     else:
      p0=l+v*mu+1 if L>l else l-v*mu-1
      target=s.sign(L-l)*s.sqrt(p0*(p0+1)/(2*(2*l+1)*(2*L+1)))
     assert scalar(l,mu,v,L)==target
  # Project sigma.r into all available angular channels using CG.
  for kf in list(range(1,8))+list(range(-7,0)):
   if abs(m0)>abs(kf)-H:continue
   val=0
   for t in [H,-H]:
    val+=coef(k,m0,t)*(2*t*coef(kf,m0,t)*scalar(l,m0-t,0,orbital(kf))-2*t*s.sqrt(2)*coef(kf,m0,-t)*scalar(l,m0-t,int(2*t),orbital(kf)))
   assert s.simplify(val)==(-1 if kf==-k else 0)
   # Dirac II, longitudinal dipole decomposition and the complementary double commutator.
   flip=-m0/(2*(k*k-H**2)) if kf==-k else 0
   assert s.simplify(((kf-k)**2-1)*(amp(k,m0,0,kf)-flip))==0
   if abs(kf-k)==1:assert s.simplify(amp(k,m0,0,kf)**2-(1-(2*m0/(kf+k))**2)/4)==0
   for v in [-1,0,1]:
    if abs(m0+v)>abs(kf)-H:continue
    count+=1
    if kf not in (-k,k-1,k+1):assert amp(k,m0,v,kf)==0
for l in range(1,6):
 for m2 in range(1-2*l,2*l,2):
  m0=H*m2
  for ka,kb in [(l,l),(-l-1,-l-1),(l,-l-1)]:
   value=sum(coef(ka,m0,-t)*coef(-kb,m0,t)*s.sqrt(2)*scalar(orbital(-kb),m0-t,int(2*t),orbital(ka)) for t in [H,-H])
   j=abs(ka)-H;target=ka*m0/(j*(j+1)) if ka==kb else s.sqrt((l+H)**2-m0**2)/(2*l+1)
   assert s.simplify(value-target)==0,(ka,kb,m0,value,target)
r['angular']={'cases':count,'six strengths':[str(amp(-1,H,v,k)**2)for v in [-1,0,1]for k in [1,-2]]}
r['Dirac II']='longitudinal flip amplitude and complementary double commutator, signed labels ±1..5'
# Symbolic mixed integrals by direct finite moments, independent of integration by parts.
a=s.symbols('a',positive=True)
def son(n,a):
 if n<0:return 0
 return (-1)**n*s.assoc_laguerre(n,a,x)*s.sqrt(s.factorial(n)/s.gamma(n+a+1))
def integ(f,k):
 return s.simplify(s.expand_func(sum(t*s.gamma(j[0]+k+1)for j,t in s.Poly(s.expand(f),x).terms())))
for n in range(1,7):
 for a0 in (s.Integer(2),s.Rational(3,2),s.Integer(6)):
  first=integ(son(n,a0)*son(n-1,a0+2),a0+2)
  second=integ(son(n-1,a0)*son(n-2,a0+2),a0+2)
  different=integ(son(n,a0)*son(n-2,a0+2),a0+2)
  assert (first,second,different)==(2*s.sqrt(n*(n+a0+1)),2*s.sqrt((n-1)*(n+a0)),s.sqrt(n*(n-1)))
  if n==2 and a0==2:r['B43 example']=[str(v)for v in (first,second,different)]
print(json.dumps(r,indent=2))

# Exact off-shell Klein-Gordon identity and Pauli derivative algebra.
xx,yy,zz,tt,q0,c0,hbar,mass=s.symbols('x y z t q c h m',real=True,nonzero=True)
xyz=[xx,yy,zz]
phi=xx*yy+tt*zz+tt**2
vec=[xx**2+zz*tt,yy*tt+xx,zz*yy]
f=xx*tt+yy*zz+i*xx*yy*tt**2
energy=lambda f:i*hbar*s.diff(f,tt)-q0*phi*f
mom=lambda f,j:-i*hbar*s.diff(f,xyz[j])-q0*vec[j]*f
KG=energy(energy(f))-c0**2*sum(mom(mom(f,j),j) for j in range(3))-mass**2*c0**4*f
pair=lambda a:s.conjugate(f)*a+s.conjugate(a)*f
cont=s.diff(pair(energy(f)),tt)+c0**2*sum(s.diff(pair(mom(f,j)),xyz[j])for j in range(3))
assert s.expand(s.conjugate(f)*KG-s.conjugate(KG)*f-i*hbar*cont)==0
spin=s.Matrix([f,yy**2+xx*zz])
P=lambda f:sum((sig[j]*mom(f,j)for j in range(3)),s.zeros(2,1))
curl=s.Matrix([s.diff(vec[(j+2)%3],xyz[(j+1)%3])-s.diff(vec[(j+1)%3],xyz[(j+2)%3]) for j in range(3)])
sq=sum((mom(mom(spin,j),j)for j in range(3)),s.zeros(2,1))
assert (P(P(spin))-sq+q0*hbar*dot(curl,sig)*spin).applyfunc(s.expand)==s.zeros(2,1)
V=xx*yy*zz+xx**3+zz**2
grad=s.Matrix([s.diff(V,p0)for p0 in xyz])
ang=sum((sig[j]*(grad[(j+1)%3]*mom(spin,(j+2)%3)-grad[(j+2)%3]*mom(spin,(j+1)%3))for j in range(3)),s.zeros(2,1))
D=P(P(V*spin))-2*P(V*P(spin))+V*P(P(spin))
assert (D+hbar**2*sum(s.diff(V,j,2)for j in xyz)*spin+2*hbar*ang).applyfunc(s.expand)==s.zeros(2,1)
r['differential']='KG continuity off shell, Pauli magnetic and double commutator on polynomial test jets'
# Solve the first-order radial system recursively for the coefficients of
# r^gamma exp(-lambda r) polynomials, without using Sonine functions.
m.mp.dps=70
def inner(q,u,v,w,power=0):
 return m.fsum(y*z*m.gamma(q+power+j+k+1)/u**(q+power+j+k+1) for j,y in enumerate(v) for k,z in enumerate(w))
def state(g,k,N):
 ga=m.sqrt(k*k-g*g);nu=N+ga;den=m.sqrt(nu**2+g**2);en=nu/den;lam=g/den
 A=m.matrix([[-k,g],[-g,k]]);R=m.matrix([[lam,en+1],[1-en,lam]])
 v=m.matrix([g,ga+k]);coef=[v]
 for j in range(1,N+1):
  v=m.lu_solve((ga+j)*m.eye(2)-A,R*v);coef.append(v)
 assert m.norm(R*v)<m.mpf('1e-57')
 if v[0]<0:coef=[-a for a in coef]
 G,F=[[a[j]for a in coef]for j in range(2)]
 norm=m.sqrt(sum(inner(2*ga,2*lam,v,v) for v in [G,F]))
 G,F=[[y/norm for y in v]for v in [G,F]]
 moment=inner(2*ga,2*lam,G,F,1)
 assert abs(moment+(1-2*k*en)/4)<m.mpf('1e-55')
 # Compare coefficients with the independent normalized chapter formula.
 tau=lam/(en+1);const=m.sqrt(lam/(den*(1+tau*tau)))
 def T(n,j):
  if n<j:return m.mpf('0')
  return (-1)**(n+j)*m.sqrt(m.factorial(n)*m.gamma(n+2*ga+1))/(m.factorial(j)*m.factorial(n-j)*m.gamma(j+2*ga+1))
 for j in range(N+1):
  y=const*(2*lam)**(ga+j)
  u=y*m.sqrt(max(den-k,0))*T(N,j);v=y*m.sqrt(max(den+k,0))*T(N-1,j)
  assert max(abs(G[j]-u-v),abs(F[j]+tau*(u-v)))<m.mpf('1e-55')
 return ga,lam,G,F
count=0;mix={}
for gs in ['0.0001','0.01','0.30','0.499']:
 g=m.mpf(gs)
 for k in [-4,-3,-2,-1,1,2,3,4]:
  for n in range(int(k>0),6):state(g,k,n);count+=1
 for l,n in [(1,2),(1,3),(2,5)]:
  ga,ua,xa,ya=state(g,l,n-l)
  gb,ub,xb,yb=state(g,-l-1,n-l-1)
  mix[gs+' l='+str(l)+' n='+str(n)]=float(inner(ga+gb,ua+ub,xa,yb,1)+inner(ga+gb,ua+ub,ya,xb,1))
r['radial']={'states':count,'precision':m.mp.dps,'normalized coefficient and rGF tolerance':'1e-55','I_ab':mix}
def line(j):
 p=doc.find('.//*[@id="line2d_'+str(j)+'"]/{*}path')
 return np.fromstring(p.get('d').replace('M',' ').replace('L',' '),sep=' ').reshape(-1,2)
for name in ['dispersion','zeeman']:
 path=b/('figures/ch20-'+name+'.svg')
 doc=et.parse(path)
 r[name]={'sha256':sha(path)}
 if name=='dispersion':
  start=29;x0=0;scale=2;y0=23;yr=2;t=np.linspace(0,2.2,441)
  curves=[np.hypot(1,t),-np.hypot(1,t),1+t*t/2-t**4/8]
 else:
  start=37;x0=-4;scale=8;y0=27;yr=4;t=np.linspace(-4,4,801)
  vals=np.array([np.linalg.eigvalsh([[-.5+f/3,np.sqrt(2)*f/3],[np.sqrt(2)*f/3,.5+2*f/3]])for f in t]).T
  curves=[*vals,-.5+t/3,.5+2*t/3]
 origin=line(1)[0,0];dx=(line(17)[0,0]-origin)/scale
 mid=line(y0)[0,1];dy=(line(19)[0,1]-line(2*y0-19)[0,1])/(2*yr)
 for j,curve in enumerate(curves):
  coords=line(start+j)
  pix=np.column_stack((origin+(t-x0)*dx,mid-curve*dy))
  diff=pix[:,None]-coords
  v=np.diff(coords,axis=0)
  w=diff[:,:-1]
  lam=np.clip((w*v).sum(2)/np.maximum((v*v).sum(1),1e-24),0,1)
  retained=np.linalg.norm(diff,axis=2).min(0).max()
  simplified=np.linalg.norm(w-lam[:,:,None]*v,axis=2).min(1).max()
  assert retained<3e-6 and simplified<.15,(name,j,retained,simplified)
  r[name][str(start+j)]=[len(coords),retained,simplified]
with sync_playwright() as pw:
 browser=pw.chromium.launch()
 page=browser.new_page(viewport={'width':830,'height':500})
 for name in ['dispersion','zeeman']:
  page.goto((b/('figures/ch20-'+name+'.svg')).as_uri())
  page.locator('svg').screenshot(path=str(d/('ch20-terra-current-'+name+'.png')))
 browser.close()
assert r['chapter']==sha(b/'chapters/ch20.html')
(d/'ch20-terra-current-results.json').write_text(json.dumps(r,indent=2),encoding='utf8')
print(json.dumps(r,indent=2))

