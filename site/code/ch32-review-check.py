"""Independent finite-CAR/SW normalization checks for provisional C32 slice."""
from pathlib import Path
import numpy as np,json,hashlib,math
from scipy.linalg import expm
B=Path(__file__).resolve().parents[1]
out={'sha256':hashlib.sha256((B/'chapters/ch32.html').read_bytes()).hexdigest(),'SW':[]}
L=6;dim=2**L
ops=[]
for j in range(L):
 a=np.zeros((dim,dim),complex)
 for w in range(dim):
  if w>>j&1:a[w^(1<<j),w]=(-1)**((w&((1<<j)-1)).bit_count())
 ops.append(a)
nums=[a.conj().T@a for a in ops];I=np.eye(dim)
for i in range(L):
 for j in range(L):
  assert np.linalg.norm(ops[i]@ops[j].conj().T+ops[j].conj().T@ops[i]-(I if i==j else 0))<1e-13
pauli=[np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])]
S=[sum((p[a,b]/2*ops[a].conj().T@ops[b] for a in range(2) for b in range(2)),start=np.zeros((dim,dim),complex)) for p in pauli]
P=np.diag([int((w&1)+((w>>1)&1)==1) for w in range(dim)])
for scale in [.01,.05,.2]:
 ed=-2.;U=5.;eps=[-.3,.4];vv=scale*np.array([1+.7j,-.4+.9j]);delta=min(-ed,ed+U)-max(abs(x) for x in eps)
 H0=ed*(nums[0]+nums[1])+U*nums[0]@nums[1]
 for k in range(2):H0+=eps[k]*(nums[2+2*k]+nums[3+2*k])
 V=np.zeros_like(H0);G=np.zeros_like(H0);A=1/(np.array(eps)-ed);C=1/(np.array(eps)-ed-U)
 for k in range(2):
  for spin in range(2):
   t=vv[k]*ops[2+2*k+spin].conj().T@ops[spin]
   V+=t+t.conj().T;coef=A[k]*(I-nums[1-spin])+C[k]*nums[1-spin];G+=coef@(t-t.conj().T)
 comm=G@H0-H0@G
 assert np.linalg.norm(comm+V)<1e-12
 exact=P@(H0+(G@V-V@G)/2)@P
 pred=P@H0@P-sum(abs(vv[k])**2*A[k] for k in range(2))*P
 for k in range(2):
  for l in range(2):
   n=sum((ops[2+2*k+a].conj().T@ops[2+2*l+a] for a in range(2)),start=np.zeros_like(H0))
   spin=[sum((p[a,b]/2*ops[2+2*k+a].conj().T@ops[2+2*l+b] for a in range(2) for b in range(2)),start=np.zeros_like(H0)) for p in pauli]
   J=vv[k]*vv[l].conjugate()*(A[k]+A[l]-C[k]-C[l]);W=vv[k]*vv[l].conjugate()*(A[k]+A[l]+C[k]+C[l])/4
   pred+=P@(J*sum((a@b for a,b in zip(S,spin)),start=np.zeros_like(H0))+W*n)@P
 err=np.linalg.norm(exact-pred,2);assert err<1e-12
 sn=np.linalg.norm(G,2);vn=np.linalg.norm(V,2);rem=np.linalg.norm(expm(G)@(H0+V)@expm(-G)-H0-(G@V-V@G)/2,2);bound=2*sn*sn*vn*math.exp(2*sn)
 assert rem<=bound and sn<=2*np.linalg.norm(vv)/delta+1e-13 and abs(vn-2*np.linalg.norm(vv))<1e-12
 out['SW'].append({'scale':scale,'coefficient_error':err,'generator_norm':sn,'remainder':rem,'bound':bound})
