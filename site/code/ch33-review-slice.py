"""Independent C33 Jacobi, spectral averaging, scattering and localization diagnostics."""
from pathlib import Path
import platform,hashlib,json,itertools
import numpy as np,scipy
from scipy.linalg import eigh_tridiagonal
from scipy.integrate import quad
root=Path(__file__).resolve().parents[1];html=root/'chapters/ch33.html';out=root/'research'
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
R=dict(html=sha(html),python=platform.python_version(),numpy=np.__version__,scipy=scipy.__version__)
def check(k,v,w,tol=2e-10):
 err=float(np.max(np.abs(np.asarray(v)-np.asarray(w))))
 R[k]=max(err,R.get(k,0));assert err<tol,(k,err)
def H(v,t):
 a=-t*np.eye(len(v),k=1);return np.diag(v)+a+a.T
lam=6.;s=.5;t=1.;As=lam**(-s)/(1-s);a=t**s*As
rng=np.random.default_rng(331263)
for x in [0,2,4]:
 v=np.array([-1.2,2.1,.6,-.8,1.1])
 # integrate simple Jacobi branches directly; F(E) Gaussian, integrate also via inverse site map
 def measure(u):
  vec=v.copy();vec[x]=u;e,V=eigh_tridiagonal(vec,-np.ones(len(v)-1))
  return (V[x,:]**2)@np.exp(-e**2)
 def energies(u):
  vec=v.copy();vec[x]=u;return np.linalg.eigvalsh(H(vec,t))
 lhs=quad(measure,-lam,lam,epsabs=1e-12)[0]
 rhs=sum(quad(lambda E:np.exp(-E*E),u,w)[0] for u,w in zip(energies(-lam),energies(lam)))
 check('spectral branch integral',lhs,rhs)
 assert lhs<=np.sqrt(np.pi)
 # test exact ratio as solution of the depleted equations for each pole
 A=H(v,t);e,V=np.linalg.eigh(A);mask=np.arange(len(v))!=x
 for j,E in enumerate(e):
  ratio=-np.linalg.solve(A[np.ix_(mask,mask)]-E*np.eye(len(v)-1),A[mask,x])
  check('depleted residue',ratio*V[x,j],V[mask,j])
# exceptional depleted pole with zero local spectral mass
e,V=np.linalg.eigh(H(np.zeros(3),1));check('zero center weight',V[1,1],0)
# Empirical diagnostics, separate from bounds on expectations.
for n in [1,2,4,8,12]:
 W=rng.uniform(-lam,lam,(1024,n));Hn=np.array([H(v,t) for v in W])
 E,U=np.linalg.eigh(Hn);G=np.linalg.inv(Hn-(.25+.02j)*np.eye(n))
 product=np.abs(U[:,0,:]*U[:,-1,:])
 for tau in [0,.1,10.,47.]:
  amplitude=np.abs(np.sum(U[:,0,:]*U[:,-1,:]*np.exp(-1j*tau*E),axis=1))
  assert np.all(amplitude<=product.sum(1)+1e-12)
 R['empirical '+str(n)]=[float(np.mean(abs(G[:,0,-1])**s)),As*a**(n-1),float(product.sum(1).mean()),2*(lam+2*t)/lam*a**(n-1)]
