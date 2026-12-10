"""Reconcile independently reviewed additions with exact current manuscript bytes."""
from pathlib import Path
import hashlib,json
from review_hashes import matches as matches_review

B=Path(__file__).resolve().parents[1]
def read(path):return json.loads(path.read_text(encoding='utf-8'))
def save(path,data):path.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def verified(path,reports):
    digest=sha(B/path)
    for report in reports:
        assert matches_review(B/path,(B/report).read_text(encoding='utf-8')),(path,report,'current or exact navigation-stripped review hash absent')
    return digest

p=B/'production/reviewed-companions.json';data=read(p)
for item in data['companions']:
    item['html_sha256']=verified(item['path'],item['review_reports'])
if not any(x['id']=='CH57-S01' for x in data['companions']):
    path='chapters/ch57-s01.html';reports=['reviews/ch57-s01-mathematics.md']
    data['companions'].append({'id':'CH57-S01','title':'Complete first-order flavor mass operators on the singlet, octet and decuplet','path':path,'html_sha256':verified(path,reports),'review_reports':reports,'status':'bounded independent mathematics and inspected-source PASS; target representations 1,8,10 and stated first-order assumptions only','complete_scientist_corpus':False})
if not any(x['id']=='CH67-S01' for x in data['companions']):
    path='chapters/ch67-s01.html';reports=['reviews/ch67-s01-mathematics.md']
    data['companions'].append({'id':'CH67-S01','title':'Chern–Simons periods, SU(3) lifting and local heat coefficients','path':path,'html_sha256':verified(path,reports),'review_reports':reports,'status':'bounded independent mathematics/source/reader PASS under explicitly named degree, Sard, relative smoothing, ODE and local heat-parametrix inputs','complete_scientist_corpus':False})
for cid,title,path,reports in [
 ('CH06-S01','Bohr\u2019s inter-ring stability and asymmetric molecular configurations','chapters/ch06-s01.html',['reviews/ch06-s01-mathematics-luna.md']),
 ('CH54-S02','Helium-3 pairing, collective modes and spectral weights','chapters/ch54-s02.html',['reviews/ch54-s02-mathematics.md','reviews/ch54-s02-history.md']),
 ('CH65-S01','The massless pion loop and renormalized low-energy amplitude','chapters/ch65-s01.html',['reviews/ch65-s01-mathematics.md']),
 ('CH15-S01','Bose\u2019s momentum-space hydrogen equation and its domain','chapters/ch15-s01.html',['reviews/ch15-s01-mathematics-luna.md']),
 ('CH65-S02','The massive pion loop and physical low-energy parameters','chapters/ch65-s02.html',['reviews/ch65-s02-luna-integration.md']),
 ('CH70-S01','Critical open-string BRST cohomology and the no-ghost theorem','chapters/ch70-s01.html',['reviews/ch70-s01-mathematics-terra.md'])
]:
    if not any(x['id']==cid for x in data['companions']):
        data['companions'].append({'id':cid,'title':title,'path':path,'html_sha256':verified(path,reports),'review_reports':reports,'status':'bounded independently reviewed mathematical/source/reader checkpoint; explicit model, source and approximation limits retained','complete_scientist_corpus':False})
data['companions'].sort(key=lambda item:item['id']);save(p,data)

foundations=[
 ('B02','Counting, entropy and controlled limits','bridges/b02.html',['reviews/b02-terra-mathematics.md','reviews/b02-mathematics.md'],'finite counting/entropy/concentration; interacting and continuum limits excluded'),
 ('B03','Self-adjoint operators and Stone evolution','bridges/b03.html',['reviews/b03-mathematics.md'],'selected unbounded spectral and Stone/domain results; bounded unitary spectral theorem is explicit baseline'),
 ('B04','Fourier analysis and free propagation','bridges/b04.html',['reviews/b04-mathematics-terra.md','reviews/b04-mathematics.md'],'Schwartz/L2/distribution and free-model proofs; general scattering and distribution products excluded'),
 ('B06','Composite states and positive maps','bridges/b06.html',['reviews/b06-terra-mathematics.md','reviews/b06-luna-proof-sources.md'],'finite-dimensional core and separable trace-class marginal only'),
 ('B11','CPT and spin–statistics','bridges/b11.html',['reviews/b11-mathematics.md'],'stated finite-multiplet functional and field-first spectral-support results under explicit domain, covariance and regularity hypotheses'),
 ('B12','Regulators and subtraction','bridges/b12.html',['reviews/b12-forest-reader-luna.md'],'massive scalar fixed-order forest convergence under the stated complete-boundary inside-first convention; general QAP, gauge extension and identification with other historical subtraction prescriptions remain open')
]
fp=B/'production/reviewed-foundations.json'
prior={x['id']:x for x in read(fp)['foundations']} if fp.exists() else {}
entries=[]
for cid,title,path,reports,scope in foundations:
    digest=sha(B/path)
    if all(digest in (B/report).read_text(encoding='utf-8').casefold() for report in reports):
        entries.append({'id':cid,'title':title,'path':path,'html_sha256':digest,'review_reports':reports,'scope':scope})
    else:
        assert cid in prior,(cid,'no reviewed predecessor to retain')
        entry=dict(prior[cid]);entry.update(live_html_sha256=digest,current_successor_state='independent reader/transcription review pending; stored html_sha256 identifies the reviewed predecessor, not current bytes')
        entries.append(entry)
