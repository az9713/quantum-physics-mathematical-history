import sympy as s
x=s.symbols('x1:4');y=s.symbols('y1:4');r=sum(xi*yi for xi,yi in zip(x,y))
def C(f):return sum(s.diff(f,x[i],y[i]) for i in range(3))
def e12(f):return x[0]*s.diff(f,x[1])-y[1]*s.diff(f,y[0])
def e23(f):return x[1]*s.diff(f,x[2])-y[2]*s.diff(f,y[1])
for p in range(5):
 for q in range(5):
  for k in range(min(p,q)+1):
   h=x[0]**(p-k)*y[2]**(q-k)*r**k
   assert s.expand(e12(h))==0 and s.expand(e23(h))==0
   if k: assert s.expand(C(h)-k*(p+q-k+2)*x[0]**(p-k)*y[2]**(q-k)*r**(k-1))==0
   else:assert s.expand(C(h))==0
print('PASS: raising invariance and contraction formula p,q=0..4')
