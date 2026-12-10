"""Integrate actual manuscript checkpoints without claiming full corpus completion."""
from pathlib import Path
from html import escape
import hashlib,json,re
from bs4 import BeautifulSoup
from review_hashes import binding as review_binding, matches as matches_review
B=Path(__file__).resolve().parents[1]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return json.loads(p.read_text(encoding='utf-8'))
def save(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
reviewed={*(f'C{i:02}' for i in range(1,43)),'C45','C47','C48','C49','C50','C51','C52','C53','C54','C56','C57','C58','C59','C62','C63','C64','C65','C66','C67','C68','C69','C70','C71','C72'}
full=set(reviewed)|{'C43','C44','C46','C55','C60','C61'}
pending={
'C43':'full author manuscript; bounded history and selected mathematics reviews recorded, current reader/print gates blocked and original-normalization question unresolved',
'C44':'full author manuscript; bounded mathematics/history reviews recorded; current reader/print blocked and original normalization questions remain',
'C46':'bounded author manuscript; selected mathematics/history reviewed; original factor collation remains open; current reader/print gates blocked',
'C55':'full author manuscript; selected finite-cutoff gap/response/pole proofs reviewed; current reader/print blocked; original unregulated and broader theory remain open',
'C60':'full author manuscript; bounded mathematics/history review records and source-only successor rechecks; reader/print blocked; original convention questions explicit',
'C61':'full author manuscript; multi-leg tree equivalence theorem independently reviewed; all-orders renormalization/QAP/cohomology remain open'
}
active={'C46':'author_ch44_terra queued original-source/proof/reader obligations','C53':'source-limited author draft','C54':'author_ch48_terra original-source/proof completion','C61':'author_ch39_luna','C62':'author_ch45_luna','C65':'author_ch44_terra','C66':'author_ch39_luna next','C67':'author_ch45_luna next','C70':'author_ch44_terra next','C71':'author_ch39_luna next','C72':'author_ch45_luna next'}
wave={
'C61_author_C57_repairs':'author_ch39_luna',
'Planck_corpus_C01_S01_author':'author_ch40_luna',
'C47_S01_author_C53_repairs':'author_ch43_terra',
'C65_C70_then_C46_author':'author_ch44_terra',
'C62_C67_C72_author':'author_ch45_luna',
'Carl_Anderson_life_review_Philip_Anderson_corpus':'author_ch48_terra',
'C54_RPA_review_C63_dependency_gate':'history_ch36_luna',
'C60_C65_C70_independent_review':'history_s02_luna',
'Carl_Anderson_life_de_Broglie_repairs':'life_fermi_luna',
'C61_C66_C71_independent_review':'math_ch36_terra',
'C62_C67_C72_independent_review':'math_ch39_ch40_terra',
'C53_review_then_C62_S01_author_C47_S01_review':'math_s02_luna'}
status={c:'bounded mathematical and historical chapter reviews recorded; wider corpus audit open' for c in reviewed}
status.update(pending)
plan=read(B/'plan/chapters.json')
checkpoint=[]
for c in plan['chapters']:
 cid=c['id'];p=B/'chapters'/f'{cid.lower().replace("c","ch",1)}.html'
 if cid in full:
  c.update(status=status[cid],result_status='Author manuscript; independent review state recorded separately; source/remaining ledgers define exact proved scope',source_status='Original passages and access limits in chapter ledgers; complete scientist corpus remains under audit',manuscript=p.relative_to(B).as_posix())
  h=sha(p);math_reports=[];history_reports=[]
  reports=list((B/'reviews').glob(p.stem+'-*.md'))
  if cid=='C65':reports.append(B/'reviews/history-s02-luna-ch65-successor-binding.md')
  if cid in {'C43','C45'}:reports.append(B/'reviews/b11-crossref-luna.md')
  if cid in {'C01','C02','C03','C04','C05','C06','C07','C08','C11','C12','C13'}:reports.append(B/'reviews/early-main-current-bindings-luna.md')
  for r in reports:
   text=r.read_text(encoding='utf-8')
   if matches_review(p,text):
    if 'math' in r.name or 'recheck' in r.name or r.name=='b11-crossref-luna.md' or (cid=='C50' and r.name in {'ch50-apparatus-integration-terra-review.md','ch50-gamma-cascade-terra-review.md','ch50-gamma-m3-terra-review.md'}) or (cid=='C51' and r.name=='ch51-appendix2-terra-review.md') or (cid=='C56' and r.name=='ch56-history.md') or (cid=='C65' and 'successor-binding' in r.name):math_reports.append(r.relative_to(B).as_posix())
    if 'history' in r.name or 'historical-credit' in r.name or r.name in {'b11-crossref-luna.md','early-main-current-bindings-luna.md'} or (cid=='C15' and r.name=='ch15-recheck.md') or (cid=='C50' and r.name in {'ch50-apparatus-integration-terra-review.md','ch50-gamma-cascade-terra-review.md','ch50-gamma-m3-terra-review.md'}) or (cid=='C51' and r.name=='ch51-appendix2-terra-review.md'):history_reports.append(r.relative_to(B).as_posix())
  checkpoint.append({'chapter':cid,'html_sha256':h,'review_version_binding':review_binding(p),'chapter_review_status':status[cid],'current_hash_present_in_math_reports':math_reports,'current_hash_present_in_history_reports':history_reports,'final_integrity_note':'Report lists may bind actual raw bytes or the exactly recovered navigation-stripped scientific bytes; review_version_binding distinguishes them. Navigation links do not close any mathematical/source obligation.','scientist_corpus_complete':False})
 elif cid in active:
  c['status']='authoring_in_parallel'
  if p.exists():c['manuscript']=p.relative_to(B).as_posix()
for bridge in plan['bridges']:
 if bridge['id']=='B02':bridge.update(manuscript='bridges/b02.html',status='finite counting, explicit entropy-limit errors, constrained maxima and independent-label concentration proofs independently reviewed; interacting and continuum limits excluded')
 if bridge['id']=='B03':bridge.update(manuscript='bridges/b03.html',status='selected unbounded spectral, Stone and momentum-extension proofs independently reviewed; bounded-unitary spectral theorem remains explicit mathematical baseline; original pages not inspected')
 if bridge['id']=='B04':bridge.update(manuscript='bridges/b04.html',status='selected Fourier/distribution/free-propagation proofs independently reviewed by Terra and Luna; broader distribution/scattering theory excluded')
 if bridge['id']=='B11':bridge.update(manuscript='bridges/b11.html',status='scalar and finite-multiplet CPT, local cyclicity and finite-spin wrong-statistics independently reviewed under stated functional Wightman axioms; field-first spectral support is derived under explicit shared-domain, covariance and regularity hypotheses; other component conventions remain outside this result')
for bridge in plan['bridges']:
 if bridge['id']=='B12':bridge.update(manuscript='bridges/b12.html',status='massive scalar fixed-order forest convergence independently reviewed under the stated complete-boundary, inside-first convention; final typeset proof companion independently reviewed; general QAP/gauge and historical prescription equivalence remain open')
save(B/'plan/chapters.json',plan)
p=B/'plan/plan-data.js';lines=p.read_text(encoding='utf-8').splitlines()
assert lines[0].startswith('window.quantumPlan=')
lines[0]='window.quantumPlan='+json.dumps(plan,ensure_ascii=False,separators=(',',':'))+';'
p.write_text('\n'.join(lines)+'\n',encoding='utf-8')
save(B/'production/reviewed-checkpoints.json',{'scope':'Chapter-scope reviews, not full book or publication-corpus certification','full_main_author_manuscripts':len(full),'reviewed_main_chapters':len(reviewed),'chapters':checkpoint})
m=read(B/'production/manifest.json');lookup={r['chapter']:r for r in checkpoint}
for c in m['chapters']:
 cid=c['id']
 if cid in full:
  c.update(manuscript='accepted_baseline' if cid=='C01' else 'full_author_manuscript',mathematics='bounded_pass_in_existing_reports' if cid in reviewed else 'pending_actual_hash_recheck',history='bounded_pass_in_existing_reports' if cid in reviewed or cid=='C36' else 'pending_actual_hash_recheck',html_sha256_at_integration=lookup[cid]['html_sha256'],contribution_coverage='ongoing_corpus_audit',source_audit='Chapter source/read limits explicit; whole corpus not closed',current_version_binding=lookup[cid])
 elif cid in active:c['manuscript']='authoring_in_parallel'
save(B/'production/manifest.json',m)
q=read(B/'production/parallel-queue.json');q['current_wave']=wave
for c in q['chapters']:
 if c['id'] in status:c['status']=status[c['id']]
 elif c['id'] in active:c['status']='authoring_in_parallel'
if (B/'production/continuous-work-queue.json').exists():
 q['current_wave']={name:entry['jobs'] for name,entry in read(B/'production/continuous-work-queue.json')['workers'].items()}
q['next_independent_starts']=['C46','C61','C63','C66','C67','C71','C72','C01-S01','C45-S01','C47-S01','C54-S01','C62-S01','B12','Philip Anderson life','Yang life','Lee life']
save(B/'production/parallel-queue.json',q)
p=B/'BOOK-STATE.yaml';s=p.read_text(encoding='utf-8')
s=re.sub(r'current_chapter:.*','current_chapter: C61',s)
s=re.sub(r'current_section:.*',"current_section: '12 workers active; live assignments in production/LATEST.md; chapter-scope reviews are separate from full corpus and book acceptance'",s)
s=re.sub(r'drafted_chapters:.*','drafted_chapters: ['+','.join(sorted(full))+']',s)
s=re.sub(r'reviewed_chapters:.*','reviewed_chapters: ['+','.join(sorted(reviewed))+']',s)
s=re.sub(r"next_action:.*","next_action: 'Complete remaining chapters and portraits, original-corpus reconciliation and independent reviews; continuously refill all12slots.'",s)
p.write_text(s,encoding='utf-8')
p=B/'index.html';s=p.read_text(encoding='utf-8')
companion_count=len(read(B/'production/reviewed-companions.json')['companions'])
life_count=len(read(B/'production/reviewed-lives.json')['portraits'])
notice=f'<div class="notice"><p><strong>{len(reviewed)} of the initial 72 main chapters have cleared their current bounded draft-and-review cycle; {72-len(reviewed)} remain in that pipeline.</strong> All {len(full)} main-chapter author manuscripts exist, with {companion_count} independently reviewed mathematical supplements and {life_count} life portraits with bounded review checkpoints. Planck, Einstein, Rutherford, Bohr and Bose have fresh current-claim/source reviews with explicit evidence limits. Further proofs and portraits are being written. Complete publication coverage and final book acceptance remain open.</p></div>'
s=re.sub(r'<div class="notice"><p>.*?</p></div>',lambda _:notice,s,count=1,flags=re.S)
old=re.search(r'<section id="new-reading">.*?</section>',s,re.S).group()
items=[]
for c in plan['chapters']:
 p0=B/'chapters'/f'{c["id"].lower().replace("c","ch",1)}.html'
 if c['id']=='C01' or not p0.exists():continue
 title=BeautifulSoup(p0.read_text(encoding='utf-8'),'html.parser').h1
 label=title.get_text(' ',strip=True) if title else c['title']
 st=status.get(c['id'],'being written and reviewed; no whole-chapter acceptance')
 items.append(f'<li><a href="{p0.relative_to(B).as_posix()}">{c["number"]} · {escape(label)}</a> — {escape(st)}.</li>')
atlas=BeautifulSoup((B/'scientist-relationships.html').read_text(encoding='utf-8'),'html.parser').find(id='atlas-data')
life_names={node['id'].replace('-','_'):node['name'] for node in json.loads(atlas.string)['nodes']}
lives=[(entry['id'],life_names[entry['id']]) for entry in read(B/'production/reviewed-lives.json')['portraits']]
links=', '.join(f'<a href="lives/{slug}.html">{name}</a>' for slug,name in lives)
born=''
new='<section id="new-reading"><h2>The growing manuscript</h2><ul>'+''.join(items)+'</ul><p><a href="chapters/ch11-s01.html">Dispersion and two-step scattering supplement</a> — bounded mathematical/history reviews; fuller original-source reconstruction is being authored separately.</p>'
if (B/'chapters/ch11-s02.html').exists():new+='<p><a href="chapters/ch11-s02.html">Original dispersion and sum-rule arguments</a> — bounded independent mathematics and history reviews; the original-source phase and detector correspondence remains qualified. The recovered Dirac paper is linked, with its further reconstruction in Chapter 44.</p>'
if (B/'chapters/ch07-s01.html').exists():new+='<p><a href="chapters/ch07-s01.html">Bose’s dipole-core model and the Rydberg law</a> — original-paper companion with bounded independent mathematics/history review; source and model limits are recorded.</p>'
if (B/'chapters/ch47-s01.html').exists():new+='<p><a href="chapters/ch47-s01.html">The full monopole-harmonic basis</a> — independently reviewed Hilbert space, endpoints, completeness and angular-momentum proofs, with explicit original-source inspection limits.</p>'
if (B/'chapters/ch54-s01.html').exists():new+='<p><a href="chapters/ch54-s01.html">Disorder and time-reversed superconducting pairs</a> — independently reviewed reconstruction of Anderson’s1959 argument and explicitly bounded finite mean-field models.</p>'
if (B/'chapters/ch62-s01.html').exists():new+='<p><a href="chapters/ch62-s01.html">Scalar and quartic running beyond the no-scalar beta function</a> — bounded independent mathematics/source review; exact theory and normalization restrictions are stated.</p>'
if (B/'chapters/ch01-s01.html').exists():new+='<p><a href="chapters/ch01-s01.html">Planck after 1900: emission and statistical dynamics</a> — additional original-publication reconstruction being written; independent review pending.</p>'
new+='<h3>Reviewed proof companions</h3><ul>'+''.join('<li><a href="'+escape(r['path'])+'">'+escape(r['title'])+'</a> — bounded independent reviews; precise domain and source limits remain explicit.</li>' for r in read(B/'production/reviewed-companions.json')['companions'])+'</ul>'
supplements=sorted(p0 for p0 in (B/'chapters').glob('ch*-s*.html') if re.fullmatch(r'ch\d{2}-s\d{2}\.html',p0.name))
reviewed_supplements={r['path'] for r in read(B/'production/reviewed-companions.json')['companions']}
new+='<details id="all-supplements"><summary>All '+str(len(supplements))+' supplements, including working drafts</summary><ul>'
for p0 in supplements:
 soup0=BeautifulSoup(p0.read_text(encoding='utf-8'),'html.parser')
 title0=(soup0.h1 or soup0.title).get_text(' ',strip=True)
 path0=p0.relative_to(B).as_posix()
 state0='bounded independent review recorded; exact scope in the text' if path0 in reviewed_supplements else 'working draft; full review still pending'
 new+='<li><a href="'+escape(path0)+'">'+escape(title0)+'</a> — '+state0+'.</li>'
new+='</ul></details>'
new+='<h3>Mathematical foundations</h3><p><a href="bridges/b02.html">Counting, entropy and controlled limits</a> — independently reviewed finite-model proofs and error bounds. <a href="bridges/b03.html">Self-adjoint operators and quantum evolution</a> — selected spectral, Stone and domain proofs independently reviewed. <a href="bridges/b04.html">Fourier analysis, singular sources and free propagation</a> — selected proofs independently reviewed by Terra and Luna. <a href="bridges/b06.html">Composite systems, reduced states and completely positive maps</a> — independently reviewed finite-dimensional core and separable trace-class marginal. <a href="bridges/b11.html">Causality, CPT and spin–statistics</a> — independently reviewed scalar and finite-multiplet CPT, local cyclicity and finite-spin wrong-statistics under stated axioms, including a derived field-first spectral-support interface with explicit regularity hypotheses. <a href="bridges/b12.html">Regulators and subtraction</a> — massive scalar fixed-order forest convergence independently reviewed under its stated convention; <a href="bridges/b12-forest-proof.html">full proof volume</a>. The <a href="bridges/b12-double-bubble.html">shared-vertex double-bubble calculation</a> has an independently reviewed finite limit, divergence counterexample and remainder bound. General QAP and gauge extensions remain under construction.</p>'
new+='<h3>Life stories and archival documents</h3><p>Read the portraits of '+links+'. Each has a bounded historical review checkpoint. Planck, Einstein, Rutherford and Bohr have fresh current-claim/source reviews without assuming equality to missing older files; Bose also has a fresh complete current-claim/source crosswalk review. See the individual source and review records.'+born+'</p><p>Documentary examples include <a href="lives/planck.html#birthday-letter">Planck’s letter to Georg Bredig</a> and <a href="chapters/ch03.html#letter-solovine">Einstein’s greeting to Maurice Solovine</a>, with provenance and interpretation limits.</p><p><a href="bibliography.html">Original publications and documentary sources</a> — authored reference notes, with source versions and inspected-page limits; not a completed lifetime bibliography.</p><p><a href="prologue.html">A short classical inheritance</a> — seven brief background portraits and the authentic Huygens title page; bounded historical review passed.</p></section>'
s=s.replace(old,new)
history_entry='<section id="history-entry"><h2>Read the history</h2><p class="lead"><a href="historical-narrative.html">Start with the chronological documentary: quantum physics as a human history, 1900 onward.</a> Follow the discoveries through collaboration, disagreement, war, exile and changing institutions.</p><div class="columns"><article class="box"><h3><a href="history.html">Lives, friendships, war and exile</a></h3><p>Start with historical reading routes through Planck, Einstein, Born, Bohr, Heisenberg, Wu and Nambu, then follow collaboration, disagreement and the archival record.</p></article><article class="box"><h3><a href="history.html#portraits">Browse all '+str(life_count)+' reviewed life portraits</a></h3><p>Read the longer biographical narratives alongside the physics. <a href="scientist-relationships.html">Explore the documented relationships</a>, or begin with <a href="lives/planck.html#birthday-letter">Planck’s handwritten letter</a>.</p></article></div></section>'
if 'id="history-entry"' in s:
 s=re.sub(r'<section id="history-entry">.*?</section>',lambda _:history_entry,s,count=1,flags=re.S)
else:
 s=s.replace('<section id="start-reading">',history_entry+'\n<section id="start-reading">',1)
first_nav=re.search(r'<nav\b[^>]*>.*?</nav>',s,re.S)
if first_nav and 'href="history.html"' not in first_nav.group():
 revised=first_nav.group().replace('>','><a href="history.html">Read the history</a>',1)
 s=s[:first_nav.start()]+revised+s[first_nav.end():]
if 'id="relationship-atlas"' not in s:
 s=s.replace('<section id="new-reading">','<section id="relationship-atlas"><h2>People, papers and arguments</h2><p><a href="scientist-relationships.html">Explore the interactive scientist relationship atlas</a> — a network, chronology and evidence table for all 41 scientists in the transcript roster. Start with the 31 quantum scientists, then add the classical and relativity context. Each of the 79 selected connections carries sources and limits; collaboration, teaching, friendship, correspondence, debate and parallel discoveries remain distinct.</p></section>\n<section id="new-reading">')
p.write_text(s,encoding='utf-8')
print(json.dumps({'full_main_manuscripts':len(full),'bounded_chapter_reviews':len(reviewed),'main_chapters_remaining_in_pipeline':72-len(reviewed),'life_review_checkpoints':life_count,'whole_book_complete':False}))