save(fp,{'scope':'Bounded reviewed checkpoints; live successors pending review are explicitly distinguished','foundations':entries})
fpdata=read(fp)
for entry in fpdata['foundations']:
    if entry['id']=='B12':
        entry['proof_volume']={'path':'bridges/b12-forest-proof.html','html_sha256':verified('bridges/b12-forest-proof.html',['reviews/b12-forest-typeset-luna.md']),'review_reports':['reviews/b12-forest-reader-luna.md','reviews/b12-forest-typeset-luna.md'],'status':'bounded full stated scalar proof and exact typeset transcription/reader PASS; historical prescription equivalence and general QAP/gauge extension excluded'}
        entry['worked_example']={'path':'bridges/b12-double-bubble.html','html_sha256':verified('bridges/b12-double-bubble.html',['reviews/b12-double-bubble-terra-review.md']),'review_reports':['reviews/b12-double-bubble-terra-review.md','reviews/b12-double-bubble-luna.md'],'status':'two-model bounded proof/source PASS with final mobile keyboard/print and status-only successor transfer'}
save(fp,fpdata)
for name,reports in [('b02',['reviews/b02-terra-mathematics.md','reviews/b02-mathematics.md']),('b04',['reviews/b04-mathematics-terra.md','reviews/b04-mathematics.md'])]:
    p=B/f'research/{name}-proof-ledger.json';data=read(p)
    data.update(html_sha256=verified(f'bridges/{name}.html',reports),status='both independent Terra/Luna proof and scope reviews PASS; editorial successor transferred; author reader/print results bind current bytes',review_reports=reports)
    save(p,data)

p=B/'production/reviewed-lives.json';data=read(p)
for slug in ['higgs','mills','englert','brout','wu','weinberg','salam','gell_mann','zweig','goldstone','gross','wilczek','nambu','politzer','minkowski','grossmann','schwarzschild']:
    if not any(x['id']==slug for x in data['portraits']):
        report={'gell_mann':'reviews/life-gell-mann-luna.md','zweig':'reviews/life-zweig-luna.md'}.get(slug,f'reviews/life-{slug}-history.md');path=f'lives/{slug}.html'
        data['portraits'].append({'id':slug,'path':path,'html_sha256':verified(path,[report]),'status':'bounded independently reviewed full portrait; exact source and access limits explicit','current_hash_mentioned_in_reports':[report]})
for item in data['portraits']:
    item['html_sha256']=sha(B/item['path'])
    if item['id'] in {'planck','einstein','rutherford','bohr'}:
        assert item['html_sha256'] in (B/'reviews/life-legacy-bindings-terra.md').read_text(encoding='utf-8').casefold()
        item['status']='fresh current-claim bounded historical/source PASS, based on complete current prose/source/relationship crosswalk; no absent predecessor byte equality or new rendered-check claim'
        item['current_version_binding']='reviews/life-legacy-bindings-terra.md'
        item['current_hash_mentioned_in_reports']=['reviews/life-legacy-bindings-terra.md']
    elif item['id']=='bose':
        report='reviews/life-bose-terra-current-history.md'
        assert item['html_sha256'] in (B/report).read_text(encoding='utf-8').casefold()
        item['status']='fresh current-claim bounded historical/source PASS; complete prose, relationships and reference crosswalk reviewed with explicit source limits'
        item['current_version_binding']=report
        item['current_hash_mentioned_in_reports']=[report]
    elif item['id']=='de_broglie':
        item['status']='bounded historical pass transferred by independently verified footer-only byte delta; malformed earlier successor hash corrected explicitly'
        item['current_version_binding']='reviews/life-legacy-bindings-terra.md'
save(p,data)

p=B/'research/document-images.json';data=read(p)
for image in data['images']:
    if image['id']=='planck-bredig-1933-letter':
        image['independent_review']='bounded image/caption/transcription PASS in reviews/life-planck-history.md and fresh current-claim review in reviews/life-legacy-bindings-terra.md; U.S.-only repository rights label retained'
save(p,data)
p=B/'research/life-planck-images.json';data=read(p)
if 'historical_status' not in data:data['historical_status']=data['status']
data['status']='earlier unembedded image-lead list; later Bredig inclusion and review recorded separately'
data['current_embedded_document_manifest']='research/document-images.json'
data['current_review']='reviews/life-legacy-bindings-terra.md; the three unembedded image leads retain their original access/rights limits'
save(p,data)

