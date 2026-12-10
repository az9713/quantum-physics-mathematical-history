import numpy as np
I=np.eye(2,dtype=complex); O=np.zeros((2,2),complex)
s=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]],complex),np.diag([1,-1]).astype(complex)]
g=[np.block([[O,I],[I,O]])]+[np.block([[O,a],[-a,O]]) for a in s]
g5=1j*g[0]@g[1]@g[2]@g[3]; PL=np.eye(4)-g5
eta=np.diag([1,-1,-1,-1]);
def dot(a,b): return a@eta@b
def slash(v): return sum(v[i]*eta[i,i]*g[i] for i in range(4))
def event(rng):
    M=1.0; s=rng.uniform(.02,.95); E=(1-s)/2; q0=(1+s)/2; qz=-E
    p=np.array([E,E*np.sqrt(1-rng.uniform(-1,1)**2),0,0])
    # rotate electron direction with random unit vector
    n=rng.normal(size=3); n/=np.linalg.norm(n); p=np.r_[E,E*n]
    q=np.r_[q0,-p[1:]]; beta=q[1:]/q[0]; b2=beta@beta; gam=q0/np.sqrt(s)
    n2=rng.normal(size=3); n2/=np.linalg.norm(n2); e=np.sqrt(s)/2
    def boost(v):
        t,x=v[0],v[1:]; bp=beta@x
        return np.r_[gam*(t+bp), x+(((gam-1)*bp/b2)+gam*t)*beta] if b2 else v
    k=boost(np.r_[e,e*n2]); kp=boost(np.r_[e,-e*n2]); P=np.array([1.,0,0,0])
    assert np.linalg.norm(P-p-k-kp)<1e-12
    return P,p,k,kp
rng=np.random.default_rng(20261209)
errs=[]
for _ in range(50):
    P,p,k,kp=event(rng)
    t=0j
    for a in range(4):
      for b in range(4):
        t+=np.trace(slash(p)@g[a]@PL@slash(k)@g[b]@PL)*np.trace(slash(kp)@(eta[a,a]*g[a])@PL@slash(P)@(eta[b,b]*g[b])@PL)
    rhs=256*dot(P,k)*dot(p,kp)
    errs.append(abs(t-rhs)/abs(rhs))
print('seed=20261209 events=50; all massless daughters; P=(1,0,0,0); momentum conservation enforced')
print('max relative trace-identity error:',format(max(errs),'.3e'))
