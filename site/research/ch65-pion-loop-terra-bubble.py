import sympy as S
s,t,u,D=S.symbols('s t u D');
def dot(x,y):
 return (D*s*s/4+s*(t if (x,y) in [('a','c'),('b','d')] else u)/2)/(D-1)
def integ(expr):
 a,b,c,d=S.symbols('a b c d');m={'a':a,'b':b,'c':c,'d':d};p=S.Poly(S.expand(expr),a,b,c,d);out=0
 for powers,coef in p.terms():
  degree=sum(powers)
  if degree==0: out+=coef
  elif degree==1:out+=coef*(-s/2)
  elif degree==2:
   names=[str(v) for v,e in zip((a,b,c,d),powers) for _ in range(e)];out+=coef*dot(*names)
  else:raise ValueError(powers)
 return S.factor(out)
a,b,c,d=S.symbols('a b c d');delta=lambda i,j:int(i==j)
def pair(A,B,C,E):
 ret=0
 for i in range(3):
  for j in range(3):
   v=delta(A,B)*delta(i,j)*s+delta(A,i)*delta(B,j)*a+delta(A,j)*delta(B,i)*b
   w=delta(C,E)*delta(i,j)*s+delta(C,i)*delta(E,j)*c+delta(C,j)*delta(E,i)*d
   ret+=v*w
 return S.factor(integ(ret)/2)
for labels in [(0,0,1,1),(0,1,0,1),(0,1,1,0),(0,0,0,0)]:print(labels, pair(*labels))
