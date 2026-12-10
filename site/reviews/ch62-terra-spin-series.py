import sympy as s
x=s.symbols('x');scalar=x/s.sinh(x);vector=(2+2*s.cosh(2*x))*scalar;spinor=4*s.cosh(x)*scalar
print('scalar:',s.series(scalar,x,0,6));print('vector:',s.series(vector,x,0,6));print('Dirac:',s.series(spinor,x,0,6));assert s.expand(s.series(vector,x,0,4).removeO()).coeff(x,2)==s.Rational(10,3);assert s.expand(s.series(spinor,x,0,4).removeO()).coeff(x,2)==s.Rational(4,3)
