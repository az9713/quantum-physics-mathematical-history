import numpy as np
from itertools import product

def sw(n,i,j):
 d=2**n; a=np.zeros((d,d),complex)
 for k in range(d):
  bits=[(k>>(n-q-1))&1 for q in range(n)]; bits[i],bits[j]=bits[j],bits[i]; out=sum(v<<(n-q-1) for q,v in enumerate(bits));a[out,k]=1
 return a
N=3; size=2**N; ks=[-1.2,.15,1.4];h=.8j;eye=np.eye(size*2)
def T(z):
 t=eye.copy()
 for j,k in enumerate(ks):t=((z-k)*eye+h*sw(N+1,0,j+1))@t
 return t[:size,:size],t[:size,size:],t[size:,:size],t[size:,size:]
def eigs(z):return np.prod([z-k+h for k in ks]),np.prod([z-k for k in ks])
omega=np.eye(size)[:,0]; vs=[.3+.2j,1.1-.4j]; z=-.7+.3j
AA,BB,CC,DD=T(z); Bs=[T(v)[1] for v in vs]
seed=Bs[0]@Bs[1]@omega
for idx,(X,eps) in enumerate([(AA,-1),(DD,1)]):
 f=lambda x:1+eps*h/x
 g=lambda x:-eps*h/x
 rhs=eigs(z)[idx]*np.prod([f(z-v) for v in vs])*seed
 for j,v in enumerate(vs):
  other=1-j
  rhs+=g(z-v)*eigs(v)[idx]*f(v-vs[other])*(BB@Bs[other]@omega)
 print('off-shell',idx,'error',np.linalg.norm(X@seed-rhs))
print('B commutator',np.linalg.norm(Bs[0]@Bs[1]-Bs[1]@Bs[0]))
from itertools import permutations
from math import sqrt
sumk=sum(ks); pair=sum(ks[i]*ks[j] for i in range(N) for j in range(i+1,N)); disc=(2*sumk)**2-12*(pair-.8**2/4)
lams=[(2*sumk+s*sqrt(disc))/6 for s in [-1,1]]
for lam in lams:
 v=lam-h/2; a,d=eigs(v); residual=abs(a-d); seed=T(v)[1]@omega
 a_z,d_z=eigs(z); pred=a_z*(1-h/(z-v))+d_z*(1+h/(z-v))
 print('on-shell lambda, cancellation, eigen residual, seed norm',lam,residual,np.linalg.norm((AA+DD)@seed-pred*seed),np.linalg.norm(seed))
