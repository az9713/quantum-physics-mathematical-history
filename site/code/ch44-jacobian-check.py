import sympy as s
p=s.symbols('p1:4',real=True); n=s.symbols('n1:4',real=True); c,E=s.symbols('c E',positive=True)
M=s.eye(3)-c/E*s.Matrix(n)*s.Matrix(p).T
expected=1-c*sum(a*b for a,b in zip(n,p))/E
assert s.simplify(M.det()-expected)==0
print('matrix determinant lemma for both source Jacobians: exact difference 0')
print('SymPy',s.__version__)
