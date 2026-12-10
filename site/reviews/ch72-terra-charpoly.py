import sympy as sp
u,v,s,L=sp.symbols('u v s L', real=True)
M=sp.Matrix([[v*v,0,-u*v],[0,v*v+s*u*u,0],[-s*u*v,0,s*u*u]])
p=sp.factor((L*sp.eye(3)-M).det());target=sp.factor(L*(L-(v*v+s*u*u))**2)
assert sp.expand(p-target)==0
print('PASS characteristic polynomial:',p)
