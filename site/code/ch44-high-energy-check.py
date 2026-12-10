import sympy as s
x=s.symbols('x',positive=True);v=1+2*x
P=lambda z:-1/(2*z*z)+(1-2/x-2/x**2)*s.log(z)-(2/x+1/x**2)/z+z/x**2
rhs=(1-2/x-2/x**2)*s.log(v)+2*(x**3+9*x**2+8*x+2)/(x*(2*x+1)**2)
diff=s.simplify(P(v)-P(1)-rhs);print('high-energy exact decomposition difference:',diff,'SymPy',s.__version__);assert diff==0
