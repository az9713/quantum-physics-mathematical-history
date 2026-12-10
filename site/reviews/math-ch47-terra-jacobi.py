import sympy as s
t=s.symbols('t',real=True);h=s.Rational(1,2)
for spin,mag,k in [(h,h,0),(h,-h,1),(s.Integer(1),s.Integer(0),1),(s.Rational(3,2),s.Rational(1,2),0)]:
 a=abs(mag+spin);b=abs(mag-spin);f=(1-t)**(a/2)*(1+t)**(b/2)*s.jacobi(k,a,b,t);j=k+(a+b)/2;lam=j*(j+1)-spin**2
 d=s.simplify(-s.diff((1-t*t)*s.diff(f,t),t)+(mag+spin*t)**2/(1-t*t)*f-lam*f)
 print('s,m,k',spin,mag,k,'j',j,'residual',d)

