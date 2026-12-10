"""Finite quadrature sign/normalization test of C16 channel identities.
This is NOT a continuum scattering discretization convergence proof.
"""
from pathlib import Path
import json,numpy as np
from numpy.polynomial.legendre import leggauss
pts=np.array([[x,y,z] for x in [-.4,0,.4] for y in [-.4,0,.4] for z in [-.4,0,.4]])
N=len(pts);weight=.064;wave=np.array([.8,1.3,.6j]);dist=np.linalg.norm(pts[:,None,:]-pts[None,:,:],axis=2)
# A real symmetric cell regularization preserves the relevant kernel adjoint algebra.
greens=[]
for k in wave:
 G=np.empty((N,N),complex);mask=dist>0;G[mask]=-np.exp(1j*k*dist[mask])/(4*np.pi*dist[mask]);np.fill_diagonal(G,-.7/(4*np.pi)-1j*k/(4*np.pi));greens.append(G*weight)
G=np.zeros((3*N,3*N),complex)
for b,g in enumerate(greens):G[b*N:(b+1)*N,b*N:(b+1)*N]=g
z,w=leggauss(20);ph=np.arange(40)*2*np.pi/40;dirs=np.array([[np.sqrt(1-t*t)*np.cos(p),np.sqrt(1-t*t)*np.sin(p),t] for t in z for p in ph]);aw=np.repeat(w,40)*2*np.pi/40
records=[]
for complex_offdiag in [False,True]:
 U0=np.array([[.08,.02+(.03j if complex_offdiag else 0),.01],[.02-(.03j if complex_offdiag else 0),-.04,.015],[.01,.015,.05]],complex)
 U=np.kron(U0,np.eye(N));d=np.array([0.,0.,1.]);inc=np.zeros(3*N,complex);inc[:N]=np.exp(1j*wave[0]*pts@d)
 psi=np.linalg.solve(np.eye(3*N)-G@U,inc);q=(U@psi).reshape(3,N)
 fs=[-weight/(4*np.pi)*np.exp(-1j*wave[b]*dirs@pts.T)@q[b] for b in [0,1]]
 ff=-weight/(4*np.pi)*np.exp(-1j*wave[0]*pts@d)@q[0]
 rhs=sum(wave[b].real/(4*np.pi)*np.dot(aw,abs(fs[b])**2) for b in [0,1]);res=abs(ff.imag-rhs)
 assert res<1e-12
 rownorm=float(np.max(np.sum(abs(G@U),axis=1)));assert rownorm<1
 rec={'complex_Hermitian':complex_offdiag,'discrete_operator_row_norm':rownorm,'channel_optical_residual':float(res)}
 if not complex_offdiag:
  n=dirs[137];forward=-weight/(4*np.pi)*np.exp(-1j*wave[1]*pts@n)@q[1]
  reverseinc=np.zeros(3*N,complex);reverseinc[N:2*N]=np.exp(-1j*wave[1]*pts@n)
  pr=np.linalg.solve(np.eye(3*N)-G@U,reverseinc);qr=(U@pr).reshape(3,N)
  rev=-weight/(4*np.pi)*np.exp(1j*wave[0]*pts@d)@qr[0]
  assert abs(forward-rev)<1e-12;rec['real_symmetric_reciprocity_residual']=float(abs(forward-rev))
 records.append(rec)
output={'model':'27 positions; 3 channels; k=.8,1.3,.6i; equal cell weight .064;20x40 angular quadrature; discrete algebra only','results':records}
Path('book/reviews/ch16-terra-current-channels.json').write_text(json.dumps(output,indent=2)+'\n');print(json.dumps(output,indent=2))

