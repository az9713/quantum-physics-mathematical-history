"""Create C16 machine-readable author ledgers from actual saved artifacts."""
from pathlib import Path
import hashlib
import json
import re

root = Path(__file__).resolve().parents[1]
html = root / 'chapters/ch16.html'
text = html.read_text('utf-8')
extra_toc = '<li><a href="#one-dimensional">Ordered one-dimensional iteration</a></li><li><a href="#hydrogen">Hydrogen screening and excitation</a></li>'
text = text.replace(extra_toc, '')
text = text.replace('<li><a href="#portrait">', extra_toc+'<li><a href="#portrait">', 1)
text = text.replace('href="ch05.html#lab-angle">§5.6', 'href="ch05.html#lab-angle">§5.5')
text = text.replace('href="ch05.html#single-scattering">§5.12', 'href="ch05.html#single-scattering">§5.8')
text = text.replace('target Hamiltonian\n', 'target differential expression\n')
text = text.replace('Technical inspection covers §§1–9 in the translation;', 'Selected technical passages in §§1–9 of the translation were inspected;')
html.write_text(text, encoding='utf-8')


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def save(name, value):
    (root / 'research' / name).write_text(json.dumps(value, indent=2, ensure_ascii=False)+'\n', encoding='utf-8')


sources = [
    {'id': 'Born1926a', 'edition': 'original German scan', 'file': 'born1926a.pdf',
     'title': 'Zur Quantenmechanik der Stoßvorgänge. [Vorläufige Mitteilung.]',
     'authors': ['Max Born'], 'journal': 'Zeitschrift für Physik', 'volume': 37, 'pages': '863–867',
     'year': 1926, 'receipt': '1926-06-25', 'doi': '10.1007/BF01397477',
     'url': 'https://www.fisicafundamental.net/relicario/doc/Born-1926.pdf',
     'inspected_images': ['863','864','865','866','867'], 'not_inspected_images': [],
     'claims': ['receipt on863','printed correction footnote865','philosophical qualification866'],
     'issue_closure':'1926-07-10; original contentsVII image ch16-vol37-contents.png',
     'publication_month': 'publisher metadata December differs from original July closure; actual public-availability date unresolved'},
    {'id':'Born1926bOriginal','edition':'original German journal article extracted from public IA whole-volume scan',
     'file':'born1926b-original-german.pdf','authors':['Max Born'],'title':'Quantenmechanik der Stoßvorgänge',
     'journal':'Zeitschrift für Physik','volume':38,'issue':'11–12','pages':'803–827','year':1926,
     'doi':'10.1007/BF01397184','receipt_printed':'1926-07-21',
     'issue_closure':'1926-09-14; original contentsVII image ch16-vol38-contents.png',
     'url':'https://archive.org/details/zeitschrift-fuer-physik-a-atoms-and-nuclei_1926_38',
     'provenance':'ch16-original-extraction.json; shared C17 master preserved unchanged',
     'inspected_images':list(range(803,828)),
     'passages':{'805':'Wiener acknowledgment and mode weights','805–808':'energy and continuum normalization',
                 '809–810':'ordered factorial construction','811–814':'auxiliary real-wave energy balance',
                 '815–816':'angular endpoint asymptote','816–819':'3D iteration and outgoing/Fourier conventions',
                 '820–823':'inelastic channels and excitation/de-excitation',
                 '823–825':'provisional dipole/ray/Ci model and core exclusion',
                 '826–827':'Dymond letter report and practical indeterminism qualification'},
     'limits':'All page images viewed; independent scientific/history review pending. No broad convergence theorem inferred from original assertion816. Reported Einstein remark804 is not a dated verbatim transcript.'},
    {'id': 'Born1926bTranslation', 'edition': 'D. H. Delphenich English translation, NOT original',
     'file': 'born1926b-delphenich-translation.pdf', 'authors': ['Max Born'],
     'title_original': 'Quantenmechanik der Stoßvorgänge', 'journal': 'Zeitschrift für Physik',
     'volume': 38, 'original_pages': '803–827', 'year':1926, 'doi':'10.1007/BF01397184',
     'url':'https://www.informationphilosopher.com/solutions/scientists/born/QMCollisions2_1926.pdf',
     'receipt_in_translation':'1926-07-21', 'receipt_publisher_metadata':'1926-07-21',
     'issue_month_publisher_metadata':'November1926; actual release date unresolved', 'translation_header_year':1927,
     'access_history':'Initial Princeton HTTP401 and Springer HTML failures superseded by successful original IA acquisition; translation retained as separate edition.',
     'inspected_translation_images':['1','13','19'],
     'inspected_text':'Selected passages §§1–4,6–9; §5 angular asymptote on translation p13. Original German subsequently inspected and controls comparisons.',
     'claims':['normalization conventions','ordered 1D factorial estimate','3D iteration without modern norm bound','inelastic wave numbers','Wiener acknowledgment in introduction','reported Dymond communication, not original letter']},
    {'id':'BornGottingen', 'edition':'original German page images', 'authors':['Max Born'],
     'title':'Zur Wellenmechanik der Stoßvorgänge',
     'journal':'Nachrichten von der Gesellschaft der Wissenschaften zu Göttingen, Mathematisch-Physikalische Klasse aus dem Jahre 1926',
     'pages':'146–160', 'volume_designation':1926, 'presentation_printed':'1927-01-14',
     'url':'https://gdz.sub.uni-goettingen.de/id/PPN252457811_1926',
     'manifest':'ch16-gdz-manifest.json', 'inspected_images':list(range(146,161)),
     'claims':['hydrogen projected interactions and amplitudes','current speed ratio155','total cross sections157–158','limiting coefficients159','absence of atomic hydrogen measurements160'],
     'discrepancies':'p158eq41 printsPLUS before positive rational term; exact primitive requiresMINUS. PrintedPLUS propagates to p159eq43 threshold14.9 vs direct integration2048/729. p159eq44 full highenergy expression compared with modern result in log(3K/d_star) convention: close leading logarithmic coefficients, materially different constant sign/value. Independent mathematical reviewer located source signs; final recheck pending.'},
    {'id':'Born1927Statistics', 'edition':'original German issue scan','file':'born1927-statistik-issue.pdf',
     'authors':['Max Born'],'title':'Quantenmechanik und Statistik','journal':'Die Naturwissenschaften',
     'volume':15,'issue':10,'date_printed':'1927-03-11','pages':'238–242','doi':'10.1007/BF01504193',
     'url':'https://dlibra.bibliotekaelblaska.pl/Content/61401/PDF/10.pdf',
     'inspected_images':['238','239','240','241','242'],
     'claims':['Runge memorial issue','statistical interpretation final-state coefficients','adiabatic discussion scoped to later chapter','scattering/excitation qualitative scope242']},
    {'id':'Wentzel1926','edition':'original German scan extracted from public IA volume40','file':'wentzel1926-original.pdf',
     'authors':['Gregor Wentzel'],'title':'Zwei Bemerkungen über die Zerstreuung korpuskularer Strahlen als Beugungserscheinung',
     'journal':'Zeitschrift für Physik','volume':40,'issue':8,'pages':'590–593','year':1926,
     'doi':'10.1007/BF01390457','receipt_printed':'1926-11-19','issue_closure_printed':'1926-12-22',
     'url':'https://archive.org/details/zeitschrift-fuer-physik-a-atoms-and-nuclei_1927_40',
     'inspected_images':[590,591,592,593],'inspected_contents':'VI; ch16-vol40-contents.png',
     'claims':['screened Born integral592–593','Born citations590 and named method592','Born146 advance-knowledge acknowledgment'],
     'metadata_limit':'Crossref August1926 precedes printed receipt19November1926; not actual publication date. IA identifier1927 spans November1926–January1927.'},
    {'id':'LippmannSchwinger1950','edition':'original scan','file':'lippmann1950.pdf',
     'authors':['B. A. Lippmann','Julian Schwinger'],'title':'Variational Principles for Scattering Processes. I',
     'journal':'Physical Review','volume':79,'pages':'469–480','date_printed':'1950-08-01',
     'receipt':'1950-04-10','doi':'10.1103/PhysRev.79.469',
     'url':'https://www.fisicafundamental.net/relicario/doc/Lippmann-Schwinger.pdf',
     'inspected_images':['469','473','474','475'], 'claims':['stationary equations1.57–1.61p474','optical conservation discussion475'],
     'limit':'Complete variational theory and later installments not claimed reconstructed.'},
    {'id':'Born1954','edition':'official English Nobel lecture PDF; retrospective','file':'born1954-lecture.pdf',
     'authors':['Max Born'],'title':'The statistical interpretation of quantum mechanics','date':'1954-12-11',
     'url':'https://www.nobelprize.org/uploads/2018/06/born-lecture.pdf',
     'inspected_images':['opening page','printed257'],'claims':['retrospective interpretation of contribution','continued objections by founders']},
    {'id':'BornLife','edition':'scholarly secondary biography','file':'born-life.html',
     'url':'https://www.deutsche-biographie.de/dbo016338.html','inspected':'genealogy, chronology, Emigration und Rückkehr, selected works',
     'limit':'Table Edinburgh1936 vs narrative1937 unresolved. Original letters and legal/pension records not inspected.'},
    {'id':'BornBibliography','edition':'catalogue only','file':'born-bibliography.bib',
     'url':'https://netlib.org/bibnet/authors/b/born-max.bib','inspected':'entries Born1926QSGa/QSGb/WSG and Born1927QSG plus selected-work reprints',
     'limit':'Not a complete lifetime corpus reading. Metadata does not certify mathematics.'},
]
for item in sources:
    item['access_date'] = '2026-12-09'
    if item.get('file'):
        p = root / 'research/ch16-sources' / item['file']
        item.update(sha256=sha(p), bytes=p.stat().st_size)
    item['rights'] = 'No facsimile embedded in reader. Public viewability not used as a reuse license.'
