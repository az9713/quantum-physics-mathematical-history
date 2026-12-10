# Independent direct dimension-four ghost-minus-one source primitive count.
import runpy,json,hashlib
from itertools import product
from pathlib import Path
m=runpy.run_path('book/research/ch61-antifield-basis-luna.py');jet=m['key_jet'];canon=m['canonical'];kernel=m['invariant_kernel'];blocks={}
for label,pairs in [('KW_W',[(jet('KW',(a,mu)),jet('W',(b,nu))) for a,b,mu,nu in product(range(3),range(3),range(4),range(4))]),('Kphi_phi',[(jet('Kphi',(i,)),jet('phi',(j,))) for i,j in product(range(4),repeat=2)]),('L_c',[(jet('L',(a,)),jet('c',(b,))) for a,b in product(range(3),repeat=2)])]:
 keys=sorted({canon(x)[0] for x in pairs});M,N=kernel(keys);blocks[label]={'raw_dimension':len(keys),'generator_rank':M.rank(),'invariant_dimension':len(N)}
print(blocks,flush=True);assert [blocks[n]['invariant_dimension'] for n in ('KW_W','Kphi_phi','L_c')]==[1,4,1]
x={'scope':'exact dimension four, ghost number minus one, one minimal source, no inverse parameters; three viable nonzero Lorentz/SU2 multidegrees','source_script_sha256':hashlib.sha256(Path('book/research/ch61-antifield-basis-luna.py').read_bytes()).hexdigest(),'blocks':blocks,'total_invariant_dimension':6,'no_cohomology_claim':True}
Path('book/reviews/ch61-terra-negative-source-basis-certificate.json').write_text(json.dumps(x,indent=2)+'\n',encoding='utf8')
print('PASS six source-containing ghost-minus-one primitive basis dimensions')