# Contract explicit impurity/electron Pauli matrices, including both orders.
SS=[p/2 for p in pauli];dot=sum((np.kron(a,p) for a,p in zip(SS,pauli)),start=np.zeros((4,4),complex))
ee=sum((np.kron(a@b,p@q) for a,p in zip(SS,pauli) for b,q in zip(SS,pauli)),start=np.zeros((4,4),complex))
hh=sum((np.kron(b@a,p@q) for a,p in zip(SS,pauli) for b,q in zip(SS,pauli)),start=np.zeros((4,4),complex))
assert np.linalg.norm(ee-(.75*np.eye(4)-dot))<1e-13 and np.linalg.norm(hh-(.75*np.eye(4)+dot))<1e-13
vertex_delta=(-ee+hh)/4
assert np.linalg.norm(vertex_delta-dot/2)<1e-13
out['shell']={'rho_J2_log_coefficient':1,'spin_flip_delta_M':float(vertex_delta[1,2].real),'normalization':'M=J*S.sigma/2; per-spin rho; log integral per electron/hole shell'}
out['history']=[];rng=np.random.default_rng(32049)
def second(A):return sum((A[i,j]*ops[i].conj().T@ops[j] for i in range(L) for j in range(L)),start=np.zeros((dim,dim),complex))
for trial in range(3):
 aa=[.07*(rng.normal(size=(L,L))+1j*rng.normal(size=(L,L))) for _ in range(3)]
 ff=[expm(second(a)) for a in aa];uu=[expm(a) for a in aa]
 lhs=np.trace(ff[0]@ff[1]@ff[2]);rhs=np.linalg.det(np.eye(L)+uu[0]@uu[1]@uu[2]);err=abs(lhs-rhs);assert err<1e-11
 o1=np.zeros((L,L));o1[0,1]=1;o2=o1.T
 direct=np.trace(ff[0]@second(o1)@ff[1]@second(o2)@ff[2])
 corners=sum(x*y*np.linalg.det(np.eye(L)+uu[0]@(np.eye(L)+x*o1)@uu[1]@(np.eye(L)+y*o2)@uu[2]) for x in [-1,1] for y in [-1,1])/4
 assert abs(direct-corners)<1e-11
 out['history'].append({'trace_error':float(err),'two_insertions_error':float(abs(direct-corners))})
out['orthogonality']=[]
for alpha in [.1,.3,-.4]:
 c=alpha*alpha;K=c*c/(2*(1-c));ll=np.arange(1,20001,dtype=float)
 constant=-c*(np.euler_gamma+1)+np.sum(ll*(np.log1p(-c/ll**2)+c/ll**2))
 for N in [1,3,11,41]:
  j=np.arange(N);matrix=np.sin(np.pi*alpha)/(np.pi*(j[None,:]-j[:,None]+alpha))
  sign,ld=np.linalg.slogdet(matrix);formula=N*np.log(abs(np.sin(np.pi*alpha)/(np.pi*alpha)))-sum((N-l)*np.log1p(-c/l**2) for l in range(1,N))
  assert abs(ld-formula)<1e-11
  deviation=abs(ld+c*np.log(N)-constant);bound=2*c/N+3*K/N**2;assert deviation<bound
  out['orthogonality'].append({'alpha':alpha,'N':N,'determinant_error':float(abs(ld-formula)),'log_asymptotic_error':float(deviation),'bound':bound})
out['truncation']=[]
for trial in range(10):
 A=np.diag([-3.,-1.,.2]);D=np.diag([2.,4.]);BB=.08*(rng.normal(size=(3,2))+1j*rng.normal(size=(3,2)));bn=np.linalg.norm(BB,2);gap=1.8
 H=np.block([[A,BB],[BB.conj().T,D]]);e=np.linalg.eigvalsh(H);mu=np.diag(A)
 assert np.all(e[:3]>=mu-bn*bn/gap-1e-13) and np.all(e[:3]<=mu+1e-13) and e[3]>=2-bn-1e-13
 out['truncation'].append({'coupling_norm':float(bn),'min_lower_bound_slack':float(np.min(e[:3]-mu+bn*bn/gap))})
(B/'reviews/ch32-review-check-results.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
