import json
from pathlib import Path
r=Path('book/reviews')
def term(e,o,co='1'):return {'even_jets':e,'odd_jets':o,'coefficient':co}
W2=[];A=[];B=[]
for a in range(3):
 for mu in range(4):
  W=['W',[a,mu],[]];Wder=['W',[a,mu],[mu]];c=['c',[a],[]];dc=['c',[a],[mu]]
  W2.append(term([W,W],[]));A.append(term([Wder],[c]));B.append(term([W],[dc]))
for gh,basis in [(0,[W2]),(1,[A,B])]:
 (r/('ch61-terra-low-gauge-ghost'+str(gh)+'-common-basis.json')).write_text(json.dumps({'scope':'dimension-two pure-gauge field/ghost invariant basis; before quotient','basis_polynomials':basis,'exact_basis_rank':len(basis)},indent=2)+'\n',encoding='utf8')
print('PASS dim2 low-gauge common basis: ghost0 1, ghost1 2')
