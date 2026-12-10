import sympy as s
x,v=s.symbols('x v', positive=True)
f=v**-3+v**-1-2/x*(v**-1-v**-2)+x**-2*(1-2/v+v**-2)
P=-s.Rational(1,2)/v**2+(1-2/x-2/x**2)*s.log(v)-(2/x+1/x**2)/v+v/x**2
assert s.simplify(s.diff(P,v)-f)==0
D=s.simplify((P.subs(v,1+2*x)-P.subs(v,1))/x)
S=2*((1+x)/x**2*(2*(1+x)/(1+2*x)-s.log(1+2*x)/x)+s.log(1+2*x)/(2*x)-(1+3*x)/(1+2*x)**2)
assert s.simplify(D-S)==0
ratio=s.simplify((s.pi*s.Symbol('alpha')**2*D)/(8*s.pi*s.Symbol('alpha')**2/3))
small=s.series(ratio,x,0,4)
print('Primitive derivative difference:',s.simplify(s.diff(P,v)-f))
print('Total-source crosswalk difference:',s.simplify(D-S))
print('Sigma / sigma_T expansion:',small)
