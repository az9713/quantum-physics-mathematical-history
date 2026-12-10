"""Save C41 author result/source/equation/notation/figure/remaining ledgers."""
from pathlib import Path
from datetime import datetime,timezone
import re
import json
import hashlib
from bs4 import BeautifulSoup
R=Path(__file__).resolve().parents[1]
H=R/'chapters/ch41.html'
raw=H.read_text(encoding='utf-8')
doc=BeautifulSoup(raw,'html.parser')
sha=hashlib.sha256(H.read_bytes()).hexdigest()
def save(name,data):(R/f'research/ch41-{name}.json').write_text(json.dumps(data,indent=2,ensure_ascii=False),encoding='utf-8')
base={'chapter':'C41','manuscript_sha256':sha,'status':'author freeze; independent mathematics and history reviews pending','created_utc':datetime.now(timezone.utc).isoformat()}
results=[
('canonical','Canonical bracket and general closed-form inverse Jacobi','exact algebra; smooth nondegenerate closed form'),
('regular-constraints','Regular ideal lemma and restriction distinction','local inverse function theorem; regular gradients'),
('legendre-theorem','Local singular Legendre graph, connected fibers and projectable energy; EL equivalence','smooth constant Hessian rank, invertible principal block; reconstructed velocity in chosen connected chart and phase point on primary graph'),
('algorithm-theorem','Terminated consistency algorithm necessity and local sufficiency','spatial d_zPhi independent, constant multiplier rank, smooth admissible solved multiplier coefficients; coefficient vector field and substituted-Hamiltonian extra chi X_u distinguished; finite termination only with stated progress hypothesis'),
('irregular-example','Irregular secondary q squared can hide momentum condition','exact counterexample to regularity-free algorithm'),
('gauge-chain','First/second class local split, closure, linked primary/secondary generator','regular constant bracket rank; trajectory example does not refute every Dirac conjecture'),
('dirac-theorem','Reduced symplectic form, tangent Hamilton vectors, extension independence, neighborhood Dirac Jacobi','regular independent even second-class set; invertible C; full pullback and inverse-derivative cancellations'),
('dirac-bracket','First-class quotient descent and moving-surface evolution','smooth quotient submersion assumed; time-dependent second-class matrix invertible'),
('sphere','Full sphere constraint chain and multiplier fixing; brackets; angular momentum; great-circle dynamics','m,R>0; q.q=R squared and q.p=0; stationary branch separate'),
('sphere-quantum','Geometric momentum commutators and ordering shift; self-adjoint closures','scalar L2(S2,dOmega) chosen; C-infinity common invariant core; embedded Hamiltonian defined as closure of core sum by sandwich proof, no maximal-square-domain intersection claim; no unique quantization claim'),
('rotor-domain','Harmonic-polynomial decomposition/density and self-adjoint rotor domain','scalar rotor model; complete proof independent of unrepaired C15'),
('clock','Mass shell, reparametrization generator, moving-clock Dirac correction, energy branch','m>0, future timelike; negative action canonical covector p=-P; x0=c*t clock'),
('maxwell','Finite Fourier identities, primary/secondary Gauss, action gauge generator','finite symmetric reciprocal set including0; real periodic gauge parameters; SI free model'),
('transverse-projector','Coulomb second-class projector and explicit inverse','mean-zero inverse only; exact finite matrix proof'),
('coulomb','Test-function projection kernel, independent zero modes, polarization and oscillator decomposition','finite K, all L2 smearing legitimate via finite sums; zero frequency not an oscillator'),
('group-averaging','Trivial normalizable gauge kernel and positive translation-averaging quotient','Schwartz representatives, finite-dimensional noncompact translation group, selected flat physical inner product; Hamiltonian intertwining only absent/external time-only primary multipliers, variable-coefficient counterexample shown'),
('maxwell-domain','Physical Hamiltonian self-adjointness/core/evolution; no full ground vector','real diagonal multiplication on zero momentum times finite-mode boson occupations; explicit Hilbert membership plus energy-square integrability even K={0},M=0'),
('physical-states','Self-adjoint real smeared field observables','finite linear field model; multiplication/constant derivative domains; common Schwartz core'),
]
save('ledger',{**base,'audience':'advanced mathematics reader with little quantum mechanics/relativity','results':[{'anchor':a,'claim':b,'hypotheses_or_status':c,'author_analytic_proof':'in chapter','independent_review':'pending'} for a,b,c in results],'counts':{'sections':len(doc.select('h2')),'numbered_equations':43,'theorems':7,'complete_problems':len(doc.select('details.solution')),'quantitative_figures':3},'prerequisite_interfaces':{'C08':'#momentum,#fourmomentum: negative free action and physical future four-momentum; canonical covector sign explained here','C13':'#oscillator-ladder,#hermite-completeness,#separable-oscillators read: normalized complete finite tensor oscillator realization','C14':'#states,#plancherel-theorem,#spectral-evolution: probability postulates, Fourier unitarity, self-adjoint evolution; Stone converse not assumed','C29':'owner confirmed Fock± #fock-definition, #creators, #ccr-car, #number; frozen draft c90d919f925cdcf98940ecbc4c609cd92249bc4351e4f3a8979ba4b7ff4c7a3e reviews pending; finite transverse positive omega only'},'checks':'code/ch41-results.json; research/ch41-validation.json','full_corpus_complete':False})

