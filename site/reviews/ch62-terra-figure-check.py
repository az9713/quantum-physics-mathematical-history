import json, math, hashlib
from pathlib import Path
p=Path('book/research'); d=json.loads((p/'ch62-figure-data.json').read_text())
assert hashlib.sha256((p/'ch62-asymptotic-freedom.svg').read_bytes()).hexdigest()==d['svg_sha256']
for r in d['beta0_rows']: assert abs(r['beta0']-(11-2*r['n_f']/3))<1e-12
for r in d['running_values']:
 q=float(r['Q_over_mu0']); expected=.18/(1+(23/3)*.18/(2*math.pi)*math.log(q))
 assert abs(float(r['alpha_s'])-expected)<1e-14
print('PASS: source figure hash; 19 beta coefficients; 7 running values')
