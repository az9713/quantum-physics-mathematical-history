from pathlib import Path
import hashlib,json,itertools as it
import numpy as np, sympy as s
from scipy.special import ellipj,ellipk
from scipy.integrate import solve_ivp,quad
from xml.etree import ElementTree as ET
from playwright.sync_api import sync_playwright
d=Path(__file__).resolve().parent
b=d.parent
r={}
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
r['chapter']=sha(b/'chapters/ch37.html')
def fi(t,a,b,x,y,z):
 D=lambda u:t(a,b,u)
 return D(t(x,y,z))-t(D(x),y,z)-t(x,D(y),z)-t(x,y,D(z))
v=s.symbols('x:6');x,y,z,u,o,p=v
def jac(*f,i=0):return s.Matrix(f).jacobian(v[i:i+3]).det()
assert fi(lambda *q:jac(*q)+jac(*q,i=3),x*u,y,z,o,p)==-1
t=lambda *q:(x*y+z*u)*jac(*q)
assert s.expand(fi(t,x**2+z,u*y+x,x*y,z**2+y,z*x+o))==0
C=x*z+y**2
P=lambda a,b:t(a,C,b)
q1,q2,q3=x+y*z,x*y+z,z**2+x
assert s.expand(P(q1,P(q2,q3))+P(q2,P(q3,q1))+P(q3,P(q1,q2)))==0
# Independent Euler-Lagrange derivative expansion for generic gradients.
H1,H2=s.symbols('H1 H2')
hs=s.Matrix(s.symbols('h:3'));gs=s.Matrix(s.symbols('g:3'))
rs=s.Matrix(s.symbols('s:3'));rt=s.Matrix(s.symbols('t:3'))
rst=s.Matrix(s.symbols('st:3'));q=s.Matrix([x,y,z])
Lagr=x*(rs[1]*rt[2]-rs[2]*rt[1])-H1*gs.dot(rs)
EL=s.Matrix([s.diff(Lagr,q[i])+s.diff(Lagr,H1)*hs[i] for i in range(3)])
for v0,v1,der in [(rs,rt,rs),(rt,rs,rt)]:
 for i in range(3):
  R=s.diff(Lagr,v0[i])
  EL[i]-=sum(s.diff(R,q[j])*der[j]+s.diff(R,v1[j])*rst[j] for j in range(3))+s.diff(R,H1)*hs.dot(der)
assert (EL-rs.cross(rt-hs.cross(gs))).applyfunc(s.expand)==s.zeros(3,1)
r['variation']='generic first jets and constant second-generator gradient; Hessian terms cancel by symmetry'

r['jacobian']=['mixed FI -1','leaf weighted FI 0']
a,h,g=s.symbols('a h g',commutative=False)
c=lambda x,y:x*y-y*x
j=lambda x,y:(x*y+y*x)/2
assert s.expand(a*(h*g)-h*(a*g)+(g*h)*a-(g*a)*h+(h*g)*a-h*(g*a)-c(c(a,h),g))==0
assert s.expand(j(h,j(g,a))-j(g,j(h,a))-c(a,c(g,h))/4)==0
rho=(-1+s.sqrt(-3))/2
w=s.Symbol('w')
answers=[w*(w-1)*(w+rho),(w+rho)**3,w**3,w*(w+1)*(w+1+rho),(w+rho)*(w+1+2*rho)*(w+1+rho),(w+1+rho)**3]
S=0
def sign(order):return (-1)**sum(i>k for i,k in it.combinations(order,2))
for perm,ans in zip(it.permutations(range(3)),answers):
 q=w; weight=1
 for i in perm[::-1]:
  weight*=q+[1+rho,rho,0][i];q+=rho**i
 assert s.expand(q-w)==s.expand(weight-ans)==0
 S+=sign(perm)*weight