equations=[]
for tex in re.findall(r'\\\[(.*?)\\\]',raw,re.S):
    t=re.search(r'\\tag\{(41\.\d+)\}',tex)
    if t:equations.append({'number':t.group(1),'tex':tex,'status':'proved identity or specified model definition in adjacent context; assumptions retained'})
save('equation-ledger',{**base,'equations':equations})
save('notation-ledger',{**base,'items':[{'symbol':tds[0].get_text(' ',strip=True),'meaning':tds[1].get_text(' ',strip=True)} for tr in doc.select('table tbody tr') if len(tds:=tr.select('td'))==2],'conventions':['omega=sum dq wedge dp; i_XF omega=dF; X_G F={F,G}; Poisson tensor=-Omega inverse','canonical particle covector p_mu=-physical P_mu because S=-mc proper length','Maxwell Pi=-epsilon0 E; scalar potential varphi; all finite classical coefficients real','quantum inner product conjugate-linear first; commutator identities on stated invariant cores','SI electromagnetic units; numerical figures dimensionless and separately normalized']})

acq=json.loads((R/'research/ch41-source-acquisition.json').read_text(encoding='utf-8'))
acq+=json.loads((R/'research/ch41-more-source-acquisition.json').read_text(encoding='utf-8'))
inspection={
'dirac1950-publisher':{'original_printed_pages':list(range(129,149)),'pdf_pages_viewed':list(range(1,21)),'technical_claims':'all20originalpageimages actually viewed; original Jacobi appendix147–148 included; first-order strong notation differs from modern open identity'},
'dirac1951-original':{'original_printed_pages':[1,13,14,15,16,20,21,22,23],'pdf_pages_viewed':[1,13,14,15,16,20,21,22,23],'technical_claims':'bounded controlling images for date/seminar, surface constraints and electromagnetic example; not all23images'},
'dirac1964-lecture1-ucsd':{'printed_pages':list(range(1,25)),'pdf_pages_viewed':list(range(1,14)),'technical_claims':'all13images viewed; detached scan of Lecture1 with pp1–24; primary/secondary terminology8/14, first-class closure18, physical-state conjecture23–24','edition_limit':'No title/copyright leaf.1964firstedition not established; remaining3lectures not inspected'},
'bergmann-brunings1949-reprint':{'original_printed_pages':[480],'pdf_pages_viewed':[3],'technical_claims':'original first folio reproduced in2018sourcebook, bounded authorship/date/program inspection only; reprint not original-edition asset'},
'dirac1950-sourcebook':{'pdf_pages_viewed':[],'technical_claims':'acquired but not used to replace original publisher scan; no image-inspection upgrade'},
}
for a in acq:a['actual_image_inspection']=inspection.get(a['id'],{'pdf_pages_viewed':[],'technical_claims':'none; access/metadata only'})
save('source-ledger',{**base,'acquisitions':acq,'bibliographic_metadata':[
{'source':'Dirac1933','title':'Homogeneous variables in classical dynamics','journal':'Proceedings of the Cambridge Philosophical Society29(1933)389–400','doi':'10.1017/S0305004100016431','technical_read':False},
{'source':'Dirac1949','title':'Forms of relativistic dynamics','journal':'Reviews of Modern Physics21(1949)392–399','doi':'10.1103/RevModPhys.21.392','technical_read':False},
{'source':'Dirac1958','journal':'Proceedings of the Royal Society A246(1958)326–332','doi':'10.1098/rspa.1958.0141','technical_read':False,'access':'two publisherPDF403; abstract/metadata only'},
{'source':'Anderson+Bergmann1951','journal':'Physical Review83(1951)1018–1025','doi':'10.1103/PhysRev.83.1018','received':'1951-05-07 publishermetadata','issue':'1951-09-01','technical_read':'publishedabstract only; PDF403; fullrange independentlycheckedCrossref'},
{'source':'Faddeev+Popov1967','title':'Feynman diagrams for the Yang-Mills field','journal':'Physics Letters B25(1967)29–30','doi':'10.1016/0370-2693(67)90067-6','technical_read':False},
{'source':'Becchi+Rouet+Stora1975','title':'Renormalization of the abelian Higgs-Kibble model','journal':'Communications in Mathematical Physics42(1975)127–162','doi':'10.1007/BF01614158','technical_read':'metadata/abstract only'},
{'source':'Becchi+Rouet+Stora1976','title':'Renormalization of gauge theories','journal':'Annals of Physics98(1976)287–321','doi':'10.1016/0003-4916(76)90156-1','technical_read':'metadata/abstract only'},
{'source':'Tyutin1975/2008','title':'Gauge Invariance in Field Theory and Statistical Physics in Operator Formalism','original':'Lebedevpreprint39(1975),originalRussiannotinspected','record':'https://arxiv.org/abs/0812.0580','edition':'2008depositv2correctstypos; notoriginalpublicationdate','technical_read':False}],
'rights':'Sources saved for research/inspection; chapter links originals rather than embedding archival page images. Public viewability is not asserted to grant republication rights.',
'historical_boundaries':['No private friendship/rivalry/motive asserted','Seminar dates and1951receipt taken from actual originalfirstfolios;1950paperbasedonfirsthalfofcourse,notfirsthalfofpaper','Dirac1950itself supplies algebraicJacobi proof; our geometric proof distinguished; originaleq35 c^T C=I andeq36 finalbracket[theta,eta] translatec=C^-T=-C^-1','Lecture1p8creditsBergmannprimaryterminology;p14introducessecondarywithoutrepeatingcredit','1964scan p23–24unproved physicalstate assertion distinguished from trajectory-generator counterexample','BRST/FPare later trails, not attributed to1950; no claim complete laterliterature']})

