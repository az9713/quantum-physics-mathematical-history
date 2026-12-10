import numpy as np
I=np.eye(2); Z=np.zeros((2,2));sg=[np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])];g=[np.block([[I,Z],[Z,-I]])]+[np.block([[Z,z],[-z,Z]]) for z in sg];eta=[1,-1,-1,-1]
def sl(v):return sum(eta[i]*v[i]*g[i] for i in range(4))
def dot(a,b):return sum(eta[i]*a[i]*b[i] for i in range(4))
rng=np.random.default_rng(20261209); maxerr=0
for _ in range(30):
 A,B,C,D=rng.normal(size=(4,4));m=float(rng.uniform(.2,2));tr=0j
 for n in range(4):
  for j in range(4):
   tr+=eta[n]*eta[j]*np.trace((sl(A)+m*np.eye(4))@g[n]@(sl(B)+m*np.eye(4))@g[j]@(sl(C)+m*np.eye(4))@g[n]@(sl(D)+m*np.eye(4))@g[j])
 v=[A,B,C,D];theory=-32*dot(A,C)*dot(B,D)+16*m*m*sum(dot(v[i],v[j]) for i in range(4) for j in range(i+1,4))-32*m**4
 e=abs(tr-theory)/(1+abs(theory));maxerr=max(maxerr,e)
print('general interference trace: cases 30, seeded 20261209; max scaled error',maxerr)
assert maxerr<1e-11
