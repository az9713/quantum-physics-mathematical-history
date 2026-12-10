import sympy as s
from itertools import combinations_with_replacement
basis=list(combinations_with_replacement(range(3),2))
cols=[]
for i,j in basis:
 for k in range(3):
  m=s.zeros(3)
  for l in range(3):
   m[i,l]+=s.LeviCivita(j,k,l)
   m[j,l]+=s.LeviCivita(i,k,l)
  cols.append(s.Matrix(list(m)))
T=s.Matrix.hstack(*cols)
print('Sym²(V) tensor V dimension:',len(cols),'map rank:',T.rank(),'kernel:',18-T.rank())
print('trace of every image:',all(sum(T[3*i+i,j] for i in range(3))==0 for j in range(18)))
for i in range(3):
 for j in range(3):
  if i!=j:
   m=s.zeros(3);m[i,j]=1
   assert T.row_join(s.Matrix(list(m))).rank()==8
print('all six off-diagonal units in image: yes')
for m in [s.diag(1,-1,0),s.diag(0,1,-1)]:assert T.row_join(s.Matrix(list(m))).rank()==8
print('two Cartan differences in image: yes')
