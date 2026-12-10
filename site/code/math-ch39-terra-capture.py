"""Independent singlet/triplet magnetic spin-factor check."""
import json
import numpy as np
sx=np.array([[0,1],[1,0]],complex); sy=np.array([[0,-1j],[1j,0]],complex); sz=np.diag([1,-1]).astype(complex)
s=np.array([0,1,-1,0],complex)/np.sqrt(2)
triplets=np.array([[1,0,0,0],[0,1/np.sqrt(2),1/np.sqrt(2),0],[0,0,0,1]],complex)
terms=[]
for p in (sx,sy,sz):
    d=(np.kron(p,np.eye(2))-np.kron(np.eye(2),p))@s
    terms.append(float(np.sum(abs(triplets.conj()@d)**2)))
assert np.allclose(terms,[4,4,4])
print(json.dumps({'spin_difference_operator_normalization':'(sigma_p-sigma_n)/2','components':[x/4 for x in terms],'sum':sum(terms)/4,'unpolarized_factor':sum(terms)/16},indent=2))
