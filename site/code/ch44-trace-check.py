import numpy as np
I=np.eye(2);Z=np.zeros((2,2));sig=[np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])]
g=[np.block([[I,Z],[Z,-I]])]+[np.block([[Z,s],[-s,Z]]) for s in sig];eta=[1,-1,-1,-1];eye=np.eye(4)
def sl(v):return sum(eta[i]*v[i]*g[i] for i in range(4))
def dot(a,b):return sum(eta[i]*a[i]*b[i] for i in range(4))
maxerr=0;count=0
for x in [.001,.1,.7,1.,10.]:
 for u in [-1.,-.4,0.,.3,1.]:
  y=1/(1+x*(1-u));p=np.array([1.,0,0,0]);k=np.array([x,0,0,x]);kp=x*y*np.array([1,np.sqrt(1-u*u),0,u]);pp=p+k-kp;q=p+k;r=p-kp;a=dot(p,k);b=dot(p,kp);ts=tu=tc=0j
  for n in range(4):
   for j in range(4):
    gn=g[n];gj=g[j];w=eta[n]*eta[j]
    ts+=w*np.trace((sl(pp)+eye)@gn@(sl(q)+eye)@gj@(sl(p)+eye)@gj@(sl(q)+eye)@gn)
    tu+=w*np.trace((sl(pp)+eye)@gj@(sl(r)+eye)@gn@(sl(p)+eye)@gn@(sl(r)+eye)@gj)
    tc+=w*np.trace((sl(pp)+eye)@gn@(sl(q)+eye)@gj@(sl(p)+eye)@gn@(sl(r)+eye)@gj)
  expected=np.array([32*(1+a+a*b),32*(1-b+a*b),16*(2+a-b)]);actual=np.array([ts,tu,tc]);err=np.max(np.abs(actual-expected)/(1+np.abs(expected)));maxerr=max(maxerr,float(err));count+=1;assert err<1e-11
print('Dirac representation; mu=1; x in [.001,.1,.7,1,10]; cos(theta) in [-1,-.4,0,.3,1]')
print('cases',count,'maximum scaled error',maxerr,'tolerance',1e-11,'numpy',np.__version__)