source_equations=[
{'chapter_anchor':'legendre-theorem','original':'Dirac1950pp130–132 eqs2–11','relationship':'original weakvariational energy/primaryequations; chapter supplies modern constant-rank/fiber localtheorem with explicitSchurcomplement andEL equivalence'},
{'chapter_anchor':'algorithm-theorem','original':'Dirac1950pp135–138 eqs22–33; Lecture1pp12–17 eqs1.20–1.35','relationship':'consistency alternatives/multipliers; chapter states regularity/progressassumptions and proves terminated tangency sufficiency'},
{'chapter_anchor':'gauge-chain','original':'Dirac1950p136eq26 andp141eq43; Lecture1p18eq1.36','relationship':'firstclassdefinition andclosure; chapter derives localsplit and trajectory/action generator test separately'},
{'chapter_anchor':'dirac-theorem','original':'Dirac1950pp138–139eqs34–38 andpp147–148eqs57–61','relationship':'originalnewbracket/Casimir/Jacobi appendix; chapter geometricpullback plusinverseclosed-form proof is modern reconstruction, not literal transcription'},
{'chapter_anchor':'clock','original':'Dirac1950pp134–135eqs18–21 homogeneous velocities','relationship':'modern workedmassiveparticle/negativeaction/movingclock example; no attribution of exactmodern formulas tooriginal'},
{'chapter_anchor':'maxwell','original':'Dirac1951pp20–23eqs85–100','relationship':'originalelectromagneticfirstclassconstraints/gaugeextension; chapter finiteperiodicmodel andfullactiongenerator/zero mode/domainproof are separatelyconstructed'},
{'chapter_anchor':'sphere-quantum','original':'Dirac1950pp145–146quantizationdiscussion','relationship':'originalexplicitorderingcaution; spheregeometricmomentum/rotordomain is modernworkedmodel, notcurvedspacelikehypersurfacelecture'},
{'chapter_anchor':'physical-states','original':'Dirac1951p23eq100','relationship':'originalformalwaveconstraints; chapter proves finite noncompactgaugekinematicalkernelzero and constructsphysicalinnerproduct; doesnotupgradeoriginalinfinitefieldstatement'}]
save('source-equation-map',{**base,'items':source_equations})

