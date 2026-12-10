import sympy as s
x,d,a=s.symbols('x d a',nonzero=True); E=s.sqrt(x*x+d*d)
S=2*E+a*a*d*d/E**3; C=1-2*a*a*d*d/E**4
F=s.series((1+C)/(2*S),a,0,3).removeO().expand()
print(F)
print(s.simplify(F-(1/(2*E)-3*a*a*d*d/(4*E**5))))
