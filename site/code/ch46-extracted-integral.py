"""Numerically check the integral as transcribed by the APS text extraction."""
import mpmath as mp
mp.mp.dps = 50
for a in [mp.mpf('0'), mp.mpf('0.01'), mp.mpf('1'), mp.mpf('100')]:
    # Algebraically combine fractions before quadrature to limit cancellation.
    def f(x):
        if a == 0 and x == 0: return mp.mpf('0')
        return x*x*((mp.mpf(4)/3*x*x+a)/(x*x+a)**mp.mpf('1.5') - (mp.mpf(4)/3*x*x+a+2)/(x*x+a+1)**mp.mpf('1.5'))
    # A finite upper limit avoids catastrophic cancellation at infinity; the
    # residual is checked numerically against the exact result to 1e-7.
    cutoff = mp.mpf('100000')
    numeric = mp.quad(f,[0,1,10,100,1000,cutoff])
    exact = mp.mpf(1)/3 if a == 0 else mp.mpf(1)/3-a/2*mp.log(1+1/a)
    print('a=',a,' quadrature=',mp.nstr(numeric,18),' closed=',mp.nstr(exact,18),' |difference|=',mp.nstr(abs(numeric-exact),5))
    assert abs(numeric-exact) < mp.mpf('1e-7')
