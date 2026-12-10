import sympy as S
s,t,e,z=S.symbols('s t e z', real=True); u=-s-t; d=4-2*e
ct=t*(d*t+2*s)/(4*(d-1)); cu=u*(d*u+2*s)/(4*(d-1))
pole=S.factor((s*s/2+ct.subs(e,0)+cu.subs(e,0))-(s*s+t*t+u*u)/3); assert pole==0
finite=S.factor(2*(s*s/2+ct.subs(e,0)+cu.subs(e,0))+S.diff(ct+cu,e).subs(e,0)-S.Rational(5,9)*s*s-S.Rational(13,18)*(t*t+u*u));assert finite==0
assert S.simplify(-8*S.Rational(1,24)*s*s-4*S.Rational(1,12)*(t*t+u*u)+(s*s+t*t+u*u)/3)==0
assert S.simplify(-8*S.Rational(1,12)*s*s-4*S.Rational(1,6)*(t*t+u*u)+2*(s*s+t*t+u*u)/3)==0
# Coefficients of -log(-s-i0) in isospin amplitudes.
cs=3*s*s/2+s*(s-u)/6+s*(s-t)/6
c1=s*(s-u)/6-s*(s-t)/6
c2=s*(s-u)/6+s*(s-t)/6
sub={t:-s*(1-z)/2}
assert S.simplify(cs-2*s*s)==0
assert S.simplify(c1.subs(sub)-s*s*z/6)==0
assert S.simplify(c2.subs(sub)-s*s/2)==0
print('PASS: three-channel pole, dimensional finite term, counterterm, scale cancellation, isospin cut')
