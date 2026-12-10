"""Catalogue the actual HTML, research files and numerical outputs, without changing the chapter."""
from pathlib import Path
import json,re,hashlib
from bs4 import BeautifulSoup
B=Path(__file__).resolve().parents[1];P=B/'chapters/ch36.html';D=B/'research'
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def load(n):return json.loads((D/f'ch36-{n}.json').read_text('utf8'))
html=P.read_text('utf8'); s=BeautifulSoup(html,'html.parser')
r=load('results')
claims=[
('experiment','Kinematics only. Conservation leaves a circle, not only permutations.','K,E fixed, three equal masses, not all equal wave numbers','No inference of integrability by counting.','Y67,Y68'),
('contact','Semibounded self-adjoint periodic form and exact weak domain, jump equivalence for bounded smooth pieces.','Finite N,d, positive L, real c, periodic seams, whole torus norm.','No global piecewise H² theorem at multiple contacts.','LL,Y67'),
('line','Two-body full-line relative operator, flux coefficients and bound state.','Real c, p>0, center and separation decoupled.','Stationary waves are generalized states.','Mc,Y68'),
('chambers','Checked neighbor coefficients from value and derivative equations and larger permutation space.','Real distinct wave numbers, fixed statistics or label columns.','A plane-wave ansatz, not the full spectral theorem.','Y67,R'),
('yang-baxter','Rational identity, path-independent invertible exchanges.','Real regular data for unitarity, rational identity elsewhere.','No assertion of a nonzero wave at repeated labels.','Y67,Ba'),
('periodic','All periodic seams equivalent to simultaneous seed condition.','Finite sites and c positive, numerical labels attached to commuting eigenvalues.','Commuting finite family alone does not quantize k.','Y67,Ba'),
('nested','Sufficient nested product eigenvector including every replacement term.','Fermionic d=2, generic distinct finite spin parameters, nonzero vector, no singular ratios.','No general count of regular roots or reconstruction of singular ones.','Y67,R'),
('examples','One-minority spin basis, lowest pair branch, exact general norm.','Real distinct k, c positive. Ground proof for pair uses strict positivity.','The one-spin basis is at fixed k.','Y67,Mc'),
('limit','Unique real scalar solutions, centered scalar ground, exact thermodynamic equation and finite-size estimate.','Repulsive scalar sector N/L fixed; positive c.','No uniform claim at zero coupling and no imported completeness.','LL,V,YY'),
('fredholm','Conditional nested-density limit, unique L² solution at fixed supports, balanced continuum equation selected by mass.','Ordered consecutive centered regular solutions with uniformly converging strictly increasing bounded quantiles for finite B. Infinite B treated separately.','Does not justify the filling hypothesis, ground selection or B removal.','Y67,R'),
('history','All-single packet channel and transpose symmetry, isolated compound and Bethe chain, rational six-vertex transfer.','Real c with separated momentum support, attraction for cluster, regular kinematics and finite rows.','No all-cluster asymptotic completeness or elliptic eight-vertex solution.','Y68,Mc,B31,Ba'),
('problems','Seven solutions: even-N one minority, contact derivative, spectral defect, spin chain from row, joint limit, residual stability, cluster breakup.','As specified in individual problem statements.','Use the stated sectors and boundary conditions.','Y67,Ba'),
('sources','Conventions, scope and access trail.','Selected documentary access levels per reference.','Earlier and later related contributions remain individually open as specified.','B31,LL,Mc,G,Y67,Y68,YY,Ba,R,V')]
items=[]
for i,(anchor,claim,hyp,limit,refs) in enumerate(claims,1):
 h=s.find(id=anchor);assert h
 ids=[e['id'] for e in s.select('.equation') if e.find_previous('h2')==h]
 items.append(dict(id=f'C36-S{i:02}',anchor=anchor,heading=h.get_text(),claim=claim,hypotheses=hyp,boundary=limit,sources=refs,equations=ids,status='author proof or explicit scope statement; external reviews separate',proof='chapters/ch36.html#'+anchor))
