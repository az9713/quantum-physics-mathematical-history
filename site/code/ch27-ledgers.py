"""Record actual C27 author evidence and frozen hashes. Not an acceptance tool."""
from pathlib import Path
import hashlib,json,re
from bs4 import BeautifulSoup
BASE=Path(__file__).resolve().parents[1];ch=BASE/'chapters/ch27.html'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
html=ch.read_text(encoding='utf-8');soup=BeautifulSoup(html,'html.parser')
groups=[
 ('local-count',[1,2,3],'local-density model and exact algebra within that approximation','g complete internal states; quadratic nonrelativistic dispersion; local homogeneous phase count'),
 ('units-domain',[4,5,6],'exact domain and estimates','nonnegative rho in L1 intersection L5/3; finite mass; atomic units g2'),
 ('convexity',[7,8],'exact conditional lemmas','real signed L1 intersection L5/3 for Coulomb positivity; nonnegative L5/3 for uniform convexity'),
 ('existence',[9],'exact minimizer theorem','one point nucleus Z>0; finite relaxed mass boundN>=0; no external potentials'),
 ('euler-poisson',[10],'exact variational conditions','nonzero relaxed minimizer; multiplier lambda>=0; nonnegativity complementarity'),
 ('neutral-ions',[11],'exact radial and charge theorem','plain TF Coulomb coefficient1; finite mass; unique minimizer'),
 ('scaling',[12,13,14,15],'exact model scaling and radial reduction','fixed N/Z; nuclear origin; ion vs neutral endpoints distinguished'),
 ('origin-tail',[16,17,18,19],'exact endpoint and neutral-tail theorem','positive neutral screening solution from minimizer; finite origin slope; y infinity0'),
 ('energy-identity',[20,21],'exact functional virial and energy identities','admissible mass-preserving dilation; neutral equation for slope identity'),
 ('certified-shooting',[22,23],'controlled numerical enclosure method','positive-domain interval Taylor; initialx1e-6; interval30digits; coarse endpoints1.58,1.60 only'),
 ('spectral-model',[24,25,26,27],'exact geometric bounds and proved limit','bounded continuous external V on fixed cube; Dirichlet outer wall; hdimensionless; g positiveinteger'),
 ('exchange-gradient',[28,29,30],'exact homogeneous kernel calculation and gradient bound; local exchange remains approximation','spin-resolved continuum filled-ball kernel; finite Slater identity; H1 orbitals for gradientbound'),
 ('fermi-amaldi',[31],'modified density model','fixed electronnumberN>1; eta1-1/N; original acting vs totalfield distinction'),
 ('large-z-boundary',[32],'cited quantum theorem boundary, not proved here','neutralintegerZ; antisymmetric H1 spinors; fixednonrelativistic pointnucleus Hamiltonian'),
 ('angular-count',[33],'exact phase integral; historical angular-bin sampling approximation','neutralTFprofile; classicalL=k; halfintegerk anddk1 not exactquantumangularmomentum'),
 ('early-entropy',[34,35,36],'historical model reconstruction with controlled highT expansion','fixed-site quantizedsolid; diluteclassicalgas; macroscopic maximum forgasnumber'),
 ('identical-1924',[37,38],'exact assignment counting and fixed-q Stirling limit','artificial identical-particlecells; demonstrates prescriptionfailure, not physicalentropydependence'),
 ('rydberg',[39,40,41,42],'selected-orbital model; exact zeroenergyphase convergence; formal Riccati series','Z>1; neutralZ-1frozencore pluscharge1; no corepolarization; fullnegativeenergyasymptoticnotproved')]
claims=[]
for j,(anchor,eqs,category,assumptions) in enumerate(groups,1):
    node=soup.find(id=anchor);texts=[]
    for sib in node.next_siblings:
        if getattr(sib,'name',None)=='h2':break
        texts.append(sib.get_text(' ',strip=True) if hasattr(sib,'get_text') else str(sib))
    claims.append({'id':f'C27-R{j:02}','anchor':anchor,'category':category,'hypotheses_scope':assumptions,'equations':[f'27.{n}' for n in eqs],'actual_statement_and_argument':' '.join(texts),'author_status':'written and self-checked; independent review pending','independent_math':'pending','independent_history':'pending'})
equations=[{'id':f'C27-E{int(n):02}','number':f'27.{n}','tex':tex.strip()} for tex,n in re.findall(r'\\\[(.*?)\\tag\{27\.(\d+)\}\\\]',html,re.S)]
figs=[]
for p in sorted((BASE/'figures').glob('ch27-*.svg')):
    figs.append({'path':str(p.relative_to(BASE)),'sha256':sha(p),'author_data':'code/ch27-compute.py and code/ch27-results.json','actual_author_png_viewed':True,'independent_review':'pending','mobile':'local horizontal scroll retains1000px figure width; pagewidth390'})
sources=[]
for p in sorted((BASE/'sources/primary').glob('ch27-*.pdf')):
    if p.read_bytes()[:4]!=b'%PDF':continue
    sources.append({'path':str(p.relative_to(BASE)),'sha256':sha(p),'bytes':p.stat().st_size,'inspection':'exact passage/image limits in research/ch27-source-ledger.md; filepresence alone is not inspection'})
ledger={'chapter':'C27','actual_html_sha256':sha(ch),'results':claims,'equations':equations,'figures':figs,'source_files':sources,'notation_anchor':'notation','dependencies':['actual C14 tensor/spectral/Fourier/trace results','actual C15 repaired Hardy/radial/atomic-spectrum bridge','actual final C22 finite statistics and Fermi gas law'],'remaining':'research/ch27-remaining-obligations.md','acceptance':'pending independent distinct-model mathematics AND history review'}
(BASE/'research/ch27-ledger.json').write_text(json.dumps(ledger,indent=2),encoding='utf-8')
check=json.loads((BASE/'research/ch27-check-results.json').read_text())
manifest={'chapter':'C27','sha256':sha(ch),'sections':len(soup.select('h2')),'numbered_equations':len(equations),'solutions':len(soup.select('.problem details')),'figures':figs,'author_validation':check,'independent_acceptance':'not performed','code':[{'path':str(p.relative_to(BASE)),'sha256':sha(p)} for p in sorted((BASE/'code').glob('ch27-*.py'))]}
(BASE/'research/ch27-freeze-manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')
print(json.dumps({k:manifest[k] for k in ['sha256','sections','numbered_equations','solutions']},indent=2))
