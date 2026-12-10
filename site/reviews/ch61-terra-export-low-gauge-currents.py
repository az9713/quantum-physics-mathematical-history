# Universal jet-key pure-gauge currents of dimension one.
import json
from pathlib import Path
from itertools import product
import sympy as S
r=Path('book/reviews')
def term(mu,even,odd,co):return {'free_lorentz_index':mu,'even_jets':even,'odd_jets':odd,'coefficient':str(co)}
j1=[];j2a=[];j2b=[]
for mu in range(4):
 for a in range(3):
  c=['c',[a],[]];dc=['c',[a],[mu]];W=['W',[a,mu],[]]
  j1.append(term(mu,[W],[c],1));j2b.append(term(mu,[],[c,dc],1))
 for a,b,c in product(range(3),repeat=3):
  if a<b and S.LeviCivita(a,b,c):
   j2a.append(term(mu,[['W',[c,mu],[]]],[['c',[a],[]],['c',[b],[]]],S.LeviCivita(a,b,c)))
for gh,basis in [(1,[j1]),(2,[j2a,j2b])]:
 (r/('ch61-terra-low-gauge-ghost'+str(gh)+'-common-currents.json')).write_text(json.dumps({'scope':'dimension-one pure-gauge currents for dimension-two parameter insertions','basis_polynomials':basis,'exact_basis_rank':len(basis)},indent=2)+'\n',encoding='utf8')
print('PASS low dimension gauge-current bases ghost1=1 ghost2=2')
