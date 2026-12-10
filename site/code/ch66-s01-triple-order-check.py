from itertools import permutations
from sympy import Matrix,eye
A=Matrix([[1,1],[0,1]]); B=Matrix([[1,0],[-1,1]])
assert A*B*A==B*A*B
for h in permutations(range(3)):
 def word(seq):
  p=[0,1,2]; w=[]
  for j in seq:
   q=1 if h[p[j]]>h[p[j+1]] else -1
   w.append((j,q)); p[j],p[j+1]=p[j+1],p[j]
  return w
 def val(w):
  m=eye(2)
  for i,e in w:m=m*([A,B][i]**e)
  return m
 x,y=word((0,1,0)),word((1,0,1)); assert val(x)==val(y) and sum(e for _,e in x)==sum(e for _,e in y)
 print(h,x,y,'matrix and exponent agree')
