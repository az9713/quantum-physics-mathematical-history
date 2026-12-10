import sympy as s
v,u=s.symbols('v u',positive=True,real=True)
# Twice the scattered-energy intensity divided by r_e^2, times v^4.
modern=s.expand(v**4*(v**-1)*(v**-2)*(v**-1+v-1+u*u))
original=(1+u*u)*v+(v-1)**2
print('Nature Eq.1 polynomial difference:',s.factor(modern-original),'SymPy',s.__version__)
assert s.factor(modern-original)==0
