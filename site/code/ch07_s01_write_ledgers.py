from pathlib import Path
import json,hashlib
root=Path('.')
source_path=root/'book/research/ch07-s01-source-ledger.json'
source=json.loads(source_path.read_text(encoding='utf-8'))
source['status']='author source inspection complete; chapter mathematical reconstruction complete; independent Terra review pending'
source['historical_relations'].append('Bose p. 625 cites Sommerfeld alone; the Sommerfeld bibliography lists the 1919 series-spectrum paper as Sommerfeld and W. Kossel, Verhandlungen der Deutschen Physikalischen Gesellschaft 21 (1919), 240–259. This is bibliographic reconciliation only; that original paper was not technically inspected.')
source['metadata_checks']={'sommerfeld_bibliography_url':'https://sommerfeld.userweb.mwn.de/WWW/AS_Bib1.html','specific_entry':'Sommerfeld, Arnold; Kossel, W.: Auswahlprinzip und Verschiebungssatz bei Serienspektren; Verhandlungen der Deutschen Physikalischen Gesellschaft, vol. 21 (1919), pp. 240–259.','access_status':'HTML bibliography entry inspected; underlying 1919 paper not inspected.','publisher_doi_record':'https://www.tandfonline.com/doi/abs/10.1080/14786441108636167','publisher_record_access':'Publisher page retrieval was unavailable during this review; article metadata and technical claims are taken from the original bound-volume scan. Internet Archive metadata/scan provided the local primary source.'}
source_path.write_text(json.dumps(source,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

E={
'contribution':'C07-S01 / BOSE-O02','status':'author derivations complete; independent review pending','chapter':'book/chapters/ch07-s01.html',
'equations':[
{'id':'7.S1.1-3','topic':'Frozen-core multipole model','result':'V=-Ze²/r+e²Σ|r-r_s|⁻¹; far-field monopole -e²/r plus dipole eL_d cosθ/r²; D=2m_e eL_d.','evidence':'Multipole expansion shown in chapter; original Bose p. 620 visibly checked; retains only a fixed dipole and net Coulomb charge.'},
{'id':'7.S1.4-6','topic':'Hamilton–Jacobi separation','result':'S=-Et+S_r+S_θ+c₁φ; p_θ²+c₁²/sin²θ+D cosθ=c₂; r²p_r²=-m_eWr²+2m_e e²r-c₂.','evidence':'Derivation from the stated point-particle Hamiltonian; Bose original p. 621 and p. 622 checked.'},
{'id':'7.S1.7','topic':'Full-cycle actions','result':'Jφ=2πc₁; Jθ=2∫pθdθ; Jr=2∫p_rdr over each allowed cycle.','evidence':'Positive momentum branches and turning interval endpoints specified.'},
{'id':'7.S1.8-11','topic':'Radial and polar turning points','result':'r±=(e²±sqrt(e⁴-Wc₂/m_e))/W with 0<Wc₂<m_e e⁴; P(x)=(c₂-Dx)(1-x²)-c₁²; for D>0 and a nondegenerate band, -1<x_-<x_+<1<x₃.','evidence':'Discriminant, root signs, allowed intervals and cubic factorization derived; source scan pp. 621–622 checked.'},
{'id':'7.S1.12-14','topic':'Exact radial action','result':'Jr=2π(e²sqrt(m_e/W)-sqrt(c₂)); derivation by quadratic factorization and tangent half-angle integral.','evidence':'Closed form analytically derived; high-precision quadrature comparison in ch07-s01-check-output.json.'},
{'id':'7.S1.15-20','topic':'Exact angular action','result':'Iθ=∫sqrt(P)/(1-x²)dx; complete K,E,Π reduction with explicitly defined parameter/characteristics and constants F₀,F_x,F±.','evidence':'Factorization and substitution x=x_-+Δsin²u yield each integral; direct 50-digit comparison with quadrature is recorded. Bose pp. 622–624 visually checked.'},
{'id':'7.S1.21-23','topic':'Coulomb limit and energy','result':'At D=0, Jθ=2π(sqrt(c₂)-c₁), Jr=2π(e²sqrt(m_e/W)-sqrt(c₂)); with the historical postulate Ji=n_i h, E=-m_e e⁴/[2ħ²(nr+nθ+nφ)²].','evidence':'Endpoint/substitution evaluation supplied. Quantization rule labeled historical, not a classical or modern theorem.'},
{'id':'7.S1.24-28','topic':'Small-dipole action expansion','result':'Jθ/(2π)=sqrt(c₂)-c₁+D²(3c₁²-c₂)/(16c₂^(5/2))+R; fixed ρ=c₁/sqrt(c₂) in (0,1), |D|/c₂≤η₀(ρ), |R|≤Cρ,η₀D⁴/c₂^(7/2).','evidence':'Action-angle expansion rederived; analyticity and D↔-D symmetry justify finite O(D⁴) bound on compact nondegenerate branch. No numerical bound on C claimed.'},
{'id':'7.S1.29-31','topic':'Old-action term shift','result':'α=D²/(16ħ⁴); y=N_a+α/N_a³(1-3nφ²/N_a²)+O(α²); leading denominator shift δ is constant in n_r at fixed dipole/angular labels.','evidence':'First-order implicit expansion; explicitly distinguished from Ritz’s empirical m⁻² term.'}
]}
(root/'book/research/ch07-s01-equation-ledger.json').write_text(json.dumps(E,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

C={'contribution':'C07-S01 / BOSE-O02','status':'author claim map; independent historical review pending','claims':[
{'id':'H1','claim':'Original title and author byline; publisher indexes Satyendra Nath Basu; later archive form S. N. Bose is used while original form is retained.','support':'Original scan p. 619, image book/research/ch07-s01-original-pm-page-631.png; publisher record metadata; S. N. Bose National Centre archive.','inspection':'Original p. 619 visually inspected; archive nomenclature checked as metadata/context.'},
{'id':'H2','claim':'Philosophical Magazine Sixth Series vol. 40, issue 239, pp. 619–627, November 1920; no exact receipt day claimed.','support':'Original volume contents scan p. 10 and article p. 619; article pages 619–627 correspond local scan pp. 631–639.','inspection':'Contents and all nine article pages visually inspected. Primary scan SHA-256 in source ledger.'},
{'id':'H3','claim':'Publisher’s online publication date is digitization metadata, not a 1920 event.','support':'Publisher record’s online date, contrasted with original bound-volume issue designation.','inspection':'Metadata-level distinction; no date of receipt inferred.'},
{'id':'H4','claim':'Bose p. 619 states empirical term form ν=N/(m_s+α+β/m_s²)²; p. 625 compares Rydberg and Ritz forms.','support':'Original pp. 619 and 625; local scan pp. 631 and 637.','inspection':'Both original page images visually inspected; not inferred from OCR.'},
{'id':'H5','claim':'Bose cites Bohr (July 1913), Sommerfeld (Annalen der Physik 51, 1916), Sommerfeld/Kossel (1919 series-spectrum paper), and Landé (Phys. Zeit. 1919).','support':'Bose original pp. 619, 625–626; Sommerfeld bibliography entry at https://sommerfeld.userweb.mwn.de/WWW/AS_Bib1.html.','inspection':'Bose citation text visually inspected. Sommerfeld/Kossel coauthor, title and pages verified in bibliography only; 1919 paper not technically inspected. Landé item remains unidentified.'},
{'id':'H6','claim':'The scanned p. 626 footnote says Landé 1919, while the shared corpus audit says 1909.','support':'Original p. 626 scan and book/research/bose-corpus-audit.md.','inspection':'Original page image visually inspected; supplement follows original. Shared audit not edited.'},
{'id':'H7','claim':'Bose calls the result qualitative, notes uncertainty in dipole strength and says a simple dipole term cannot exactly represent a real core; p. 627 conjectures that L may vary with radial quantum number.','support':'Original pp. 626–627, local scan pp. 638–639.','inspection':'Both page images visually inspected. No fit or actual-core parameter inferred.'},
{'id':'H8','claim':'The source records published citations and a Calcutta university affiliation; it establishes no personal collaboration, mentorship, friendship or private correspondence.','support':'Original title/byline and cited references; no letters/lab records in this source packet.','inspection':'Affiliation/byline visually inspected; personal-network negative is bounded to sources reviewed.'},
{'id':'H9','claim':'The bound outer-electron model is a controlled simplification, not an exact many-electron atomic potential or an empirical fit.','support':'The multipole approximation derived in this supplement and Bose’s own caveats on original p. 626.','inspection':'Mathematical model reconstruction plus original-page caveat; no spectral dataset was fit.'}
]}
(root/'book/research/ch07-s01-claim-ledger.json').write_text(json.dumps(C,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

N={'contribution':'C07-S01 / BOSE-O02','status':'author notation map; review pending','units':'Gaussian electrostatic units in derivations; h has units of action; ℏ=h/(2π).',
'notation':[
{'symbol':'e','meaning':'Positive magnitude of electron charge; active electron charge is -e.'},
{'symbol':'m_e','meaning':'Electron mass; fixed nucleus/core model unless reduced-mass refinement explicitly noted.'},
{'symbol':'Z','meaning':'Nuclear charge in units of e; Z-1 inner electrons give leading residual monopole charge +e.'},
{'symbol':'Z_c','meaning':'General residual central charge in units of e; Coulomb formulas replace e² by Z_c e².'},
{'symbol':'L_d','meaning':'Signed axial core dipole strength e Σ_s z_s, with orientation chosen nonnegative; Bose’s parameter L, not angular momentum.'},
{'symbol':'D','meaning':'2m_e e L_d; angular separation parameter with dimensions of action squared.'},
{'symbol':'E,W','meaning':'Total classical energy E=-W/2 and positive bound parameter W.'},
{'symbol':'c_1,c_2','meaning':'Azimuthal momentum (action units) and angular separation constant (action-squared units). Choose c_1≥0 by axis orientation.'},
{'symbol':'Jφ,Jθ,Jr','meaning':'Full cycle actions in azimuth, polar and radial coordinates.'},
{'symbol':'x,P(x),x±,x₃','meaning':'cosθ; polar squared-momentum cubic; the two physical turning roots and the third cubic root.'},
{'symbol':'r±','meaning':'Positive roots of Q(r)=0 for a noncolliding bound radial branch.'},
{'symbol':'nφ,nθ,nr','meaning':'Nonnegative integers assigned by the historical action rule; correspond to Bose n₁,n₂,n₃ and are not asserted to be modern quantum numbers.'},
{'symbol':'α,δ','meaning':'Dimensionless dipole perturbation α=D²/(16ℏ⁴) and leading angular-label-dependent term shift δ; δ is not a measured quantum defect.'},
{'symbol':'K(m), E(m), Π(n,m)','meaning':'Complete elliptic integrals in parameter convention, defined by their integral representations in equation 7.S1.16.'}
]}
(root/'book/research/ch07-s01-notation-ledger.json').write_text(json.dumps(N,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

R={'contribution':'C07-S01 / BOSE-O02','status':'author freeze candidate; acceptance pending independent Terra review','open_items':[
{'id':'R1','item':'Independent Terra mathematics and history review and repair-response pass.','status':'OPEN','scope':'No acceptance or PASS is claimed by the author freeze.'},
{'id':'R2','item':'The small-D remainder bound defines a finite derivative supremum but gives no numeric constant Cρ,η₀.','status':'BOUNDED','scope':'Uniform only for fixed ρ∈(0,1) on a compact nondegenerate branch; not near degenerate turning points.'},
{'id':'R3','item':'No empirical line dataset, independent fitted L_d, or validated atomic core is supplied.','status':'LIMITATION','scope':'All energy shifts are conditional model consequences, not measured term values.'},
{'id':'R4','item':'Bose cites Bohr 1913, Sommerfeld 1916, Sommerfeld/Kossel 1919, and Landé 1919; underlying papers were not technically collated here.','status':'OPEN SOURCE TRAIL','scope':'Sommerfeld/Kossel metadata reconciled from bibliography only; Landé item cannot be uniquely identified from Bose’s abbreviated footnote.'},
{'id':'R5','item':'The source packet contains no Bose correspondence, laboratory records, or evidence of private scientific relationships.','status':'LIMITATION','scope':'No personal contact, mentorship, friendship or influence claim is made.'},
{'id':'R6','item':'The Bose corpus audit remains broader than this C07-S01 contribution.','status':'OPEN','scope':'Other independent papers, translations, addresses, later reception and uncollected records remain outside scope.'},
{'id':'R7','item':'Publisher page retrieval is unavailable in this review; technical source access is the public-domain original bound-volume scan.','status':'LIMITATION','scope':'Publisher metadata are not used as a substitute for visually inspected original pages.'}
],
'primary_pages_visually_inspected':['Original bound journal volume contents scan p. 10','Bose original printed pp. 619–627 (local scan PDF pp. 631–639)'],
'secondary_pages_visually_inspected':['Collected scientific papers reprint pp. 86–94; cross-check only, not treated as original publication'],
'metadata_only':['DOI/publisher record','Sommerfeld bibliography entry for Sommerfeld and Kossel 1919 paper'],
'not_inspected':['Underlying Bohr 1913, Sommerfeld 1916, Sommerfeld/Kossel 1919 and Landé item','Bose correspondence and laboratory records','Independent empirical spectral data']}
(root/'book/research/ch07-s01-remaining-ledger.json').write_text(json.dumps(R,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

chapter=root/'book/chapters/ch07-s01.html'
freeze={'contribution':'C07-S01 / BOSE-O02','status':'author freeze candidate; independent acceptance pending','author_model':'gpt-6-luna','chapter_sha256':hashlib.sha256(chapter.read_bytes()).hexdigest(),'owned_files':['book/chapters/ch07-s01.html','book/code/ch07_s01_checks_and_figure.py','book/code/ch07_s01_browser_check.py','book/code/ch07_s01_inline_math.py','book/figures/ch07-s01-turning-points.svg','book/research/ch07-s01-source-ledger.json','book/research/ch07-s01-equation-ledger.json','book/research/ch07-s01-claim-ledger.json','book/research/ch07-s01-notation-ledger.json','book/research/ch07-s01-remaining-ledger.json','book/research/ch07-s01-check-output.json','book/research/ch07-s01-figure-data.json','book/research/ch07-s01-browser-check.json','book/research/ch07-s01-print-check.pdf'],'checks':['All nine original Bose article page images and original volume contents page visually inspected; original volume SHA-256 retained in source ledger.','50-digit angular elliptic action independently compared with quadrature; 50-digit radial action compared with closed form; Coulomb limit and small-D sample checks recorded.','Reader checks run at 1440 and 390 CSS px; no horizontal document overflow, broken local links/images, console errors, raw math delimiters, or MathJax merror nodes.','A4 print exported to 12 pages after removing a redundant source note that had isolated an almost-empty last page; first, middle and final pages visually inspected.'],'not_claimed':['Independent Terra review/acceptance','Empirical validation of an atomic core or spectral term shift','Technical inspection of cited papers other than Bose 1920']}
(root/'book/research/ch07-s01-author-freeze.json').write_text(json.dumps(freeze,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('ledgers written; chapter SHA-256',freeze['chapter_sha256'])
