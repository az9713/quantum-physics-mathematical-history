import sympy as s
a,b,m,g=s.symbols('a b m g', nonzero=True)
Tss=32*(m**4+m**2*a+a*b);Tuu=32*(m**4-m**2*b+a*b);Tsu=16*m**2*(2*m**2+a-b)
left=g**4/s.Integer(16)*(Tss/a**2+Tuu/b**2-2*Tsu/(a*b))
right=2*g**4*(a/b+b/a+2*m**2*(1/a-1/b)+m**4*(1/a-1/b)**2)
d=s.factor(left-right);print('Compton trace recombination difference:',d,'SymPy',s.__version__);assert d==0
