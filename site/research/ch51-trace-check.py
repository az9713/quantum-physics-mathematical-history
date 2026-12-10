import numpy as np
I=np.eye(2);Z=np.zeros((2,2));s=[np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])]
g=[np.block([[Z,I],[I,Z]])]+[np.block([[Z,a],[-a,Z]]) for a in s]
g5=1j*g[0]@g[1]@g[2]@g[3]; PL=np.eye(4)-g5
eta=np.diag([1,-1,-1,-1]);p=np.array([2.,1.,0.,np.sqrt(3)]);k=np.array([3.,0.,3.,0.]);kp=np.array([4.,0.,0.,4.]);P=np.array([5.,0.,0.,0.]);sl=lambda v:sum(v[i]*eta[i,i]*g[i] for i in range(4))
t=0j
for a in range(4):
 for b in range(4):
  t+=np.trace(sl(p)@g[a]@PL@sl(k)@g[b]@PL)*np.trace(sl(kp)@(eta[a,a]*g[a])@PL@sl(P)@(eta[b,b]*g[b])@PL)
print('computed:',t,'claimed:',256*(P@eta@k)*(p@eta@kp))