save('ch16-source-ledger.json', {'status':'author source inspection; independent history review pending',
                                 'sources':sources,'retrieval_log':'ch16-fetch-results.json'})

claims = [
('fundamental-solution','16.2','Free Green function, delta sign, selected branch and compact-source resolvent limit','exact conditional theorem','smooth test functions; k>0; compact bounded sources; not L2 operator-norm limit'),
('integral-equivalence','16.3','Stationary equation/radiation condition equivalent to integral equation','exact conditional theorem','bounded compact interior source; smooth U for classical conclusion; stated uniform differentiated radiation estimates'),
('born-convergence','16.4','Born series converges with explicit absolute field/amplitude remainders','controlled approximation','alpha<1; bounded compact U'),
('flux-cross-section','16.5','Cross section equals squared length amplitude','model plus exact flux computation','ideal stationary flux-counting detector; subtracted smooth nonaxial aperture; not arbitrary arrival-time density'),
('optical-theorem','16.6','Forward imaginary amplitude equals total scattered cross section times k/(4pi)','exact conditional theorem','real U and contraction stationary solution'),
('radial-step','16.7','Exact radial matching and unit-modulus S0','exact result in a model','real step; k>0; full-amplitude association only within established existence class'),
('low-energy','16.8','Uniform full-amplitude k→0 bound and radial scattering length','exact conditional theorem','bounded radial compact U; alpha<1; resonance cases explicitly excluded'),
('finite-channels','16.9','Finite Hermitian-channel contraction and velocity-weighted cross sections','exact conditional theorem plus detector model','N finite; bounded compact U; alphaN<1; incident open channel; nonthreshold E'),
('channel-optical','16.10','Multichannel optical identity; real-symmetric time-reversal reciprocity','exact conditional theorem','Hermitian U for conservation; real symmetric U for reciprocity'),
('coulomb-phase','16.11','Fixed-swave sharp-screened Coulomb logarithmic phase limit','exact conditional theorem','fixed k>0, real eta, sharpR→infinity, regular radial origin; not full angular result'),
('one-dimensional-jost','16.12','Ordered factorial construction and reflection/transmission flux','exact conditional theorem','bounded continuous real compact1DU; k>0; no small coupling required'),
('hydrogen-form-factors','16.13','Exact1s,2s,Cartesian2p integrals; their electrostatic first Born use','exact integrals plus formal first order','fixed proton; distinguishable projectile; no exchange/spin/ionization; no nonperturbative remainder'),
('hydrogen-total','16.14','Exact integration and controlled limits of hydrogen Born cross sections','exact within first-order model','fixed positive gap/mass ratio; retains speed weighting; not error bound for full atom'),
('born-angular-integral','unnumbered auxiliary','Angular free-wave endpoint asymptote with explicit inverse-radius-squared error','exact conditional estimate','azimuthal average h_n in C2 with uniform endpoint and derivative bounds; not normalized packets'),
('born-dipole-model','historical model','Conjugated original ray functional; cosine-integral evaluation and limitations','historical formal approximation plus exact evaluation within model','core excluded; ray replacement not identified with full3D scattering; Dba includes SI Coulomb factor'),
]
equations = re.findall(r'\\tag\{16\.(\d+)\}', text)
save('ch16-plan.json', {'chapter':'C16','title':"Born's scattering theory and the meaning of an amplitude",
     'author_status':'full draft awaiting distinct-model mathematics and history review',
     'author_model':'inherited runtime identity unavailable; do not invent model ID',
     'manuscript':'chapters/ch16.html','sha256':sha(html),'numbered_equations':equations,
     'prerequisites':[{'chapter':'C14','anchors':['projection-postulate','plancherel-theorem','spectral-evolution'],
                        'status':'actual proof bodies inspected; parent reports bounded mathematics pass'},
                       {'chapter':'C05','anchors':['relative','lab-angle','rutherford-law','single-scattering']},
                       {'chapter':'C13','anchor':'born-postulate'},
                       {'chapter':'C15','status':'not relied on; five hydrogen target functions verified explicitly'}],
     'results':[{'id':'C16-R'+str(i).zfill(2),'anchor':a,'label':b,'statement':c,'category':d,'hypotheses_and_limits':e,
                  'draft':'written','proof_review':'pending','history_review':'pending','acceptance':'not_self_accepted'}
                 for i,(a,b,c,d,e) in enumerate(claims,1)],
     'later_interfaces':[{'destination':'C17','anchor':'finite-channels','convention':'mathfrak f_ba=sqrt(kb/ka) f_ba',
                           'sent_to_owner':True}],
     'closed_source_obligations':[
        {'id':'C16-O01','task':'Acquire and inspect original German Born1926b','status':'closed author access/inspection: all25original pages viewed; independent history review pending','evidence':'ch16-original-extraction.json'},
        {'id':'C16-O07','task':'Inspect original Wentzel590–593','status':'closed author access/inspection: all4pages viewed; independent history review pending','evidence':'ch16-original-extraction.json'}],
     'open_obligations':[
        {'id':'C16-O02','destination':'expanded scattering bridge before general long-range claims','task':'Full exact angular Coulomb amplitude/forward distribution/general long-range operator normalization','status':'not proved; fixedswave theorem supplied'},
        {'id':'C16-O03','destination':'later scattering bridge','task':'General wave operators, packet preparation, asymptotic completeness beyond contraction model','status':'not claimed'},
        {'id':'C16-O04','destination':'C19 radiation/angular treatment and atomic scattering extension','task':'Polarimetric emission inference, exchange, continuum ionization and full target truncation control','status':'open; finite channel assumptions explicit'},
        {'id':'C16-O05','destination':'Born full-life portrait','task':'Substantial original-document life portrait separate from chapter aside','status':'required, not satisfied by section16.14'},
        {'id':'C16-O06','destination':'Born corpus audit across later assigned chapters','task':'Later probability/adiabatic/molecular/lattice and related corpus; selected references not complete lifetime oeuvre','status':'open bookwide'}],
     'source_ledger':'ch16-source-ledger.json','figures':'ch16-figure-manifest.json','numerics':'../code/ch16-results.json'})

