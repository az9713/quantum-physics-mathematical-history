import sympy as s
w,e,d,xi,u,dy=s.symbols('w E Delta xi u dy', real=True,nonzero=True);I=s.I; D=4*e**2-w**2
Y=(-2*e*dy+I*w*d*u/e)/D
Z=(I*w*d*dy+2*d**2*u)/(e*D)
X=(-xi*dy/e-2*xi*Y)/(-I*w)
checks=[-I*w*X+xi*dy/e+2*xi*Y, -I*w*Y-2*xi*X-2*d*Z+d*u/e, -I*w*Z+2*d*Y+d*dy/e]
for c in checks:
 z=s.factor(c).subs(xi**2,e**2-d**2).simplify();print('linear-equation residual:',z);assert z==0
