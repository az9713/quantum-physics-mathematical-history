import numpy as np
s1=np.array([[0,1],[1,0]],complex);s2=np.array([[0,-1j],[1j,0]],complex);s3=np.diag([1,-1]);s=[s1,s2,s3];I=np.eye(2);Z=np.zeros((2,2));G0=np.block([[I,Z],[Z,-I]]);G=[G0]+[np.block([[Z,a],[-a,Z]]) for a in s];al=[G0@G[i+1] for i in range(3)]
for z in [-.6,0,.8]:
 p=np.array([0,0,1.]);q=np.array([np.sqrt(1-z*z),0,z]);k=(p-q)/np.linalg.norm(p-q);P=np.eye(3)-np.outer(k,k);A=np.eye(4)-sum(q[i]*al[i] for i in range(3));B=np.eye(4)+sum(p[i]*al[i] for i in range(3));L=np.trace(G0@A@G0@B)/8;T=sum(P[i,j]*np.trace(G[i+1]@A@G[j+1]@B)/8 for i in range(3) for j in range(3));print('z',z,'longitudinal',L.real,'target',(1+z)/2,'euclidean_transverse',-T.real,'target',(3-z)/2)
