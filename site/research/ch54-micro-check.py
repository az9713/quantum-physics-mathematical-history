import numpy as np
sx=np.array([[0,1],[1,0]],complex)/2
sy=np.array([[0,-1j],[1j,0]],complex)/2
sz=np.diag([-.5,.5])
sp=np.array([[0,0],[1,0]],complex);sm=sp.T.conj()
assert np.allclose(sp@sm-sm@sp,2*sz)
for xi,delta in [(0.,.3),(.4,.3),(2.,.3)]:
 h=2*xi*sz-2*delta*sx
 eig=np.linalg.eigvalsh(h); target=np.sqrt(xi*xi+delta*delta)
 assert np.allclose(eig,[-target,target]);print('xi=',xi,'delta=',delta,'pair eigenvalues=',eig)
for omega,delta in [(1.,.1),(1.,.5)]:
 x=np.linspace(-omega,omega,200001); measured=np.trapezoid(delta**2/(x*x+delta**2)**1.5,x); exact=2*omega/np.sqrt(omega**2+delta**2)
 assert abs(measured-exact)<1e-8; print('omega=',omega,'delta=',delta,'integral residual=',measured-exact)
