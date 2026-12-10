from scipy.integrate import quad
from scipy.optimize import brentq
from math import sqrt,pi
mu=1.;M=0.;g=5.;cut=20.
def density(q):
 w=sqrt(q*q+mu*mu);return q*q/(4*pi*pi*w*(w-M)**2)
def h(t): return quad(lambda q:density(q)*t/(sqrt(q*q+mu*mu)-M+t),0,cut,epsabs=1e-11)[0]
def dh(t): return quad(lambda q:density(q)*(sqrt(q*q+mu*mu)-M)/(sqrt(q*q+mu*mu)-M+t)**2,0,cut,epsabs=1e-11)[0]
t=brentq(lambda t:g*g*h(t)-1,.001,1e5,xtol=1e-11)
slope=-g*g*t*dh(t)
print(f'mu={mu:g}, M={M:g}, g_R={g:g}, cutoff={cut:g}')
print(f't*={t:.9f}  g_R^2 H(t*)={g*g*h(t):.12f}  inverse_residue_slope={slope:.9f}')
assert slope<0 and abs(g*g*h(t)-1)<1e-10