eq=[dict(id=x['id'],formula=x.get_text(strip=True),section=x.find_previous('h2')['id'])for x in s.select('.equation')]
assert len(eq)==57 and [e['id']for e in eq]==[a for k in items for a in k['equations']]
sources=[dict(id=x['id'],note=x.get_text(' ',strip=True),urls=[a['href']for a in x.select('a[href]')])for x in s.select('li[id^=ref-]')]
local=[]
for key,pages,scope in [('bethe31','contents III-IV; 205,207-211,226,278 (separate correction)','original, printed 205 on PDF 219'),('gaudinreview','3,4,7–9,58','2013 v2 review, not the 1967 manuscript'),('baxter82','title/imprint, pp186–190 and 273','later book with 1989 imprint note'),('vandiej','2','2006 preprint, historical scope of scalar completeness'),('heckman','139','1997 opening summary only')]:
 f=B/f'sources/primary/ch36-{key}.pdf';local.append(dict(file=str(f.relative_to(B)),sha256=digest(f),images_examined=pages,scope=scope))
opens=[
('Y67','Westlake course PDF page-delimited extracted text four leaves ending with footnotes on 1315. Need visual collation, especially exact column layout and spin factors, plus (28) expansion, alternative representations and stated continuations.'),
('Y68','Publisher abstract and metadata only. Need full four printed pages, exact compound label conventions and their complete amplitudes. Equations 50–53 are independent selected results.'),
('LL/G','Primary image comparison both Bose installments, Gaudin note (4c) and thesis correction, and full excitation and attractive-root limits.'),
('Mc','Complete original McGuire and Flicker–Lieb paper calculations including minority asymptotics.'),
('Ba/YY','Full anisotropic chain trilogy, 1969 finite T gas and Baxter 1971–73 series. Technical comparison bounded to own later book and named identities.'),
('scope','Full nested spectral completeness, classification of strings, finite-density spin ground selection, finite-temperature root hypotheses, scattering with all compound channels, lattice full solution, Gu–Yang and wider integrable and quantum-field work remain outside proofs. This is a chapter scope statement, not a judgment that every item is open research.'),
('lives','Complete documentary and technical careers, correspondence and separate life portraits remain book obligations.')]
data=dict(chapter='C36',sha256=digest(P),status='author candidate; no independent acceptance implied',counts=dict(sections=len(s.select('h2')),words=len(s.get_text(' ',strip=True).split()),numbered=len(eq),solutions=len(s.select('details.solution')),math=html.count(r'\(')+html.count(r'\[')-2),dependencies={'ch19#exclusion':'antisymmetry a postulate','ch22#permutations':'finite group projectors','ch29#interactions':'bounded pair premise deliberately replaced','ch31#finite-fock':'finite orbital comparison, no import of continuum theorem','ch28#magnon':'exchange convention, chain recurrence rederived'},claims=items,equations=eq,notation=[(a.get_text(),a.find_next_sibling('dd').get_text())for a in s.select('dt')],bibliography=sources,local_original_or_support=local,remaining=[dict(id=f'C36-O{i:02}',topic=t,task=x,status='open book obligation')for i,(t,x)in enumerate(opens,1)],numerical=dict(file='ch36-results.json',sha=digest(D/'ch36-results.json'),model_checks=r['YBE'],total_nested=sum(a['checks']for a in r['nested']),nested_error=max(a['res']for a in r['nested']),figures=[{k:r[t][k]for k in ['file','sha']}for t in ['pair','roots']],units=r['units'],precision=r['precision'],tolerance=r['tolerance']),roles='Author checks only. Requested model gpt-6.2-astra, no runtime attestation. Root coordinates different-model mathematics and separate history reports.')
(D/'ch36-ledger.json').write_text(json.dumps(data,ensure_ascii=False,indent=2),'utf8')
print(data['sha256'],data['counts'])
