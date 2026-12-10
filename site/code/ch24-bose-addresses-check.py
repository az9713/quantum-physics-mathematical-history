"""Symbolic checks of the modern collision and barrier examples."""
import sympy as s,json
m,M,v=s.symbols('m M v',positive=True)
vn=(m-M)*v/(m+M); V=2*m*v/(m+M)
assert s.simplify(m*vn+M*V-m*v)==0
assert s.simplify(m*vn**2+M*V**2-m*v**2)==0
fraction=s.simplify(M*V**2/(m*v**2))
assert s.simplify(fraction-4*m*M/(m+M)**2)==0
assert s.simplify(s.diff(M*V,M)-2*m*m*v/(m+M)**2)==0
assert s.simplify(s.diff(fraction,M)-4*m*(m-M)/(m+M)**3)==0
k,K,x=s.symbols('k K x',positive=True,real=True)
C,S=s.cosh(x),s.sinh(x)
transfer=s.Matrix([[C,k*S/K],[K*S/k,C]])
r,t=s.symbols('r t'); sol=s.solve(transfer*s.Matrix([1+r,s.I*(1-r)])-s.Matrix([t,s.I*t]),(r,t),dict=True)[0]
assert s.simplify(s.det(transfer)-1)==0
invmod=s.simplify(1/(sol[t]*s.conjugate(sol[t])))
expected=C**2+((K**2-k**2)/(2*k*K))**2*S**2
assert s.simplify(invmod-expected)==0
out={'momentum':str(s.factor(M*V)),'energy_fraction':str(fraction),'barrier_inverse_transmission':str(expected),'checks':'all passed'}
open('book/research/ch24-bose-addresses-math-results.json','w',encoding='utf8').write(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
