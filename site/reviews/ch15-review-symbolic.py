"""Symbolic proof check after dividing out the common positive Laplace moment J0. Atomic units."""
from pathlib import Path
import sympy as S
n,z=S.symbols('n z',positive=True)
print('Sympy',S.__version__)
for r,l in [(1,1),(2,0),(2,1),(2,2)]:
    p=n-l-1;B=2*l+1;w=(n+r)/(n*r);k=2/n
    h=S.prod(n+j for j in range(-l,l+1))
    # J_i / J_0 from the negative log derivative and product rule
    D=[1]
    for i in range(3):
        D.append(S.factor(((p+B+1)/z-p/(z-k))*D[-1]-S.diff(D[-1],z)))
    d=[S.factor(S.sympify(x).subs(z,w)) for x in D]
    a,b={(1,1):(4,d[1]),(2,0):(S.Rational(1,24),d[3]),(2,1):(S.Rational(1,8),2*d[1]-d[2]),(2,2):(S.Rational(1,24),d[1])}[r,l]
    # strip ((n-r)/(n+r))^(2n) from all squared elements
    g=S.factor(k**(3+2*l)*h/(2*n)*a*b**2*w**(-2*B-2)*((n+r)/(n-r))**(2*l+2))
    target={(1,1):2**8*n**7/(n*n-1)**5,(2,0):2**15*n**9/3/(n*n-4)**6,(2,1):2**17*n**7*(n*n-1)/(n*n-4)**6,(2,2):2**19*n**9*(n*n-1)/3/(n*n-4)**7}[r,l]
    print(r,l,'moment combination',S.factor(b),'squared radial prefactor',g,'residual',S.factor(g-target))
    assert S.factor(g-target)==0
