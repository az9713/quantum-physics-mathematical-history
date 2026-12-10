"""Refresh stale delivery entries from actual chapter bytes and bounded reviews.

This reconciles work already written. It does not certify a whole original corpus.
"""
from pathlib import Path
import hashlib,json
from bs4 import BeautifulSoup
from review_hashes import binding as review_binding, matches as matches_review

B=Path(__file__).resolve().parents[1]
P=B/'research/contribution-obligations.json'
data=json.loads(P.read_text(encoding='utf-8'))
mapping={
 'C06-O01':('06-s01',['rings'], 'Original averaged inter-ring perpendicular coefficient, zero-centroid/centroid decomposition and collective stability matrix delivered and independently reviewed; this retains the averaged-ring model and distinct-radii assumptions rather than claiming exact atomic stability.'),
 'C06-O02':('06-s01',['molecule'], 'Unequal-charge stationary equations, coupled constrained Hessian, source numerical configuration and local relaxed-curvature test delivered and independently reviewed; no global molecular configuration classification or exact quantum molecule is inferred.'),
 'C09-O01':('24',['guidance','equivariance'], 'Many-particle guidance, conditional waves, equivariance, explicit pointer trajectories and original de Broglie/Bohm comparison are written and bounded reviewed. This does not establish a unique guidance theory, general double-solution existence or derivation of the equilibrium postulate.'),
 'C13-O01':('15',['parabolic','stark','intensities'], 'Full scalar Coulomb/Stark and leading intensity treatment delivered; repaired mathematics and technical history passed the separate exact-hash recheck. All-space Stark resonance theory, original errata causes and lifetime corpus remain outside that pass.'),
 'C13-O02':('15',['angular','rotor'], 'Complete circle/sphere distinction, spherical harmonics and rotor treatment delivered and bounded reviewed in the repaired chapter.'),
 'C13-O03':('20',['scalar'], 'Relativistic scalar and magnetic bridge delivered with bounded technical/source reviews; full scalar field theory and unrestricted potentials are not inferred.'),
 'C13-O04':('14',['spectral-theorem','evolution','representations'], 'Separable self-adjoint spectral representation, exact domains, Fourier unitarity and qualified representation equivalence delivered and bounded reviewed. Chapter17 separately treats transformation theory; unrestricted formal transforms remain excluded.'),
 'C13-O05':('16',['born','cross-section','channels','documents'], 'Selected finite-range stationary scattering, Born expansion with remainder, channel normalization and original probability reception delivered and bounded reviewed; a general wave-operator completeness theorem is not claimed.'),
 'C12-O02':('15',['vector-selection'], 'Required vector reduction and reduced-intensity components delivered, original BHJ crosswalk and repaired proof independently rechecked; this is not the entire BHJ publication corpus.'),
 'C12-O03':('14',['domains','normalization','documents'], 'Unbounded forms/domains, continuous normalization and original foundational comparison delivered and bounded reviewed; source-specific inspection limits remain in the chapter.'),
 'BOSE-O02':('07-s01',['turning','angular-exact','small-dipole'], 'Dipole-core separation, turning points, exact actions, Coulomb limit and controlled interior angular expansion delivered in reviewed companion CH07-S01; endpoint and fixed-core limitations retained.'),
 'BOSE-O03':('19',['bose','inverse'], 'Bose–Mukherjee line evidence and modern measurement/uncertainty reconstruction delivered and bounded reviewed; no unique molecular carrier identification inferred.'),
 'BOSE-O04':('20',['cover'], 'Original quaternion/algebra source comparison and corrected spin-cover construction delivered and bounded technically reviewed; literal source exceptional cases and normalization issues are exposed.'),
 'BOSE-O06':('20',['coulomb','zeeman'], 'Coupled radial/Sonine and weak magnetic doublet reconstruction delivered and bounded reviewed, including normalized source comparisons; no exact all-field solution inferred.'),
 'BOSE-O08':('25',['bose-report','trap'], 'Original thermoluminescence report and explicitly modern trap-release/inverse problem delivered and bounded reviewed; original issue collation and microscopic defect identification remain unclosed.')
}
records=[]
for item in data['items']:
 if item['id'] not in mapping: continue
 chapter,anchors,resolution=mapping[item['id']]
 path=f'chapters/ch{chapter}.html'; raw=(B/path).read_bytes()
 digest=hashlib.sha256(raw).hexdigest()
 reports=[]
 for p in (B/'reviews').glob(f'ch{chapter}-*.md'):
  if matches_review(B/path,p.read_text(encoding='utf-8')): reports.append(p.relative_to(B).as_posix())
 assert reports,(item['id'],'no current-hash review evidence')
 soup=BeautifulSoup(raw,'html.parser')
 actual=[]
 for anchor in anchors:
  if soup.find(id=anchor):actual.append(anchor)
  elif chapter=='24':continue # its section headings use adjacent rather than h2 IDs
  else: raise AssertionError((item['id'],anchor,'missing anchor'))
 item.setdefault('earlier_status',item['status'])
 item['status']='delivered with bounded current-chapter reviews; exact scope and remaining corpus limits below'
 item['current_delivery_reconciliation']={'path':path,'html_sha256':digest,'review_version_binding':review_binding(B/path),'anchors':actual,'hash_bearing_review_reports':reports,'resolution':resolution,'whole_original_corpus_closed':False,'reconciliation_review':'Root evidence reconciliation; independent ledger-level recheck requested separately'}
 records.append({'id':item['id'],**item['current_delivery_reconciliation']})
P.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
(B/'research/early-obligation-reconciliation.json').write_text(json.dumps({'scope':'Delivery reconciliation, not new scientific acceptance','records':records},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'reconciled':len(records),'unmapped_retained':len(data['items'])-len(records)}))
