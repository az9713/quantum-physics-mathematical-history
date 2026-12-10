import numpy as np
rng=np.random.default_rng(617)
for m,n in [(2,3),(3,2),(3,4)]:
 for _ in range(30):
  C=rng.normal(size=(m,n))+1j*rng.normal(size=(m,n)); C/=np.linalg.norm(C)
  U,s,Vh=np.linalg.svd(C,full_matrices=False)
  assert np.allclose(C,(U*s)@Vh)
  psi=C.reshape(-1); rho=np.outer(psi,psi.conj()).reshape(m,n,m,n)
  a=np.trace(rho,axis1=1,axis2=3); b=np.trace(rho,axis1=0,axis2=2)
  assert np.allclose(a,[email omitted]().T) and np.allclose(b,[email omitted]())
  assert np.allclose(np.sort(np.linalg.eigvalsh(a))[-min(m,n):],np.sort(np.linalg.eigvalsh(b))[-min(m,n):])
for g in [0,.125,.5,1]:
 K=[np.diag([1,np.sqrt(1-g)]),np.array([[0,np.sqrt(g)],[0,0]])]
 C=sum(np.outer(k.T.reshape(-1),k.T.reshape(-1).conj()) for k in K)
 assert np.allclose(np.linalg.eigvalsh(C),[0,0,g,2-g])
 assert np.allclose(sum(k.conj().T@k for k in K),np.eye(2))
for t in np.linspace(0,np.pi/2,101):
 psi=np.array([np.cos(t),0,0,np.sin(t)]); rho=np.outer(psi,psi).reshape(2,2,2,2)
 a=np.trace(rho,axis1=1,axis2=3)
 assert np.allclose(np.trace(a@a),1-.5*np.sin(2*t)**2)
 assert np.allclose(np.linalg.eigvalsh(rho.transpose(0,3,2,1).reshape(4,4))[0],-np.sin(t)*np.cos(t))
print('PASS complex Schmidt, marginals, Choi eigenvalues, and 101 figure points')
