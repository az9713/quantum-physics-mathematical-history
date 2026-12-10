"""Independent symbolic check of a rank-two Schwinger matrix example."""
import sympy as s
a,b,c=s.symbols('a b c',positive=True)
B=s.Matrix([[1,0],[0,1],[1,1]])
A=B.T*s.diag(a,b,c)*B
det=s.expand(A.det())
assert s.simplify(det-(a*b+a*c+b*c))==0
print('B=', B.tolist())
print('det(B.T diag(a,b,c) B)=',det)
