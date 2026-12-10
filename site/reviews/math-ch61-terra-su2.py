import sympy as s
v,h,g=s.symbols('v h g',real=True)
x=s.symbols('x1:4',real=True);c=s.symbols('a1:4',real=True)
T=[s.Matrix([[0,1],[1,0]])/2,s.Matrix([[0,-s.I],[s.I,0]])/2,s.diag(1,-1)/2]
phi=s.Matrix([x[1]+s.I*x[0],v+h-s.I*x[2]])/s.sqrt(2)
d=s.expand(s.I*g*sum((c[i]*T[i] for i in range(3)),s.zeros(2))*phi)
print('delta h/g=',s.simplify(s.sqrt(2)*s.re(d[1])/g))
print('delta chi1/g=',s.simplify(s.sqrt(2)*s.im(d[0])/g))
print('delta chi2/g=',s.simplify(s.sqrt(2)*s.re(d[0])/g))
print('delta chi3/g=',s.simplify(-s.sqrt(2)*s.im(d[1])/g))
