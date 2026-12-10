import sympy as s
z,w,lam=s.symbols('z w lambda');K=1/(z-w)
def contract(a,b):return s.diff(K,z,a,w,b)
# U=:db c:, V=:b dc:.  Within the ordered four-field product, only the nested cross-contraction survives.
UU=contract(1,0)*contract(0,1)
VV=contract(0,1)*contract(1,0)
UV=contract(1,1)*contract(0,0)
VU=contract(0,0)*contract(1,1)
coeff=[s.simplify(x*(z-w)**4) for x in (UU,VV,UV,VU)];assert coeff==[-1,-1,-2,-2]
A=1-lam;B=-lam;half=s.expand(A*A*coeff[0]+B*B*coeff[1]+A*B*(coeff[2]+coeff[3]));assert s.expand(half+(6*lam**2-6*lam+1))==0
assert 2*half.subs(lam,2)==-26
assert -2*half.subs(lam,s.Rational(3,2))==11
print('UU, VV, UV, VU fourth-pole coefficients:',coeff)
print('fermionic bc c:',s.expand(2*half))
print('bc lambda=2:',2*half.subs(lam,2),'commuting beta-gamma lambda=3/2:',-2*half.subs(lam,s.Rational(3,2)))
print('SymPy',s.__version__)