assert s.expand(S)==-s.sqrt(-3)
r['lattice']=str(s.expand(S))
E=np.eye(9,dtype=int).reshape(3,3,3,3)
H=E[0,0];G=E[1,1];U=E[0,1];V=E[1,2];W=E[0,2]
T=lambda *t:sum(sign(q)*t[q[0]]@t[q[1]]@t[q[2]] for q in it.permutations(range(3)))
assert np.array_equal(fi(T,H,G,H,U+U.T,W+W.T),V+V.T)
assert np.array_equal(T(np.eye(3),H,U+U.T),U-U.T)
D=lambda a:T(a,H,G)
assert np.array_equal(D(W)-D(U)@V-U@D(V),W)
for h0,g0 in it.product(it.product(range(3),repeat=3),repeat=2):
 h1=np.diag(h0);g1=np.diag(g0)
 factors=np.array([[T(E[i,j],h1,g1)[i,j] for j in range(3)] for i in range(3)])
 additive=all(factors[i,k]==factors[i,j]+factors[j,k] for i,j,k in it.product(range(3),repeat=3))
 collinear=(h0[1]-h0[0])*(g0[2]-g0[0])==(g0[1]-g0[0])*(h0[2]-h0[0])
 assert additive==collinear
r['joint spectra checked']=729
r['matrix']='unit, Leibniz, FI, Jordan quarter, associative sign verified'
e=np.eye(8,dtype=int);f=np.zeros((8,8,8),dtype=int)
f[0]=f[:,0]=e
for i in range(1,8):f[i,i]=-e[0]
for q in [(1,2,3),(1,4,5),(1,7,6),(2,4,6),(2,5,7),(3,4,7),(3,6,5)]:
 for i,k,l in it.permutations(q):f[i,k]=sign(tuple(q.index(z) for z in (i,k,l)))*e[l]
mul=lambda x,y:np.einsum('i,j,ijk->k',x,y,f)
A=lambda x,y,z:mul(mul(x,y),z)-mul(x,mul(y,z))
for i,k,l in it.product(e,repeat=3):
 assert not np.any(A(i,k,l)+A(k,i,l)) and not np.any(A(i,k,l)+A(i,l,k))
a,h=e[1:3]
D=lambda x:mul(a,mul(h,x))-mul(h,mul(a,x))+mul(mul(x,h),a)-mul(mul(x,a),h)+mul(mul(h,x),a)-mul(h,mul(x,a))
for i,k in it.product(e,repeat=2):assert not np.any(D(mul(i,k))-mul(D(i),k)-mul(i,D(k)))
assert np.array_equal(D(a),4*h) and np.array_equal(D(h),-4*a)
J=lambda x:A(a,h,x)
assert np.array_equal(J(mul(e[4],e[5]))-mul(J(e[4]),e[5])-mul(e[4],J(e[5])),4*e[2])
r['octonions']=[512,64]
av=np.array([1.,.5,1./3.])
def rhs(t,q):return np.cross(q,av*q)
def euler(eps):
 a,b,c=av
 A=np.sqrt((eps-c)/(a-c));D=np.sqrt((a-eps)/(a-c))
 P=(b-c)*(a-eps);Q=(a-b)*(eps-c);m=min(P,Q)/max(P,Q);freq=np.sqrt(max(P,Q))
 B=np.sqrt(min((eps-c)/(b-c),(a-eps)/(a-b)))
 if eps!=b:
  period=4*ellipk(m)/freq
  assert abs(period-4*quad(lambda u:1/np.sqrt(1-m*np.sin(u)**2),0,np.pi/2,epsabs=1e-13,epsrel=1e-13)[0]/freq)<1e-11
  t=np.linspace(0,2*period,1601)
  sn,cn,dn,_=ellipj(freq*t,m)
  exact=np.array([A*cn,B*sn,D*dn]) if eps<b else np.array([A*dn,B*sn,D*cn])
 else:
  t=np.linspace(0,8,501);period=None
  exact=np.array([A/np.cosh(freq*t),np.tanh(freq*t),D/np.cosh(freq*t)])
 sol=solve_ivp(lambda t,q:[-q[1]*q[2]/6,2*q[0]*q[2]/3,-q[0]*q[1]/2],(0,t[-1]),[A,0,D],t_eval=t,method='RK45',rtol=1e-13,atol=1e-15)
 err=np.max(abs(sol.y-exact)); assert err<2e-10
 r[str(eps)]=[period,err]
 return t,exact
