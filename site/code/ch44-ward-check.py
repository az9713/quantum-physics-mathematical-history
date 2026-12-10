import numpy as np
I=np.eye(2);Z=np.zeros((2,2));S=[np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])];g=[np.block([[I,Z],[Z,-I]])]+[np.block([[Z,z],[-z,Z]]) for z in S];eta=[1,-1,-1,-1];eye=np.eye(4)
def sl(v):return sum(eta[i]*v[i]*g[i] for i in range(4))
def dot(a,b):return sum(eta[i]*a[i]*b[i] for i in range(4))
errors=[]
for x in [.01,.3,1,7]:
 for u in [-1,-.3,.4,1]:
  p=np.array([1.,0,0,0]);k=np.array([x,0,0,x]);y=1/(1+x*(1-u));kp=x*y*np.array([1,np.sqrt(1-u*u),0,u]);pp=p+k-kp;q=p+k;r=p-kp;a=dot(p,k);b=dot(p,kp);eps=np.array([0.,0,1,0]);
  X=sl(eps)@(sl(q)+eye)@sl(k)/(2*a)+sl(k)@(sl(r)+eye)@sl(eps)/(-2*b)
  Y=sl(kp)@(sl(q)+eye)@sl(eps)/(2*a)+sl(eps)@(sl(r)+eye)@sl(kp)/(-2*b)
  for W in (X,Y):errors.append(np.linalg.norm((sl(pp)+eye)@W@(sl(p)+eye)))
print('Ward identities: 16 kinematics, two photon replacements, mu=1, transverse y polarization')
print('max matrix norm',max(errors),'tolerance 1e-11');assert max(errors)<1e-11
