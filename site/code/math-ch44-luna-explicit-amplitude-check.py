import numpy as np
I2=np.eye(2,dtype=complex); Z=np.zeros((2,2),dtype=complex)
sigma=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]],complex),np.diag([1,-1]).astype(complex)]
# Dirac representation and metric (+---)
gamma=[np.block([[I2,Z],[Z,-I2]])]+[np.block([[Z,s],[-s,Z]]) for s in sigma]
metric=np.array([1.,-1.,-1.,-1.]); I4=np.eye(4,dtype=complex)
def slash(v): return sum(metric[i]*v[i]*gamma[i] for i in range(4))
def u_spinor(p,spin,m):
    E,px,py,pz=p
    chi=np.eye(2,dtype=complex)[:,spin]
    return np.sqrt(E+m)*np.concatenate([chi, (px*sigma[0]+py*sigma[1]+pz*sigma[2])@chi/(E+m)])
def dot(a,b): return float(np.dot(metric*a,b))
def pol4(e): return np.array([0.,*e])
maxerr=0.
for x in [.03,.2,.7,2.,8.]:
  for c in [-.8,-.1,.4,.95]:
    st=np.sqrt(1-c*c); y=1/(1+x*(1-c)); mu=1.
    p=np.array([1.,0,0,0]); k=np.array([x,0,0,x]); kp=x*y*np.array([1.,st,0.,c]); pp=p+k-kp
    q=p+k; r=p-kp; a=dot(p,k); b=dot(p,kp)
    epsin=[np.array([1.,0,0]),np.array([0.,1.,0])]
    epsout=[np.array([c,0.,-st]),np.array([0.,1.,0])]
    msq=0.
    for si in range(2):
      ui=u_spinor(p,si,mu)
      for so in range(2):
        uo=u_spinor(pp,so,mu); bar=uo.conj().T@gamma[0]
        for ei in epsin:
          for eo in epsout:
            Gi=slash(pol4(ei)); Go=slash(pol4(eo))
            amp=bar@(Go@(slash(q)+mu*I4)@Gi/(2*a) + Gi@(slash(r)+mu*I4)@Go/(-2*b))@ui
            msq+=abs(amp)**2/4.
    closed=2*((a/b)+(b/a)+2*mu**2*(1/a-1/b)+mu**4*(1/a-1/b)**2)
    err=abs(msq-closed)/(1+abs(closed)); maxerr=max(maxerr,err)
    assert err<1e-11,(x,c,msq,closed,err)
print('Independent explicit-spinor and physical-polarization sum vs Eq.44.12')
print('20 electron-rest-frame kinematics; max scaled error =',maxerr)