# Compare flux-normalized transfer with an independent scattering solve on sites 0 through N+1
for n in [1,2,3,5,8]:
 for k in [.31,1.2,2.4]:
  for v in [np.zeros(n),rng.uniform(-1.1,1.1,n)]:
   t=1.3;E=-2*t*np.cos(k);z=np.exp(1j*k)
   M=np.eye(2)
   for u in v:M=np.array([[(u-E)/t,-1],[1,0]])@M
   S=np.array([[z,z.conjugate()],[1,1]]);Q=np.linalg.solve(S,M@S)
   # solve full boundary matching with the two amplitudes as separate unknowns
   A=H(np.r_[0,v,0],t).astype(complex)-E*np.eye(n+2)
   A[0,0]-=t*z;A[-1,-1]-=t*z
   rhs=np.zeros((n+2,2),complex);rhs[0,0]=rhs[-1,1]=t*(1/z-z)
   sol=np.linalg.solve(A,rhs)
   tau=sol[-1,0]/z**(n+1);r=sol[0,0]-1
   check('left transmission phase',tau,z**(-n)/Q[1,1])
   check('right transmission phase',tau,sol[0,1]/z**(n+1))
   check('reflection',r,-Q[1,0]/Q[1,1])
   check('flux',abs(r)**2+abs(tau)**2,1)
   B=H(v,t).astype(complex)-E*np.eye(n);B[0,0]-=t*z;B[-1,-1]-=t*z
   check('lead elimination',abs(tau),2*t*np.sin(k)*abs(np.linalg.inv(B)[-1,0]))
   if n==1:check('single site',abs(tau)**2,1/(1+(v[0]/(2*t*np.sin(k)))**2))
   assert abs(np.log(np.linalg.norm(M,2))+np.log(abs(tau)))<np.log(2*np.linalg.cond(S))+1e-11
eta=np.arccosh(1.5);n=25
check('barrier ratio',np.exp(2*n*eta)/(1+2.25*(np.sinh(n*eta)/np.sinh(eta))**2),20/9)
from scipy.optimize import brentq
for a in [.3,1.,3.]:
 for u in [0.,.07,2.]:
  for c in [1,2]:
   val=quad(lambda y:a/np.sqrt(np.pi)*np.exp(-(c*a*y)**2/4-u/y**2),0,np.inf,epsabs=1e-13,epsrel=1e-13)[0]
   check('Levy density with exponent factor '+str(c*c),val,np.exp(-a*c*np.sqrt(u))/c)
for mode in [0,1]:
 def growth(w):
  q=np.log(w);theta=1. if mode else 1.-1./q
  return 4.5*quad(lambda y:np.exp((theta-1)*y-theta*q),0,2*q if mode else np.inf)[0]/(1.-mode*w**-2)
 rootw=brentq(lambda w:growth(w)-1,3,80)
 R['balance '+str(mode)]=rootw
 check('threshold equations',rootw,(2/(1.-rootw**-2) if mode else np.e)*4.5*np.log(rootw))
for b in [1,2,3]:
 n=sum(b**j for j in range(5))
 A=np.diag(rng.uniform(-3,3,n))
 for i in range(1,n):A[i,(i-1)//b]=A[(i-1)//b,i]=-.7
 for z in [-2+.4j,.2+.09j,2+.01j]:
  g=np.empty(n,complex)
  for i in reversed(range(n)):
   g[i]=1/(A[i,i]-z-.49*g[i*b+1:i*b+1+b].sum())
  inv=np.linalg.solve(A-z*np.eye(n),np.eye(n)[:,0])
  check('tree root',inv[0],g[0])
  check('tree imaginary',g[0].imag,z.imag*np.vdot(inv,inv))
 # Boundary response is squared real inverse row; construct using products.
 B=A-5*np.eye(n)
 p=np.zeros(n)
 for i in reversed(range(n)):
  g[i]=1/(B[i,i]-.49*g[i*b+1:i*b+1+b].sum())
  p[i]=abs(g[i])**2*(1 if i*b+1>=n else .49*p[i*b+1:i*b+1+b].sum())
 check('tree linearized',p[0],sum(np.linalg.inv(B)[0,-b**4:]**2))
for L in [3,17,1000]:
 for inv in [0.,.1,1.]:
  check('diffusion logarithm',quad(lambda q:1.3*q/(1.3*q*q+inv)/(2*np.pi),1/L,1/2)[0],np.log((1.3/4+inv)/(1.3/L**2+inv))/(4*np.pi))
for x in [-1e-5,-.01,.01,1e-5]:
 d=np.sign(x)*.1
 check('crossover signed',quad(lambda u:1/(1.5*u+.3*u*u),x,d)[0],np.log(d/x*(1.5+.3*x)/(1.5+.3*d))/1.5)

assert sha(html)==R['html']
f=out/('ch33-review-slice-'+R['html'][:8]+'.json');f.write_text(json.dumps(R,indent=2),'utf8')
print(f,R['flux'])
