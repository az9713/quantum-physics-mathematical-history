import sympy as s
from sympy.physics.matrices import mgamma
ge=[mgamma(0)]+[s.I*mgamma(i) for i in range(1,4)]
g5=mgamma(5);I=s.eye(4)
p=s.symbols('p0:4',real=True);B,M=s.symbols('B M',real=True)
P=sum((p[i]*ge[i] for i in range(4)),s.zeros(4));D=s.I*P+M*I-s.I*B*ge[0]*g5
H=s.simplify(s.conjugate(D.T)*D)
H0=(sum(x*x for x in p)+M*M+B*B)*I
K=H-H0
assert s.simplify(K+2*p[0]*B*g5+2*s.I*M*B*ge[0]*g5)==s.zeros(4)
assert s.simplify(K*K-4*B*B*(p[0]**2+M*M)*I)==s.zeros(4)
assert s.simplify(s.trace(K))==0
print('all exact H and K² identities passed; trace multiplicities equal two')
