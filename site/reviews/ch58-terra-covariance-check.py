from pathlib import Path
import numpy as np,json
rng=np.random.default_rng(5801)
z=rng.normal(size=(3,3))+1j*rng.normal(size=(3,3));u,r=np.linalg.qr(z);u=u/np.linalg.det(u)**(1/3)
eps=np.zeros((3,3,3));eps[0,1,2]=eps[1,2,0]=eps[2,0,1]=1;eps[0,2,1]=eps[2,1,0]=eps[1,0,2]=-1
x=rng.normal(size=(3,3,3))+1j*rng.normal(size=(3,3,3));x=(x+x.transpose(1,0,2))/2
y=np.einsum('ia,jb,kc,abc->ijk',u,u,u,x);A=np.einsum('aik,ijk->aj',eps,x);B=np.einsum('aik,ijk->aj',eps,y);expected=np.linalg.inv(u).T@A@u.T
err=np.linalg.norm(B-expected);wrong=np.linalg.norm(B-u@[email omitted](u));print(json.dumps({'seed':5801,'unitarity_error':float(np.linalg.norm(u.conj()[email omitted](3))),'det_error':float(abs(np.linalg.det(u)-1)),'correct_dual_first_residual':float(err),'untransposed_conjugation_residual':float(wrong),'scope':'illustrative fixed random SU(3) covariance check, not proof'}))
