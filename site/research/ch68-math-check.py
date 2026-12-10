import numpy as np
from itertools import product
D=lambda a,b: int(a==b)
M=np.array([[D(a,i)*D(b,j)-D(a,j)*D(b,i) for b,j in product(range(3),repeat=2)] for a,i in product(range(3),repeat=2)],dtype=float)
v=np.linalg.svd(M,compute_uv=False)
assert np.allclose(v,[2]+[1]*8,atol=1e-12)
print('CFL singular values:',v)
for a in [.1,.5,1.]:
 delta=1/np.sinh(1/a);res=a*np.arcsinh(1/delta)-1
 print('lambda=',a,'delta/omega=',delta,'gap equation residual=',res)
 assert abs(res)<1e-12
