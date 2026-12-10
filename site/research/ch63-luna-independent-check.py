"""Independent deterministic checks of C63 coefficient and scale algebra."""
from math import isclose, log

def beta_from_politzer(c1, c2):
    A = (13*c1 - 8*c2)/3
    B = 3*c1/2
    return -(2*B + A)

for nc, nf in ((2, 1), (3, 3), (3, 6), (5, 10)):
    c1, c2 = nc/2, nf/4
    b0 = (22*c1 - 8*c2)/3
    expected = (11*nc - 2*nf)/3
    assert isclose(b0, expected, rel_tol=0, abs_tol=1e-14)
    assert isclose(beta_from_politzer(c1,c2), -b0, rel_tol=0, abs_tol=1e-14)
print('Politzer c1,c2 translation and beta coefficient: PASS')

# Three-vector equation (6) is explicitly in the no-fermion case, c2=0.
for c1 in (0.5, 1.5, 2.5):
    A_pure = 13*c1/3
    three_vector = 17*c1/3 - 3*A_pure
    assert isclose(three_vector, -22*c1/3, rel_tol=0, abs_tol=1e-14)
print('Pure-gauge three-vector cross-check: PASS')

# The integrated one-loop trajectory has constant Lambda and obeys its ODE.
b0, alpha0, mu0 = 9.0, 0.12, 10.0
Lambda = mu0 * __import__('math').exp(-2*__import__('math').pi/(b0*alpha0))
def alpha(mu): return 2*__import__('math').pi/(b0*log(mu/Lambda))
for mu in (20.0, 100.0, 1.0e4):
    eps = 1e-5
    derivative = (alpha(mu*__import__('math').exp(eps))-alpha(mu*__import__('math').exp(-eps)))/(2*eps)
    assert isclose(derivative, -b0*alpha(mu)**2/(2*__import__('math').pi), rel_tol=1e-8)
    assert isclose(log(mu)-2*__import__('math').pi/(b0*alpha(mu)), log(Lambda), rel_tol=0, abs_tol=1e-12)
print('Integrated one-loop flow and invariant scale: PASS')

# Scheme shift and leading threshold matching retain their stated dimensions.
b0, c = 9.0, 0.37
expected_shift = 2*__import__('math').pi*c/b0
for a in (1e-4, 1e-5):
    aprime = a + c*a*a
    measured_shift = -(2*__import__('math').pi/b0)*(1/aprime - 1/a)
    assert abs(measured_shift-expected_shift) < (2*__import__('math').pi/b0)*c*c*a + 1e-12
bL,bH,m,LH=25/3,23/3,4.2,0.31
LL=(m**(bL-bH)*LH**bH)**(1/bL)
assert isclose(bL*log(m/LL), bH*log(m/LH), rel_tol=0, abs_tol=1e-13)
print('Scheme-scale relation and leading threshold matching: PASS')

# Independent figure samples at the stated range and flavor counts.
for nf in (3,5,8):
    b0=(33-2*nf)/3
    lo=2*__import__('math').pi/(b0*log(10))
    hi=2*__import__('math').pi/(b0*log(100000))
    assert lo>hi>0
    print(f'figure n_f={nf}, b0={b0:.12g}, alpha(10)={lo:.12g}, alpha(100000)={hi:.12g}')
