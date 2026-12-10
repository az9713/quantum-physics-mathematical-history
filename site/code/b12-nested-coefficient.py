"""Check the selected B12.9 coefficient, setting m=1."""
import mpmath as mp
mp.mp.dps=40
def bubble(t):
    return -mp.quad(lambda x:mp.log1p(x*(1-x)*t),[0,1])/(16*mp.pi**2)
# d^4k/(2pi)^4 = k^3 dk/(8pi^2) = t dt/(16pi^2)
coefficient=mp.quad(lambda t:-t*bubble(t)/(16*mp.pi**2*(1+t)**5),[0,1,10,mp.inf])
print('m=1, dimensionless coefficient of p^2:',mp.nstr(coefficient,20))
assert coefficient > 0
