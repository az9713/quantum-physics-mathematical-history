import numpy as np
from itertools import product
I=np.eye(3,dtype=complex)
e=lambda i,j: np.eye(3,dtype=complex)[[i]][email omitted](3,dtype=complex)[[j]]
T=[]
for i,j in [(0,1),(0,2),(1,2)]:
 T.extend([(e(i,j)+e(j,i))/2, -1j*(e(i,j)-e(j,i))/2])
T.extend([np.diag([1,-1,0])/2,np.diag([1,1,-2])/(2*np.sqrt(3))])
err=max(abs(sum(t[i,j]*t[k,l] for t in T)-.5*((i==l)*(j==k)-(i==j)*(k==l)/3)) for i,j,k,l in product(range(3),repeat=4))
cas=np.max(np.abs(sum(t@t for t in T)-4*I/3))
assert err<1e-12 and cas<1e-12
print('SU(3) completeness max error:',err,'Casimir max error:',cas)
print('R benchmarks:',[3*sum(q*q for q in x) for x in ([2/3,-1/3,-1/3],[2/3,-1/3,-1/3,2/3],[2/3,-1/3,-1/3,2/3,-1/3],[2/3,-1/3,-1/3,2/3,-1/3,2/3])])

