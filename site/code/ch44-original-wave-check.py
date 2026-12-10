import sympy as s
x,u=s.symbols('x u',real=True); y=1/(1+x*(1-u)); E=1+x-x*y
j=s.factor(1-x*(u-y)/E)
assert s.simplify(j-1/(y*E))==0
z=s.symbols('z',real=True)
source=y**3*(1-z+(1-y)**2/(2*y))
polar=y**3*(y+1/y-2*z)/2
assert s.simplify(source-polar)==0
avg=s.simplify(polar.subs(z,(1-u**2)/2)/y)
expect=y**2*(y+1/y-(1-u**2))/2
assert s.simplify(avg-expect)==0
print('original Jacobian vs energy-shell derivative: 0')
print('polarized intensity identity: 0')
print('polarization average / photon-energy ratio: 0')
print('SymPy',s.__version__)
