"""Formal differential identities on a smooth one-dimensional coordinate.
Each identity for a single derivative extends by summing coordinates as in C24."""
from pathlib import Path
import sympy as s
from sympy import I
x,t,h,m,c,q,a,k=s.symbols('x t h m c q a k',real=True,nonzero=True)
R,S,A,F=(s.Function(name,real=True)(x,t) for name in ['R','S','A','F'])
z=R*s.exp(I*S/h)
K=lambda f:I*h*f.diff(t)-q*F*f
P=lambda f:-I*h*f.diff(x)-q*A*f
# All phase, amplitude and potential jets are real here.
bar=lambda expr:expr.xreplace({I:-I})
tests=[]
def check(label,diff):
    residual=s.simplify(s.expand(diff.doit()))
    assert residual==0,(label,residual)
    tests.append(label)
for op,coord,sign in [(K,t,1),(P,x,-1)]:
    f=op(op(z))
    check(str(coord)+' ordered square',bar(z)*f-bar(f)*z-sign*I*h*s.diff(bar(z)*op(z)+bar(op(z))*z,coord))
    g=op(z)
    check(str(coord)+' bilinear current',bar(z)*g+bar(g)*z-2*R**2*((-S.diff(t)-q*F) if coord==t else (S.diff(x)-q*A)))
H=P(P(z))/(2*m)+F*z-I*h*z.diff(t)
e=s.expand(H*s.exp(-I*S/h))
check('polar real',(e+bar(e))/2-(R*(S.diff(t)+(S.diff(x)-q*A)**2/(2*m)+F)-h**2*R.diff(x,2)/(2*m)))
check('polar imaginary',I*R/h*(e-bar(e))-s.diff(R**2,t)-s.diff(R**2*(S.diff(x)-q*A)/m,x))
f=s.Function('f')
check('Bohm II(1)',I*h*s.diff(f(x+a*k*t),t)-I*h*a*k*s.diff(f(x+a*k*t),x))
check('Bohm II(2) printed',I*h*s.diff(f(x+a*k*t/h**2),t)-I*a*k/h*s.diff(f(x+a*k*t/h**2),x))
g=f(x-a*k*t/h**2)
check('Bohm II(5) nonzero residual',I*h*g.diff(t)-I*a*k/h*g.diff(x)+2*I*a*k/h*g.diff(x))
w=s.Symbol('w',positive=True)
ground=s.exp(-m*w*x*x/(2*h))
for n,v in enumerate([ground,x*ground]):
    check('mode '+str(n),-h*h*v.diff(x,2)/(2*m)+m*w*w*x*x*v/2-(n+s.Rational(1,2))*h*w*v)
out=f'SymPy {s.__version__}\n'+'\n'.join(tests)
print(out)
Path(__file__).with_suffix('.txt').write_text(out,encoding='utf8')
