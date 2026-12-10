from pathlib import Path
import json
p=Path('book/research/ch20-ledger.json');j=json.loads(p.read_text(encoding='utf8'))
j['status']='Substantively repaired after independent mathematics findings; awaiting final computation/rendering and independent recheck. Not accepted.'
j['notation']['kappa']='Signed angular integer; original Dirac signed j=κ after the explicit ρ2 Hamiltonian-basis conjugation; modern total j=|κ|−1/2.'
j['notation']['B43_crosswalk']='Original k=κ, radial μ=γ, n=n_r, N=n+μ=ν; original azimuthal μ=m_j−1/2. Source N is not polynomial degree.'
j['literal_source_discrepancies']=[x for x in j['literal_source_discrepancies'] if x['source']!='B43P255eq4.5']
j['literal_source_discrepancies'].append({'source':'B43 P255 mixed expressions and (4.4)–(4.5)','literal':'Right sides 2sqrt((N−l)(N+l+1)), 2sqrt((N+l)(N−l−1)), with source N=n+μ. Displayed left polynomial indices differ across expressions.','reconstruction':'Required overlaps T_n^μ T_(n−1)^(μ+1) and T_(n−1)^μ T_(n−2)^(μ+1) give exactly these right sides after μ≈l. Original journal collation of differing left indices remains open.','correction':'Earlier author factor-two criticism conflated N with n and a different overlap; removed after independent source-image review. No factor-two error is attributed to the right sides.'})
j['literal_source_discrepancies'].append({'source':'B39 P231 and P235','literal':'P231 writes spur C=spur S=μ then S=μI+λPQ. P235 determinant1 permits bilinear norm±1.','repair':'Modern scalar coefficient μ=trC/4; do not infer S special form from basis alone. Normalized orthogonal factors have bilinear norm+1, not merely determinant1.'})
for r in j['results']:
 if r['id']=='C20-R11':
  r['proof']='For qB≠0: explicit sign-dependent lowering sqrt(n), raising sqrt(n+1), invariant (N,spinτ)/(N−1,spin−τ) pairs and unpaired N0, exact Hermitian block matrices, cited preceding Hermite completeness, direct-integral domain/core proof.'
 if r['id']=='C20-R12':
  r['proof']='Associated Legendre norm recursion and signed ladders; coefficient-dot-product orthogonality; one-dimensional edges; σ·r anticommutator plus both highest-state components and explicit J_- propagation; exact radial equations.'
 if r['id']=='C20-R13':
  r['proof']='Nonresonant Frobenius branches on0<g<1/2, complete solid-harmonic dimension argument, weak radial projection on annuli and converse H1 cutoff estimate, Kummer termination plus exceptions, multiplicities4k/2n and disjoint principal intervals.'
 if r['id']=='C20-R15':
  r['proof']='Original D2 double-commutator decomposition and signed κ rules; finite angular/radial formulas; signed C± commutator proof; physical Hermitian spherical-field contraction, conjugate term and equal-detuning qualification.'
 if r['id']=='C20-R16':
  r['proof']='Exact three compressed entries; diagonal vs mixed normalization distinct; corrected source N/n crosswalk; two required Sonine overlaps; radial cross-term cancellation, bracket4N and leading −hbar c/M; n1 absent term removed before square root; original D2 field cancellation; finite eigenvalues, correct large-field intercept/slopes and symmetry-qualified omitted-sector conditions.'
 if r['id']=='C20-R17':
  r['proof']='Charge conjugation; real cosine-potential counterexample using normalized disjoint L2 momentum packets; finite-mode holes and massive-free infinite sum qualification; separately sourced historical sequence.'
j['repair_log']=[
'Landau sign, raising/lowering coefficients, pair labels, N0, qB≠0 and Hermite completeness corrected.',
'Norm wording, early rest-energy definition, perturbed spectral evolution, rescaled projector denominators and cutoff evolution norm bounds corrected.',
'Explicit SL2C→four-spinor lift homomorphism and null-family incidence added.',
'Weak H1 Fourier characterization, compact graph core, and Hardy-limit passage supplied.',
'Angular norm recursion, branch orthogonality, one-dimensional edges, signed product recurrence and σ·r phase proof supplied.',
'Coulomb nonresonance, weak separation, polynomial dimension, H1 converse cutoff, multiplicities and endpoint threshold qualifications supplied.',
'Original D1 radial elimination and D2 transpose-dual, coordinate selection/intensity, and field cancellation routes supplied.',
'Original Dirac angular j sign translated correctly after ρ2 Hamiltonian conjugation: old j=κ.',
'B43 source N=n+μ distinguished from polynomial n. False factor-two criticism removed; correct consecutive overlaps, n1 exception and terminal bracket derived.',
'Physical electric-dipole spherical contraction/conjugate and equal detuning supplied.',
'Large-field finite intercept and branch swap, symmetry-restricted omitted-sector gaps, L2 mixing counterexample and physical infinite sum assumptions corrected.'
]
j['independent_review']={'mathematics':'review_ch15_recheck supplied substantive findings; author repairs awaiting frozen recheck; actual model recorded by root','history':'separate root-routed history review remains required','acceptance':'not claimed'}
j['author_checks']['presentation']='Prior3250db3 freeze passed; revised rendering pending.'
j['author_checks']['computation']='Revised Landau and corrected Sonine checks added; execution pending.'
p.write_text(json.dumps(j,indent=2,ensure_ascii=False),encoding='utf8')
print('Review metadata corrected; false overlap source criticism removed.')
