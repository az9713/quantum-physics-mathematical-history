import runpy,hashlib,json
from pathlib import Path
from itertools import product
p=Path('book/research/ch61-antifield-s-map-luna.py');m=runpy.run_path(str(p));checked=[]
for kind,items in [('W',product(range(3),range(4))),('phi',((i,) for i in range(4))),('c',((i,) for i in range(3))),('KW',product(range(3),range(4))),('Kphi',((i,) for i in range(4))),('L',((i,) for i in range(3)))]:
 for c in items:
  assert not m['sdensity'](m['sbase'](kind,c)),(kind,c)
  checked.append((kind,c))
out={'source_script_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'exact_generators_checked':len(checked),'generator_labels':checked,'scope':'self-consistency of observed component s implementation, not proof of all source cohomology or locality'}
Path('book/reviews/ch61-terra-source-nilpotency-certificate.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf8')
print('PASS s squared zero on',len(checked),'minimal component generators')