figs = [
 {'id':'fig-ball','file':'ch16-ball.svg','purpose':'Diffraction shape of spherical-step Born transform',
  'equations':['16.18'],'inputs':{'ka':[.2,1,3,6],'angle_degrees':[0,180]},
  'normalization':'|fB|²/(g²a²)','limitation':'first Born shape; no empirical data'},
 {'id':'fig-low-energy','file':'ch16-low-energy.svg','purpose':'Exact radial test of weak-coupling approximation',
  'equations':['16.24','16.27','16.11'],'inputs':{'g_length':[0,1.8],'error_curve_g':.6,'ka':[.03,10]},
  'normalization':'as/a and |f0-f0B|/a','limitation':'right curve angular-average amplitude, not forward/full differential cross section'},
 {'id':'fig-hydrogen','file':'ch16-hydrogen.svg','purpose':'Integrated elastic/excitation Born cross sections with threshold speed factor',
  'equations':['16.52','16.53'],'inputs':{'mu_over_mt':1,'gamma_squared':1,'energy_over_gap':[.03,100]},
  'normalization':'sigma/(pi b²)','limitation':'distinguishable projectile, fixed proton, first order, no empirical accuracy claim'}]
for f in figs:
    f.update(sha256=sha(root/'figures'/f['file']),code='../code/ch16-compute.py',
             data_checks='../code/ch16-results.json',scientific_independent_review='pending',
             rendered_inspection='author viewed desktop figure screenshots; mobile opening and horizontal-figure access checked; final browser report ch16-validation.json')
save('ch16-figure-manifest.json', {'figures':figs})
print(json.dumps({'manuscript_sha256':sha(html),'equations':len(equations),'sources':len(sources),'results':len(claims),'figures':len(figs)}))
