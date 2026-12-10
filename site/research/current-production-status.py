"""Record a concrete production snapshot; never equate bounded review with exhaustive coverage."""
from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
from review_hashes import matches as matches_review
B=Path(__file__).resolve().parents[1]
def read(path):return json.loads(path.read_text(encoding='utf-8'))
def save(path,data):path.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
r=read(B/'production/reviewed-checkpoints.json')
reviewed=[x['chapter'] for x in r['chapters'] if x['chapter_review_status'].startswith('bounded mathematical and historical chapter reviews recorded')]
ready_count=len(reviewed)
remaining_count=72-ready_count
assert ready_count==66
# The new review passes must identify the actual manuscript bytes.
for cid in ['C45','C50','C51','C53','C54','C56','C57','C58','C59','C62','C64','C65','C66','C67','C68','C69','C70','C71','C72']:
    stem=cid.lower().replace('c','ch',1)
    h=sha(B/'chapters'/f'{stem}.html')
    reports=list((B/'reviews').glob(stem+'-*.md'))
    if cid=='C65':reports.append(B/'reviews/history-s02-luna-ch65-successor-binding.md')
    if cid=='C45':reports.append(B/'reviews/b11-crossref-luna.md')
    text='\n'.join(p.read_text(encoding='utf-8').casefold() for p in reports)
    assert matches_review(B/'chapters'/f'{stem}.html',text),(cid,'missing current or exact navigation-stripped review hash')
queue={
'author_ch39_luna':{'model':'gpt-6-luna','role':'author','jobs':['C61 multi-leg connected-tree equivalence proof','C50 apparatus and C51 vertex follow-ups']},
'author_ch40_luna':{'model':'gpt-6-luna','role':'author and corpus auditor','jobs':['Planck1917 multivariable reconstruction','Planck1913 algebra','C01-S02 original corpus']},
'author_ch43_terra':{'model':'gpt-6.1-terra','role':'author','jobs':['C45-S01 full Jordan classification','C47-S01 review repairs','C53/C64/C69 and C55/C60 repairs']},
'author_ch44_terra':{'model':'gpt-6.1-terra','role':'author','jobs':['B12 regularization and renormalization tools','C44/C46/C65/C70 review repairs']},
'author_ch45_luna':{'model':'gpt-6-luna','role':'author','jobs':['C67','C72','C45/C62 repairs']},
'author_ch48_terra':{'model':'gpt-6.1-terra','role':'author and corpus auditor','jobs':['C54-S01 dirty-superconductor theorem','helium-3 pairing contribution','Philip biography and C54/C63/C68 repairs']},
'history_ch36_luna':{'model':'gpt-6-luna','role':'independent reviewer and biography author','jobs':['Philip Anderson life review','C63 central proof dependency recheck','Yang biography repairs']},
'history_s02_luna':{'model':'gpt-6-luna','role':'independent reviewer','jobs':['B12 mathematics and sources','C46 selected mathematics','C70 report correction']},
'life_fermi_luna':{'model':'gpt-6-luna','role':'biography author','jobs':['Tsung-Dao Lee life','Carl Anderson repairs','next uncovered core lives']},
'math_ch36_terra':{'model':'gpt-6.1-terra','role':'independent reviewer','jobs':['C01-S01 interim model check','C61','C66','C71']},
'math_ch39_ch40_terra':{'model':'gpt-6.1-terra','role':'independent reviewer','jobs':['Yang life','C62-S01','C67','C72']},
'math_s02_luna':{'model':'gpt-6-luna','role':'reviewer and supplement author','jobs':['C53 final binding','C64 mathematical successor binding','C62-S01 coupled scalar flow author','C47-S01 review']}
}
# The live twelve-worker assignment file outranks the older embedded fallback.
if (B/'production/continuous-work-queue.json').exists():
    queue=read(B/'production/continuous-work-queue.json')['workers']
