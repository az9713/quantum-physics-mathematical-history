"""Exact algebra for the equal-mass overlapping sunset Schwinger matrix."""
import sympy as s
a,b,c=s.symbols('a b c', positive=True)
A=s.Matrix([[a+c,c],[c,b+c]])
U=s.expand(A.det()); P=a*b*c
v=s.Matrix([c,c]); residual=s.factor(c-(v.T*A.inv()*v)[0])
assert s.simplify(U-(a*b+b*c+c*a))==0
assert s.simplify(residual-P/U)==0
print('det A =',U)
print('momentum residual =',residual)
