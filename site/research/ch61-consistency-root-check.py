"""Exact graded Jacobi tests with a deliberately non-master even action."""
from pathlib import Path
import json
import sympy as S
p=Path(__file__).with_name('ch61-canonical-root-check.py')
ns={}
exec(compile(p.read_text(encoding='utf-8').split('checks=0')[0],str(p),'exec'),ns)
globals().update({k:v for k,v in ns.items() if k not in ('__name__','__file__','p')})
G=plus(times(times(X,X),B),times(PC,PU),times(K,C),times(times(X,U),PB),times(times(K,U),PC))
D={m:S.expand(a/2) for m,a in bracket(G,G).items()}
assert D, 'Use a broken action so that the consistency test is nontrivial.'
assert not bracket(G,D)
count=0
for F in coords:
 left=bracket(G,bracket(G,F))
 right=bracket(D,F)
 assert not plus(left,neg(right));count+=1
# A known local deformation has nonzero first breaking and is removed exactly.
Q=plus(times(K,C),neg(times(PU,B)))
V=times(X,X)
h=S.symbols('h')
deformed=plus(Q,{m:h*a for m,a in V.items()})
defect={m:S.expand(a/2) for m,a in bracket(deformed,deformed).items()}
delta=bracket(Q,V)
assert defect=={m:h*a for m,a in delta.items()}
assert not bracket(Q,delta)
restored=plus(deformed,neg({m:h*a for m,a in V.items()}))
assert not bracket(restored,restored)
out={'nonmaster_consistency':'PASS','Hamiltonian_square_tests':count,
     'nonzero_first_breaking_consistency_and_removal':'PASS',
     'scope':'finite even/odd canonical algebra; analytic QAP not tested',
     'new_independent_model_review':False}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print(json.dumps(out))
