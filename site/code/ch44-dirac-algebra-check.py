import sympy as sp
D,w,wp=sp.symbols('D w wp'); d=w-wp
f=D*(D-d)
a=sp.factor(f/(D-w) - (D+wp+w*wp/(D-w)))
b=sp.factor(f/(D+wp) - (D-w+w*wp/(D+wp)))
print('Dirac inelastic polynomial divisions',a,b,'sympy',sp.__version__)
assert a==0 and b==0