assert len(queue)==12
status={
'updated_utc':datetime.now(timezone.utc).isoformat(),
'initial_main_chapters':72,
'main_chapters_completed_current_bounded_draft_review_cycle':ready_count,
'main_chapters_remaining_in_that_pipeline':remaining_count,
'reviewed_main_chapter_ids':sorted(reviewed),
'author_manuscripts':r['full_main_author_manuscripts'],
'reviewed_mathematical_supplements':len(read(B/'production/reviewed-companions.json')['companions']),
'foundation_manuscripts_with_selected_independent_reviews':len(read(B/'production/reviewed-foundations.json')['foundations']),
'life_portraits_with_bounded_review_checkpoints':len(read(B/'production/reviewed-lives.json')['portraits']),
'full_current_version_life_reconciliation_pending':[],
'partial_current_version_life_binding':[],
'completion_definition':'A current chapter draft and its bounded mathematics/history review records, plus available required presentation checks. This does not certify the complete scientist publication corpus, every stronger proof obligation, user acceptance, or final book integrity.',
'whole_book_complete':False,
'user_accepted_benchmark':['C01'],
'explicitly_preview_blocked_chapters':['C43','C44','C46','C55','C60'],
'examples_of_reviewed_chapters_with_original_source_coverage_open':['C53','C54','C62','C64','C65','C68','C69','C70'],
'continuous_work_queue':queue
}
save(B/'production/current-status.json',status)
save(B/'production/continuous-work-queue.json',{'policy':'Keep 12 Terra/Luna agents active; move from a reviewable freeze to the next assigned task while retaining repair duty. Never override resource-specific access refusals. Root reconciles new verdicts before reporting completion.','workers':queue})
lines=[
'# Current textbook production handoff',
'',
'Read live manuscripts, exact-hash review reports and production/current-status.json before older checkpoints.',
'',
'## Current count',
'',
f'{ready_count} of the initial 72 main chapter drafts have cleared their current bounded mathematics/history review cycle and available required presentation checks; {remaining_count} remain in that pipeline. These are chapter-scope counts, not certification of exhaustive original-publication coverage or final book integrity. C01 alone is user-accepted benchmark.',
'',
'Reviewed: '+', '.join(sorted(reviewed))+'.',
'',
f"{r['full_main_author_manuscripts']} main author manuscripts are recorded, including held/source-bounded candidates awaiting remaining review or reader gates. {status['reviewed_mathematical_supplements']} mathematical companions and {status['foundation_manuscripts_with_selected_independent_reviews']} foundation manuscripts have bounded independent reviews. {status['life_portraits_with_bounded_review_checkpoints']} life portraits have bounded review checkpoints. Planck, Einstein, Rutherford, Bohr and Bose have fresh current-claim/source reviews; no absent predecessor-byte equality is invented. Additional proofs and portraits are being written.",
'',
'Recent main passes include C63, C66, C67, C71 and C72. All72 main author drafts now exist; six have remaining central proof or presentation gates. Each current manuscript hash is recorded in production/reviewed-checkpoints.json and the named chapter review reports. C53 remains limited by its explicit spectral-measure hypotheses and uninspected 1961 original pages. C68 retains the microscopic-kernel and QCD-ordering obligations. These boundaries do not disappear with a bounded draft review.',
'',
'## Continuous twelve-agent queue',
'',
'All agents were reactivated and the full roster was verified running during this continuation. Current assignments are durable in production/continuous-work-queue.json. Authors have explicit follow-on ownership through C72; reviewers have corresponding queues. Reassign finishers immediately if they return instead of progressing to their next job.',
''
]
for agent,task in queue.items():lines.append('- '+agent+' ('+task['model']+'): '+' → '.join(task['jobs'])+'.')
lines += [
'',
'## Access restrictions',
'',
'C43, C44, C46, C55 and C60 have explicit CUA file-resource preview refusals. Never open these chapter HTMLs through an alternate browser, Playwright, CDP, server, iframe, rehosting or other indirect workaround. Current reader/print gates are BLOCKED/UNVERIFIED. Static math/source work and separately permitted original-source documents remain allowed. Older PDFs apply only to their recorded predecessor hashes.',
'',
'C64, C65 and C69 CUA transport failures were availability failures, not additional policy refusals. Their current reader and print checks are recorded at the reviewed hashes; no new policy restriction is inferred. Do not transfer older reader checks to changed bytes without a documented recheck.',
'',
'## Review and scientific completeness',
'',
'C43 source/status successor6c91 has static transfers; C44 source-only successordbf9 has history transfer from the707b mathematics freeze. Their original normalization/source limits and refused presentation gates remain. C46 currentc39 selected calculations/source scope are bound, but original Eq58 image/factor collation remains open. C55 finite-cutoff gap/response/pole proofs have independent static reviews at3160c5ff; original unregulated equivalence, phase and broader theory remain open. C60 currentaa1465 has a reviewed modern conjugate-doublet paragraph added to its74a691 predecessor; literal original Yukawa convention remains unresolved. None of these five HTMLs may be previewed indirectly.',
'',
'Required coverage remains assigned. Reviewed companions now include finite Jordan classification, monopole harmonics, dirty-superconductor finite model, target1/8/10 flavor operators, selected scalar flow, SU(N) matter indices, braid topology, C67 topology/local heat coefficients and microscopic screened-gluon pairing reduction. B02 counting/entropy and B04 Fourier/distribution/free evolution have two-model proof reviews alongside B03/B06/B11 selected results. C50 finite gamma-cascade forward model, denominator-qualified M3 bounds and C51 original AppendixII vertex arguments are integrated/reviewed. B12 now has a full independently reviewed massive scalar forest proof under the declared complete-boundary inside-first convention, consolidated in a 41-page typeset reader volume with independently checked exact transcription and reader/print. The worked shared-vertex double-bubble example has two-model proof and corrected mobile/print review. Historical prescription equivalence and gauge/QAP extensions remain open. C61 classical ST/BV/direct-square and selected cohomology notes are reviewed, but quantum QAP/full stability/anomaly remain open. C65 massless pion-loop and C54 helium3 companions passed bounded independent reviews; massive pion-loop and C70 no-ghost work continues. Full original-source and scientist corpus coverage remains open. Do not invent a mass-gap solution.',
'',
'The appropriate workflow is stem-textbook; its science-editor review standard has been invoked with all five reviewer agents. User authorized autonomous parallel completion beyond C01, so do not introduce renewed per-chapter approval gates. No publishing/commit/deployment requested.',
'',
'## Current artifacts and integration',
'',
'Book entry: index.html. Chapter plan: plan.html. Relationship atlas: scientist-relationships.html, final redesigned HTML hash 3342c4f4be290196fdb50f8b387b617b406fcbc59feb2d87499853e8f2cd2f7d; evidence dataset unchanged, 41 people/79 records. See research/atlas-redesign-handoff.md and reviews/atlas-columns-independent-review.md; older force-map UI reports are superseded.',
'',
'research/root-sync-production.py updates shared plan/index/manifest/state. research/build_bibliography.py now indexes ordinary unnumbered source lists and source paragraphs as well as the older numbered references, preserving actual source anchors and author chapter bytes. Reference-note counts are not unique original papers or complete lifetime bibliographies. Final source classification, version collation, proof coverage, notation/dependency continuity, all linked sources and print integrity still require book-wide passes.',
'',
'Planck audit recovery retained the truncated snapshot; reconstructed matrix/version candidates are not a byte-identical recovery. Author may correct the owned JSON log after retaining a hash-bound recovery snapshot and recording source-supported changes. Planck 1911 original-page close-read corrected the discrete-level/continuous-within-band distinction; C01-S01 is not yet independently accepted as a complete supplement; several additional1913/1917 and1925 technical notes have bounded Terra reviews.',
''
]
(B/'production/LATEST.md').write_text('\n'.join(lines),encoding='utf-8')
print(json.dumps({'reviewed_chapter_drafts':ready_count,'remaining':remaining_count,'queued_workers':len(queue),'life_review_checkpoints':status['life_portraits_with_bounded_review_checkpoints']}))
