import sympy as sp
from itertools import product, permutations
s,t,m,F=sp.symbols('s t m F',nonzero=True,real=True);u=4*m*m-s-t
inv={(0,1):s/2-m*m,(2,3):s/2-m*m,(0,2):t/2-m*m,(1,3):t/2-m*m,(0,3):u/2-m*m,(1,2):u/2-m*m}
def dot(i,j):return inv[tuple(sorted((i,j)))]
def delta(a,b):return int(a==b)
for species in product(range(3),repeat=4):
 calc=0
 for P in permutations(range(4)):
  i,j,k,l=P
  calc+=-delta(species[i],species[k])*delta(species[j],species[l])*dot(k,l)/(2*F**2)
  calc+=-m**2*delta(species[i],species[j])*delta(species[k],species[l])/(8*F**2)
 a,b,c,d=species
 expected=(delta(a,b)*delta(c,d)*(s-m*m)+delta(a,c)*delta(b,d)*(t-m*m)+delta(a,d)*delta(b,c)*(u-m*m))/F**2
 assert sp.simplify(calc-expected)==0,(species,calc,expected)
print('all 81 Cartesian isospin assignments: 4-point vertex difference = 0')
print('sympy',sp.__version__)
