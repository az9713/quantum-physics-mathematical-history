import json,math,hashlib
from pathlib import Path
p=Path('book/research');d=json.loads((p/'ch67-figure-data.json').read_text());z=.5
for row in d['samples']:
 t=row['theta_rad'];v=(1+z)/z*((1+z)-math.sqrt(z*z+1+2*z*math.cos(t)));w=1-math.cos(t)
 assert abs(v-row['lo_v_over_chi'])<1e-12 and abs(w-row['cosine_v_over_chi'])<1e-12
print('PASS',len(d['samples']),'paired samples; SVG SHA-256',hashlib.sha256((p/'ch67-vacuum-potential.svg').read_bytes()).hexdigest())
