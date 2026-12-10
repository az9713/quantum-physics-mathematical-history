import sympy as s
m,F,q,z=s.symbols('m F q z',positive=True,real=True);S=4*(m*m+q*q);T=-2*q*q*(1-z);U=-2*q*q*(1+z)
a=lambda x:(x-m*m)/F**2
T0=s.expand(3*a(S)+a(T)+a(U));T1=s.expand(a(T)-a(U));T2=s.expand(a(T)+a(U))
pw=lambda amp,l:s.simplify(s.integrate(s.legendre(l,z)*amp,(z,-1,1))/(64*s.pi))
assert s.simplify(T0-(2*S-m*m)/F**2)==0
assert s.simplify(T2-(2*m*m-S)/F**2)==0
assert s.simplify(pw(T0,0).subs(q,0)-7*m*m/(32*s.pi*F**2))==0
assert s.simplify(pw(T2,0).subs(q,0)+m*m/(16*s.pi*F**2))==0
assert s.simplify(pw(T1,1)-q*q/(24*s.pi*F**2))==0
print('all three isospin eigenvalues and S/P threshold integrals: exact differences 0')
print('SymPy',s.__version__)

