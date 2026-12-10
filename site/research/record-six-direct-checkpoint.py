"""Record direct author work without advancing any chapter's acceptance."""
from pathlib import Path
import json,hashlib
B=Path(__file__).resolve().parents[1]
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
data={
43:(
 ['Massive integer-spin harmonic projection and positive physical quotient',
  'Regularized Coulomb Fourier transform; original Bethe manuscript acknowledgment checked'],
 ['Original pair-production prefactor/normalization crosswalk remains unidentified',
  'Final reader/print gate remains subject to its preserved resource-specific refusal']),
44:(
 ['Tomonaga-Schwinger integrability and finite ordering-independence proof',
  'Unitary momentum-packet Jacobian and exclusion of a charge-order repair by that map'],
 ['Original Klein-Nishina charge-factor difference retained without an invented erratum',
  'Final reader/print gate remains subject to its preserved resource-specific refusal']),
46:(
 ['Regulated one-loop magnetic form factor, Clifford reduction and regulator limits derived',
  'Regulator-domain lemma corrects an overly strong earlier source-error inference',
  'Common-regulator Ward identity, zero-transfer derivative and correlated counterterms derived'],
 ['Complete original section5 tensor/notation crosswalk and page-image collation not completed',
  'Gell-Mann-Low technical original remained inaccessible; no complete inspection claimed',
  'Final reader/print gate remains subject to its preserved resource-specific refusal']),
55:(
 ['Opposite-axial-charge determinant pairing and paired phase proved in the stated cutoff model',
  'Index/nonzero-spectrum argument on the trivial torus supplied',
  'Gap-equation cutoff tuning and nonuniform pole-expansion limit derived'],
 ['Original kinetic/pole convention remains unidentified',
  'Unpaired phase and unregulated four-fermion continuum are not constructed',
  'Final reader/print gate remains subject to its preserved resource-specific refusal']),
60:(
 ['Unique renormalizable conjugate-doublet intertwiner derived',
  'Original/modern charge, vector and vacuum conventions precisely delimited',
  'Original p1266 contemporary acknowledgments and tentative renormalization statement checked'],
 ['Original compact Yukawa contraction remains unidentified with the modern alternative',
  'Final reader/print gate remains subject to its preserved resource-specific refusal']),
61:(
 ['Causal numerical-kernel scaling and point-extension proof',
  'Lorentz covariance correction by an explicit finite cocycle contraction',
  'Linear insertions and ordinary-source cancellation with ghost signs',
  'Graded Ward/Legendre signs and proper-insertion triangularity',
  'Auxiliary/antighost compatibility, canonical transport and all-jet doublet reduction',
  'Master consistency, conditional loop restoration and nonsingular parameter stability',
  'Local comparison theorem for two causal prescriptions under its explicit axioms',
  'Original-source reading coverage corrected from preserved complete reading records',
  'Current desktop/mobile and actual A4 checks on Chapter61 and its proof volume'],
 ['B12 Minkowski causal construction and common source-normalization match not established',
  'Localized-interaction to constant-coupling effective-action passage not established',
  'Mass/parameter coefficient dependence has not been matched to the finite cohomology class',
  'Full B12 all-orders restoration cannot be certified from the completed conditional algebra'])
}
static=json.loads((B/'reviews/six-chapters-current-static-check.json').read_text(encoding='utf-8'))
records=[]
for n,(done,pending) in data.items():
 sha=digest(B/f'chapters/ch{n}.html')
 assert next(x for x in static if x['chapter']==n)['sha256']==sha
 records.append({'chapter':n,'sha256':sha,'completed_direct_work':done,
  'remaining_boundaries':pending,'whole_chapter_complete':False})
evidence=[
 'reviews/six-chapters-current-static-check.json','reviews/root-reader-integration-current.json',
 'reviews/ch61-direct-reader-check.json','reviews/root-six-chapter-exact-checks.json',
 'research/ch61-causal-proof-bindings.json','research/ch61-canonical-root-check.json',
 'research/ch61-doublet-root-check.json','research/ch61-causal-rank-root-check.json',
 'research/ch61-consistency-root-check.json','research/ch46-magnetic-moment-root-check.json',
 'research/ch46-ward-root-check.json','research/ch55-phase-cutoff-root-check.json',
 'reviews/ch61-combined-cohomology-s02-luna-check-results.json']
for name in evidence:assert (B/name).exists(),name
audit={'client_date':'2026-12-10','subagents_launched_or_assigned':0,
 'whole_book_complete':False,'six_chapters_complete':False,
 'bounded_main_review_checkpoint':{'completed':66,'remaining':6},
 'chapters':records,'evidence':[{'file':x,'sha256':digest(B/x)} for x in evidence],
 'boundary':'Exact tests corroborate the derivations; they are not a new independent-model review or proof of every analytic hypothesis.'}
(B/'reviews/six-chapters-direct-completion-audit.json').write_text(json.dumps(audit,indent=2)+'\n',encoding='utf-8')
lines=['# Direct continuation of the six pending chapters','',
 '**Current outcome: substantial direct derivations are integrated, but all six remain uncertified.** No acceptance gate has been removed. The bounded main-review checkpoint remains 66/72. No subagents were launched or assigned.','',
 'Chapter61 has a separately linked twelve-part proof volume. Its formal algebra and causal proof components do not establish the remaining B12 analytic identification. The exact-byte audit is reviews/six-chapters-direct-completion-audit.json.','']