p=B/'research/ch62-s02-proof-ledger.json';data=read(p)
data['status']='both independent Terra/Luna proof/source PASS at current f2a034bc; final accessibility/status-only successor transferred; reader and print checks bind current bytes'
save(p,data)

p=B/'production/required-proof-followups.json';data=read(p)
updates={
'C45-S01':{'status':'full stated finite-dimensional classification proof independently reviewed; status-only d8a successor transferred; separate B11 theorem reviewed under its stated functional axioms'},
'C46':{'status':'selected original-model mathematics/history reviewed at current c39; source discrepancy and refused reader gates remain'},
'C50':{'status':'finite CG/helicity gamma-cascade forward model and M3 finite-event/qualified-ratio bounds independently reviewed at55927ece; actual detector calibration and historical inversion remain unknown'},
'C51':{'status':'original Lee AppendixII selected vertex proof independently reviewed at current1eae; exact source and channel hypotheses explicit'},
'C55':{'status':'finite-cutoff self-consistent gap, finite-Q response and small-coupling pole proofs independently reviewed at3160; original unregulated equivalence, broader model and reader gates remain open'},
'C57':{'owner':'author_ch45_luna','reviewer':'math_ch39_ch40_terra','status':'C57-S01 full first-order completeness on target representations1,8,10 independently reviewed atd3f3; arbitrary other target representations not claimed','required':'Full singlet/octet/decuplet first-order strong and stated electromagnetic flavor-operator proof supplied in C57-S01; retain precise truncation and source limits.'},
'C61':{'status':'multi-leg connected-tree xi=1 and classical ST/BV/direct nilpotency integrated and independently reviewed; scalar-to-gauge convergence reduction, general QAP/full stability/anomaly remain open'},
'B12':{'status':'full stated massive scalar forest induction independently reviewed; properly typeset 41-page reader companion under final transcription review; scalar coupling/local-source insertion theorem reviewed separately; general QAP/gauge extension open'},
'C54-S01':{'status':'dirty-superconductor theorem reviewed; separate CH54-S02 helium3 stated-model proof now independently reviewed; full original microscopic helium3 program remains open'},
'C65':{'status':'main and massless pion-loop companion independently reviewed; massive pion-loop extension under independent review; original-source corpus remains open'},
'C62-S01':{'status':'full stated fundamental-scalar/vectorlike-fundamental one-loop flow independently reviewed atb563 including invariant uniqueness; original scalar normalization and wider program limits explicit'},
'C63':{'status':'main proof-pointer transfer reviewed at839b; general vectorlike SU(N) determinant theorem independently reviewed in C62-S02; individual historical graphs remain open'}
}
for item in data['items']:
    item.update(updates.get(item['chapter'],{}))
save(p,data)

p=B/'production/continuous-work-queue.json';data=read(p)
jobs={
'author_ch39_luna':['C61 xi=1 gauge-graph reduction to proved massive scalar forest estimates','Retain reviewed C50 gamma/M3 and C51/tree repairs'],
'author_ch40_luna':['C01-S01 remaining1912 electrodynamic/1916 phase-space/1917 boundary proofs','C01-S02 historical review and retained Planck corpus'],
'author_ch43_terra':['C06-S01 original Bohr inter-ring stability and asymmetric molecular configurations','Retain C53 spectral-measure/B11 and C43/C55/C60 repairs'],
'author_ch44_terra':['B12 final typeset proof transfer and general insertion/QAP review','Retain C44/C46/C65/C70 repairs'],
'author_ch45_luna':['C70-S01 no-ghost/BRST companion author','C67/C57/C62/C72 retained repairs'],
'author_ch48_terra':['Politzer and supporting-relativity independent life reviews','Early-obligation reconciliation audit','Retain reviewed C54-S02 and Bose/Nambu/source repairs'],
'history_ch36_luna':['Minkowski/Grossmann/Schwarzschild named-support life portraits','Retain Politzer and other life/source repairs','C54/C63/C68/Yang retained repairs'],
'history_s02_luna':['B12 final typeset forest proof independent transfer','General local-polynomial insertion and field-variation QAP proof','C55 static-only and retained transfers'],
'life_fermi_luna':['C61 full source-extended local BRST cohomology proof','Retain Nambu/Goldstone/Wu/Mills/Lee/C45 repairs'],
'math_ch36_terra':['Planck supplement and C50 independent reviews','C61 model-specific BRST/cohomology research component author'],
'math_ch39_ch40_terra':['C65-S01 pion-loop proof companion author','C67/C57/C62/Mills retained reviews'],
'math_s02_luna':['C65-S01 independent pion-loop proof review','B11 field-first spectral support review','C61/Gell-Mann/Zweig/B03 retained reviews']
}
for name,job in jobs.items():data['workers'][name]['jobs']=job
save(p,data)
print(json.dumps({'companions':len(read(B/'production/reviewed-companions.json')['companions']),'life_review_checkpoints':len(read(B/'production/reviewed-lives.json')['portraits']),'workers':len(data['workers'])}))
