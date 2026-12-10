from sympy import Matrix, symbols, I, simplify
ar,ai,br,bi = symbols('ar ai br bi', real=True)
a=ar+I*ai;b=br+I*bi
U=Matrix([[a,b],[-b.conjugate(),a.conjugate()]])
eps=Matrix([[0,1],[-1,0]])
assert all(simplify(x)==0 for x in eps*U.conjugate()-U*eps)
YL,Ychi,YR=-1/2,-1/2,-1
assert -YL-Ychi+YR==0
assert -YL+Ychi+YR==-1
print('SU(2) conjugate-doublet intertwiner and both U(1) charges: PASS')
