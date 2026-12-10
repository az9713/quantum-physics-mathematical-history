"""Direct angular trace check, independent of scalar amplitude evaluation."""
import numpy as np,json
from pathlib import Path
from scipy.linalg import expm,block_diag
from numpy.polynomial.legendre import leggauss
s=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
K=sum(np.kron(1j*np.cross(np.eye(3)[i],np.eye(3)).T,s[i]) for i in range(3))
rng=np.random.default_rng(4095)
R={}
def check(key,x):
 err=float(np.max(np.abs(x)));R[key]=max(R.get(key,0.),err);assert err<2e-11,(key,err)
check('K',np.linalg.eigvalsh(K)-[-2,-2,1,1,1,1])
for j in range(40):
 k=rng.uniform(.4,3)
 u,v,w=rng.uniform(-3,3,3)
 S=block_diag(np.eye(2)*np.exp(2j*u),expm(2j*((v-w)*K+(2*v+w)*np.eye(6))/3))
 T=(S-np.eye(8))/(2j*k)
 check('elastic',S.conj()[email omitted](8))
 a,b,c=(np.exp(2j*np.array([u,v,w]))-1)/(2j*k)
 d=rng.normal(size=3);d/=np.linalg.norm(d)
 t=np.cross(d,rng.normal(size=3));t/=np.linalg.norm(t)
 def Y(x):return np.kron(np.r_[1,np.sqrt(3)*x],np.eye(2))
 total=0
 for z,wt in zip(*leggauss(8)):
  n=d*z+t*np.sqrt(1-z*z)
  F=Y(n)@T@Y(d).T
  N=np.einsum('i,ijk->jk',np.cross(d,t),s)
  A=a+(2*b+c)*z;B=(b-c)*np.sqrt(1-z*z)
  check('kernel',F-A*np.eye(2)-1j*B*N)
  D=[email omitted]().T/2
  check('normal',np.trace(N@D)-2*(A*B.conjugate()).imag)
  total+=np.trace(D)*2*np.pi*wt
 check('total',total-4*np.pi*(abs(a)**2+2*abs(b)**2+abs(c)**2))
print(R)
(Path(__file__).resolve().parents[1]/'research/ch40-review-angular.json').write_text(json.dumps(R,indent=2))
