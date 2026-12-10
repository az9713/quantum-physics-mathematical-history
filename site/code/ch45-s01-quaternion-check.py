"""Exact arithmetic check of the proposed edge-coordinate rules on H_4(H)."""
import random, json, hashlib
from pathlib import Path
from fractions import Fraction as F
Z=(F(0),)*4
O=(F(1),F(0),F(0),F(0))
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def neg(x):return tuple(-a for a in x)
def bar(x):return (x[0],-x[1],-x[2],-x[3])
def mul(x,y):
 a,b,c,d=x;e,f,g,h=y
 return (a*e-b*f-c*g-d*h,a*f+b*e+c*h-d*g,a*g-b*h+c*e+d*f,a*h+b*g-c*f+d*e)
def zero(n):return [[Z for j in range(n)] for i in range(n)]
def plus(X,Y):return [[add(a,b) for a,b in zip(x,y)] for x,y in zip(X,Y)]
def mm(X,Y):
 n=len(X); R=zero(n)
 for i in range(n):
  for j in range(n):
   for k in range(n):R[i][j]=add(R[i][j],mul(X[i][k],Y[k][j]))
 return R
def star(X,Y):return plus(mm(X,Y),mm(Y,X))
def edge(i,j,a):
 X=zero(4);X[i][j]=a;X[j][i]=bar(a);return X
def unit(i,j):return edge(i,j,O)
def randq(r):return tuple(F(r.randint(-3,3)) for _ in range(4))
r=random.Random(4501);cases=0
for i in range(4):
 for j in range(4):
  for k in range(4):
   if len({i,j,k})<3:continue
   for trial in range(8):
    a,b=randq(r),randq(r)
    assert star(edge(i,j,a),edge(j,k,b))==edge(i,k,mul(a,b))
    assert edge(j,i,a)==edge(i,j,bar(a))
    cases+=1
for i in range(1,4):
 for j in range(1,4):
  if i==j:continue
  assert star(unit(0,i),unit(0,j))==unit(i,j)
print(json.dumps({'cases':cases,'coordinate_rule':'passed on H4(H), exact rational arithmetic','orientation':'passed','scope':'finite examples only; not an algebraic proof'}))
