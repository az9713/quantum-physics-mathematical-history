import sympy as S
x=S.symbols('x',positive=True);v=1+2*x
def P(z):return -1/(2*z**2)+(1-2/x-2/x**2)*S.log(z)-(2/x+1/x**2)/z+z/x**2
A=(P(v)-P(1))/x
B=2*((1+x)/x**2*(2*(1+x)/(1+2*x)-S.log(1+2*x)/x)+S.log(1+2*x)/(2*x)-(1+3*x)/(1+2*x)**2)
print('difference =',S.simplify(A-B),'sympy',S.__version__)
assert S.simplify(A-B)==0