data=json.loads((R/'code/ch41-results.json').read_text(encoding='utf-8'))
save('figure-manifest',{**base,'generator':'code/ch41-compute.py','results':'code/ch41-results.json','environment':data['environment'],'precision':data['precision'],'tolerance':data['tolerance'],'figures':[{**f,'inspection':'actual HTML-host render viewed at1440and390; mobileleft/right scroll captures saved; standaloneSVGviewBoxgeometry checked','source':'equation-derived, no empirical data','units':data['units']} for f in data['figures']],'scopes':{'legendre':'L=(v1+q1v2)^2/2,q1=1,w=-1,0,1; primary graph beforesecondary','sphere':'m=R=1,q0=(1,0,0),p0=(0,.6,.8),721times0–2pi;3Dcoordinatesnotdecorativeellipse','projector':'exact I-kkT/k2,kparallel(1,2,2),fractionannotations,colorlimits[-1,1]'}})
remaining=[
('C41-O01','Original full1964edition and remaining3lectures','C41 documentary supplement; root integration queue','detachedLecture1only; identity/technical claims beyondreadscope remain open'),
('C41-O02','1958original directconsistency paper','C41 documentary supplement; root integration queue','two publicpublisher routes403; not used as a technical proof'),
('C41-O03','Full Bergmann/Brunings/Anderson contemporary program and precursors','C41 historical supplement; root integration queue','first1949folio via2018facsimile and1951abstract only; no completecompetingcorpusclaim'),
('C41-O04','Arbitraryspacelike surfaces/gravity/globalgauge topology and anomalies','C41 advanced supplement / future gravity and gauge chapters; root to assign','currentfinite/localtheorems do not settle these'),
('C41-O05','Continuum free quantum fields, locality and relativistic limits','C42 author interface; root routes ownership','finiteKcutoffproof supplies positive transverseoscillators,notcontinuum locality'),
('C41-O06','BRST/FPoriginaltechnicalcorpus and interacting4DQFT existence','latergauge-fieldchapters and explicit openproblem ledger; root integration','laterchronologyonly; nointeracting4DQFTexistenceclaim'),
('C41-O07','Dirac full-life documentaryportrait and unclosed quantumrelevantcontributions','Dirac life dossier and root corpus audit','chapterseminarparagraph doesnotfulfillfullbiography'),
]
save('remaining-obligations',{**base,'full_corpus_complete':False,'items':[{'id':a,'task':b,'destination':c,'status':d} for a,b,c,d in remaining]})
print(json.dumps({'sha256':sha,'results':len(results),'equations':len(equations),'word_count':len(doc.get_text(' ',strip=True).split()),'saved_ledgers':6},indent=2))
