"""Exact checks of the Cayley-Dickson table; finite samples only."""
import random,json
Z=(0,0,0,0); O=(1,0,0,0)
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def neg(x):return tuple(-a for a in x)
def bar(x):return (x[0],-x[1],-x[2],-x[3])
def mul(x,y):
 a,b,c,d=x;e,f,g,h=y
 return (a*e-b*f-c*g-d*h,a*f+b*e+c*h-d*g,a*g-b*h+c*e+d*f,a*h+b*g-c*f+d*e)
def oa(x,y):return (add(x[0],y[0]),add(x[1],y[1]))
def om(x,y):
 a,b=x;c,d=y
 return (add(mul(a,c),neg(mul(bar(d),b))),add(mul(d,a),mul(b,bar(c))))
def ob(x):return (bar(x[0]),neg(x[1]))
z=(Z,Z);one=(O,Z);w=(Z,O)
def norm(x):return sum(a*a for q in x for a in q)
def qm(x):return (x,Z)
r=random.Random(4502)
for t in range(500):
 a,b,c,d=[tuple(r.randint(-2,2) for i in range(4)) for j in range(4)]
 assert om(qm(a),om(qm(d),w))==om(qm(mul(d,a)),w)
 x=(a,b); y=(c,d)
 assert norm(om(x,y))==norm(x)*norm(y)
 assert om(x,ob(x))==((norm(x),0,0,0),Z)
def matr():return [[z for _ in range(3)] for _ in range(3)]
def sum_mat(A,B):return [[oa(A[i][j],B[i][j]) for j in range(3)] for i in range(3)]
def matmul(A,B):
 C=matr()
 for i in range(3):
  for j in range(3):
   for k in range(3):C[i][j]=oa(C[i][j],om(A[i][k],B[k][j]))
 return C
def star(A,B):return sum_mat(matmul(A,B),matmul(B,A))
def herm():
 A=matr()
 for i in range(3):
  A[i][i]=((r.randint(-2,2),0,0,0),Z)
  for j in range(i+1,3):
   A[i][j]=(tuple(r.randint(-2,2) for _ in range(4)),tuple(r.randint(-2,2) for _ in range(4)))
   A[j][i]=ob(A[i][j])
 return A
for t in range(50):
 X,Y=herm(),herm(); XX=star(X,X)
 assert star(XX,star(X,Y))==star(X,star(XX,Y))
print(json.dumps({'norm_trials':500,'cross_identity':'passed','norm_and_conjugate':'passed','albert_jordan_trials':50,'scope':'finite exact arithmetic checks, not a universal proof'}))
