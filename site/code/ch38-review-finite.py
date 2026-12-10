"""Finite CAR, spinors by spectral eigenvectors, recoil, measured heat-ratio reconstruction."""
from pathlib import Path
import json,numpy as np,math
from scipy.linalg import expm
base=Path(__file__).resolve().parents[1]/'research'
rng=np.random.default_rng(380217)
I=np.eye(2);x=np.array([[0,1],[1,0]]);z=np.diag([1,-1]);y=-1j*z@x
def product(*mats):
 a=1
 for m in mats:a=np.kron(a,m)
 return a
a=np.array([product(x,s) for s in (x,y,z)])
beta=product(z,I);L=(np.eye(4)-product(x,I))/np.sqrt(2)
spin=[];recoil=[]
for i in range(60):
 m=1;mu=i%5/3;p,q=rng.normal(size=(2,3));E=np.hypot(m,np.linalg.norm(p));e=np.hypot(mu,np.linalg.norm(q))
 U=np.linalg.eigh(np.einsum('i,ijk->jk',p,a)+m*beta)[1][:,2:]
 V=np.linalg.eigh(-np.einsum('i,ijk->jk',q,a)+mu*beta)[1][:,:2]
 for C,c in ((np.eye(4),-m*mu),(L,0)):
  spin.append(abs(np.linalg.norm(U.conj().T@C@V)**2-1-(p@q+c)/(E*e)))
 M=10+rng.random();Mi=M+4;s=M+mu+(Mi-m-M-mu)*rng.random()
 k=math.sqrt((s*s-(M+mu)**2)*(s*s-(M-mu)**2))/(2*s)
 pe=math.sqrt((Mi**2-(m+s)**2)*(Mi**2-(m-s)**2))/(2*Mi)
 Ec=np.hypot(pe,s);u=rng.uniform(-1,1);f1=np.hypot(k,mu);f2=np.hypot(k,M)
 Es=(Ec*np.array([f1,f2])+pe*np.array([u*k,-u*k]))/s
 qs=(pe*np.array([f1,f2])+Ec*np.array([u*k,-u*k]))/s
 recoil.append(max(abs(sum(qs)-pe),abs(sum(Es)+np.hypot(pe,m)-Mi),abs(Es[0]**2-qs[0]**2-k*k*(1-u*u)-mu**2)))
b=np.array([[0,1],[0,0]])
def lower(j,n):return product(*([z]*j+[b]+[I]*(n-j-1)))
c=[lower(j,4) for j in range(4)];d=[product(lower(j,2),np.eye(4)) for j in range(2)]+[product(np.eye(4),lower(j,2)) for j in range(2)]
pair=[product(b.T,c[i].T@c[j].T) for i in range(2) for j in (2,3)]
comm=[product(b.T,d[i].T@d[j].T) for i in range(2) for j in (2,3)]
vac=np.eye(32)[:,0];S=np.array([vac]+[p@vac for p in pair]).T
dyson=[]
for i in range(25):
 g=rng.normal(size=4)+1j*rng.normal(size=4)
 P=sum(a*v for a,v in zip(g,pair));Q=sum(a*v for a,v in zip(g,comm))
 assert np.linalg.norm((P+P.conj().T-Q-Q.conj().T)@S)<1e-14
 H0=np.diag(rng.normal(size=32));H0[0,0]=0
 V=P+P.conj().T;v=np.linalg.norm(g)
 for t in (-.2,.001,.01,.2):
  u=expm(-1j*t*(H0+V))@vac
  first=-1j*t*P@vac*np.sinc(np.diag(H0)*t/(2*np.pi))*np.exp(-.5j*np.diag(H0)*t)
  dyson.append(np.linalg.norm(u-vac-first)/(np.expm1(v*abs(t))-v*abs(t)))
a,b=math.log(2)/5,math.log(2)/139
heat=[(a-b)*po/(b*ra*math.expm1((a-b)*t)) for t,po,ra in [(2.25,3.68,18.3),(3.2,4.91,15.9),(5.2,6.99,12),(7.2,8.64,9.2),(11.2,10.53,5.6),(17.2,11.83,2.4),(26.2,12.18,.67)]]
assert max(spin)<1e-13 and max(recoil)<1e-12 and max(dyson)<1
report=dict(spin_max=max(spin),recoil_max=max(recoil),dyson_max=max(dyson),heat_x=heat,numpy=np.__version__)
print(report)
(base/'ch38-review-finite.json').write_text(json.dumps(report,indent=2),'utf8')

