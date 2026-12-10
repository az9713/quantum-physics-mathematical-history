import sympy as s,json
from pathlib import Path
th,ph=s.symbols('theta phi',real=True,positive=True)
f=s.sqrt(s.sin(th))*s.exp(s.I*ph/2)
L2= -s.diff(s.sin(th)*s.diff(f,th),th)/s.sin(th)-s.diff(f,ph,2)/s.sin(th)**2
Lm=s.exp(-s.I*ph)*(-s.diff(f,th)+s.I*s.cot(th)*s.diff(f,ph))
assert s.simplify(s.expand_trig(L2/f-s.Rational(3,4)))==0
assert s.simplify(s.expand_trig(Lm+s.cos(th)/s.sqrt(s.sin(th))*s.exp(-s.I*ph/2)))==0
out={'L2_eigenvalue':'3/4','Lminus':'-cos(theta)/sqrt(sin(theta))*exp(-i phi/2)','domain':'0<theta<pi, with an antiperiodic azimuthal branch','pole_behavior':'input bounded; output unbounded but square integrable with spherical measure','sympy':s.__version__}
Path('book/research/ch43-pauli1939-example-check.json').write_text(json.dumps(out,indent=2),encoding='utf-8');print(json.dumps(out,indent=2))
