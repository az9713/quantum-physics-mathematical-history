import numpy as np
I=np.eye(2,dtype=complex);X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]],complex);Z=np.diag([1,-1]).astype(complex)
g=[np.kron(X,X),np.kron(X,Y),np.kron(X,Z),np.kron(Y,I)];eye=np.eye(4)
for i in range(4):
 for j in range(4):assert np.allclose(g[i]@g[j]+g[j]@g[i],2*(i==j)*eye)
g5=-g[0]@g[1]@g[2]@g[3]; g12=(g[0]@g[1]-g[1]@g[0])/2;g34=(g[2]@g[3]-g[3]@g[2])/2
v=np.trace(g5@g12@g34);assert np.allclose(v,-4);print('tr(gamma5 gamma12 gamma34) =',v)
