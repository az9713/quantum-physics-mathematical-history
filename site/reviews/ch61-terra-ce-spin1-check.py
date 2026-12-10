import sympy as S
E=S.LeviCivita
J=[S.Matrix(3,3,lambda b,c:-E(a,b,c)) for a in range(3)]
C=sum((j*j for j in J),S.zeros(3));I=S.eye(3)
K=S.Matrix.vstack(*[S.Matrix.hstack(*[sum((E(a,b,c)*J[b] for b in range(3)),S.zeros(3)) for c in range(3)]) for a in range(3)])
D=S.Matrix.hstack(*J);G=S.Matrix.vstack(*J);C3=S.diag(C,C,C)
assert K*K-K+C3==G*D
assert D*K==D
print('PASS SU2 adjoint K-square identity and divergence relation')
d0=G; d1=K-S.eye(9); d2=D
assert d1*d0==S.zeros(9,3) and d2*d1==S.zeros(3,9)
assert (d0.rank(),d1.rank(),d2.rank())==(3,6,3)
print('PASS adjoint CE complex: ranks d0,d1,d2 = 3,6,3; cohomology zero')