for row in records:
 lines.extend([f'## Chapter {row["chapter"]}','','Completed direct work:'])
 lines.extend('- '+x for x in row['completed_direct_work'])
 lines.extend(['','Remaining boundaries:'])
 lines.extend('- '+x for x in row['remaining_boundaries'])
 lines.extend(['','Current SHA-256: '+row['sha256'],''])
lines.extend(['## Verification and access','',
 'All six passed static local-target, fragment, unique-ID and immediate previous/next navigation checks. Chapter61 and its proof volume passed current desktop/mobile and actual A4 print checks, including full solutions, no empty pages, no off-page words and no formula overflow. Only those allowed readers were rendered.','',
 'The five preserved chapter-specific reader refusals were not bypassed through copies, rehosting, another browser or another renderer. Source access errors are recorded without claiming full inspection. A source text layer or a screenshot reference was not represented as visible page-image inspection.','',
 'Exact finite checks cover Clifford/resolvent identities, harmonic projectors, causal orders, Lorentz cocycles, graded canonical/doublet identities, triangularity, determinant pairing and frozen cohomology witnesses. General distribution estimates and cutoff limits have their own written proofs; finite checks do not replace them.','',
 'No full chapter acceptance, new independent-model review, all-orders B12 theorem, nonperturbative construction or exhaustive original-publication corpus completion is claimed.'])
(B/'production/SIX-CHAPTER-DIRECT-CONTINUATION.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
marker='## Direct root proof checkpoint: twelve-part volume'
update='\n'+marker+'\n\nCurrent Chapter61 SHA-256: '+records[-1]['sha256']+'.\n\n'+\
 'The twelve-part volume bridges/ch61-causal-proof.html supplies direct canonical transport, all-jet doublet contraction, auxiliary compatibility, source signs, triangularity, master consistency and conditional stability. Causal kernel scaling, ordinary-source cancellation and a local comparison theorem are also written out. The latter requires two causal prescriptions meeting its axioms; B12 has not been shown to meet them.\n\n'+\
 'Remaining analytic conditions are the B12 causal/Minkowski and common-source prescription, localized-to-constant-coupling passage, and the mass/parameter coefficient class. For example rho^3/v^2 has engineering dimension four but is excluded by the certificate forbidding inverse parameters, so degree counting alone does not justify the interface. No complete B12 all-orders theorem or new independent review is claimed. Exact current evidence is in reviews/six-chapters-direct-completion-audit.json.\n'
for name in ('ch61-proof-obligation-map-luna.md','ch61-result-ledger.md'):
 p=B/'research'/name;s=p.read_text(encoding='utf-8')
 if marker in s:s=s[:s.index(marker)].rstrip()+'\n'
 p.write_text(s+update,encoding='utf-8')
p=B/'production/continuous-work-queue.json';q=json.loads(p.read_text(encoding='utf-8'))
q['policy']='Latest user instruction: complete C43/C44/C46/C55/C60/C61 directly, prioritizing C61. Do not spawn or reassign subagents. Preserve access refusals and scientific acceptance gates.'
q['worker_records_scope']='Historical assignments retained for provenance; not newly issued or a report of live activity.'
p.write_text(json.dumps(q,indent=2)+'\n',encoding='utf-8')
p=B/'production/current-status.json';q=json.loads(p.read_text(encoding='utf-8'))
q['latest_direct_continuation']={'client_date':'2026-12-10','report':'SIX-CHAPTER-DIRECT-CONTINUATION.md',
 'audit':'../reviews/six-chapters-direct-completion-audit.json','subagents_launched':0,
 'all_six_complete':False,'main_review_checkpoint_unchanged':True}
if isinstance(q.get('continuous_work_queue'),dict):
 q['continuous_work_queue']['policy']='Superseded by latest user instruction: root only for the six chapters; no subagent launches or reassignment.'
 q['continuous_work_queue']['worker_records_scope']='Historical assignments, not verified live activity.'
p.write_text(json.dumps(q,indent=2)+'\n',encoding='utf-8')
p=B/'production/required-proof-followups.json';q=json.loads(p.read_text(encoding='utf-8'))
for item in q['items']:
 key=item.get('chapter','')
 if key in {f'C{n}' for n in data}:
  item['latest_direct_author_work']=data[int(key[1:])][0]
  item['latest_remaining_boundaries']=data[int(key[1:])][1]
  item['current_acceptance']='pending; predecessor reviews do not accept new author additions'
p.write_text(json.dumps(q,indent=2)+'\n',encoding='utf-8')
for name in ('ROOT-CONTINUATION-HANDOFF.md','STATUS-2026-12-10.md','LATEST.md'):
 p=B/'production'/name
 s=p.read_text(encoding='utf-8')
 note='# Current direct continuation — 10 December 2026'
 if not s.startswith(note):
  p.write_text(note+'\n\nLatest user instruction: work directly on C43, C44, C46, C55, C60 and C61, prioritizing C61. Do not launch or reassign subagents. The current exact-byte report is [SIX-CHAPTER-DIRECT-CONTINUATION.md](SIX-CHAPTER-DIRECT-CONTINUATION.md). Six remain uncertified; the bounded review checkpoint is still 66/72. Current root derivations and reader evidence supersede the earlier proof-status descriptions below. Earlier worker assignments and activity are historical, not a current claim.\n\n---\n\n## Earlier checkpoint retained for provenance\n\n'+s,encoding='utf-8')
print('Recorded current exact-byte work. Six pending; acceptance counts unchanged.')
