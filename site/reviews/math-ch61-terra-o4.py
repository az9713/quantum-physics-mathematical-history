import sympy as s
N=4
basis=[]
for i in range(N):
 for j in range(i,N):
  a=s.zeros(N);a[i,j]=1
  if i!=j:a[j,i]=1
  basis.append(a)
def K(A):return 2*A+s.trace(A)*s.eye(N)
coords=[(i,j) for i in range(N) for j in range(i,N)]
M=s.Matrix([[K(t)[i,j] for t in basis] for i,j in coords])
print('symmetric two-scalar matrix dimension:',M.shape)
print('eigenvalues and multiplicities:',M.eigenvals())
print('normalized s-wave prefactor: -m_h^2/(32*pi*v^2), singlet -3*m_h^2/(16*pi*v^2)')