for en in (.35,.49,.5,.51,.7,.92):euler(en)
t,L=euler(.4)
delta=solve_ivp(rhs,(0,t[-1]),L[:,0],t_eval=t,method='DOP853',rtol=2e-12,atol=2e-14).y-L
r['matched DOP853']=np.max(abs(delta))
def svg(name):
 path=b/('figures/ch37-euler-'+name+'.svg');r[name]=sha(path)
 return ET.parse(path)
def paths(tag):return [np.fromstring(p.get('d').replace('M',' ').replace('L',' '),sep=' ').reshape(-1,2) for p in doc.findall('.//*[@id="'+tag+'"]/{*}path')]
def line(k):return paths('line2d_'+str(k))[0]
doc=svg('time')
for k in [33,34,35,67,68,69]:
 pts=line(k);ix=np.rint((pts[:,0]-line(1)[0,0])*1600/(line(17)[0,0]-line(1)[0,0])).astype(int)
 j,values=(23,L[k-33]) if k<40 else (61,delta[k-67]*1e12)
 ys=line(j)[0,1]+values*(line(j+2)[0,1]-line(j-2)[0,1])*(2 if j==23 else .5)
 err=np.max(abs(pts[:,1]-ys[ix]));r['line'+str(k)]=[len(ix),err]
doc=svg('intersection')
collection=lambda i:paths('Line3DCollection_'+str(i))
M=np.array([(collection(i)[-1][0]-collection(i)[0][0])/2 for i in (1,2,3)])
center=(collection(4)[0][0]+collection(4)[16][0])/2
r['projection']=M.tolist()
az,el=np.deg2rad([40,22])
expected=np.array([[-np.sin(az),np.cos(az),0],[np.sin(el)*np.cos(az),np.sin(el)*np.sin(az),-np.cos(el)]]).T
assert np.max(abs(M/np.linalg.norm(M[:,0])-expected))<1e-8
r['sphere and energy residuals']=[np.max(abs((L*L).sum(0)-1)),np.max(abs((av[:,None]*L*L).sum(0)-.4))]

for num in [4,5]:
 grid=np.array([[(np.cos(u)*np.sin(v),np.sin(u)*np.sin(v),np.cos(v)) for u in np.linspace(0,2*np.pi,31)]for v in np.linspace(0,np.pi,17)])
 if num==5:grid*=np.sqrt(.4/av)
 proj=grid@M+center
 r['mesh'+str(num)]=max(np.abs(q-w).max() for q,w in zip(collection(num),[*proj,*proj.transpose(1,0,2)]))
for num,orientation in [(19,1),(20,-1)]:
 pts=line(num);src=orientation*L[:,:801].T@M+center
 a=pts[:-1];u=np.diff(pts,axis=0);dif=src[:,None]-a
 t=np.clip((dif*u).sum(2)/np.maximum((u*u).sum(1),1e-22),0,1)
 r['curve'+str(num)]=[len(pts),np.linalg.norm(dif-t[:,:,None]*u,axis=2).min(1).max(),np.linalg.norm(src[:,None]-pts,axis=2).min(0).max()]
for num,k in [(6,70),(7,220)]:
 q=L[:,k];r['arrow'+str(num)]=np.max(abs(collection(num)[0]-(np.array([q+1.2*rhs(0,q),q])@M+center)))
for i in (33,34,35,67,68,69):assert r['line'+str(i)][1]<3e-6
for i in (6,7):assert r['arrow'+str(i)]<2e-6
for i in (4,5):assert r['mesh'+str(i)]<2e-6
for i in (19,20):assert r['curve'+str(i)][1]<.12 and r['curve'+str(i)][2]<2e-6
assert r['chapter']==sha(b/'chapters/ch37.html')
with sync_playwright() as pw:
 browser=pw.chromium.launch()
 page=browser.new_page(viewport={'width':890,'height':600})
 for name in ['intersection','time']:
  page.goto((b/('figures/ch37-euler-'+name+'.svg')).as_uri())
  page.locator('svg').screenshot(path=str(d/('ch37-review-'+name+'.png')))
 browser.close()
print(json.dumps(r,indent=2));(d/'ch37-review-results.json').write_text(json.dumps(r,indent=2))


