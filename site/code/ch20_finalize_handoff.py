from pathlib import Path
import json,hashlib
B=Path('book');p=B/'research'/'ch20-ledger.json';j=json.loads(p.read_text(encoding='utf8'))
hashval=hashlib.sha256((B/'chapters'/'ch20.html').read_bytes()).hexdigest()
assert hashval=='ee43e13ace400e0b86852048d0f988e357691281bd1add6265cb4861094707e2'
j['status']='Repaired full author manuscript; bounded independent mathematical/source recheck passed on frozen hash. Separate historical review and overall acceptance pending.'
j['frozen_sha256']=hashval
for r in j['results']:r['review']='Bounded mathematics/source recheck passed; see reviews/ch20-mathematics.md for exact scope; separate historical review pending.'
j['independent_review']['mathematics']='Bounded pass in reviews/ch20-mathematics.md on ee43e13a; separately assigned reviewer review_ch15_recheck. Reviewer reports routing requested gpt-6.2-astra and does not independently attest runtime identity; root owns model-separation record.'
j['author_checks']['computation']='code/ch20-results.json: all assertions pass. Ten Coulomb states, both Landau charge signs and raising/lowering/block checks, correct required Sonine overlaps and distinct auxiliary integral, direct angular quadrature, plane-spinor covariant sums and finite Zeeman formula.'
j['author_checks']['presentation']='research/ch20-validation.json on ee43e13a:1440/390 document fits;1245MathJax containers;0 errors/failedimages/brokenlinks/duplicateIDs;6solutions open for print and restore state.'
j['author_checks']['visual_inspection']='Final figures and browser SVGs, desktop/mobile opening and Sonine, mobile figure left/right views inspected; revised print33pages and actual solutionpage30 viewed.'
j['author_checks']['review_status']='Author checks plus bounded independent mathematics/source pass; no overall acceptance claimed.'
p.write_text(json.dumps(j,indent=2,ensure_ascii=False),encoding='utf8')
print(hashval)
