# C26 frozen author draft for independent reviews

## Current repaired freeze

HTML SHA-256: 5a46c81bf7662dfd37beac7ba1bde5a1cccacdc3b57f617b64b6d37f79fdb9e2.

The initial mathematical review required material repairs. All consolidated and follow-up findings are addressed in research/ch26-repair-log.md. Current author validation has1053 MathJax containers,56 unique IDs,38 numbered equations,60 local links; no errors or document overflow at1440/390, no A4 display-equation overflow, and exact restoration of six solution states. The revised PDF has31pages. Added tests for signed displacements, the dipole counterexample, both degenerate coefficient mechanisms and non-Abelian transport are in code/ch26_repair_checks.py and research/ch26-repair-checks.json. All12legacycheckers pass at the repaired freeze; their limits remain explicit.

The revised hash has been sent to the independent mathematical reviewer for actual new-text recheck. Separate history review and explicit remaining source/corpus obligations are still required. Do not read the superseded initial check counts below as current acceptance.

## Superseded initial freeze

File: book/chapters/ch26.html

SHA-256: 56726bb553a04125e24f58b5e3cf887c4f3ad0d0f1d9daeabab1b4907a007678

18 sections, 38 numbered equations plus full electronic Schur eliminations through fourth order, 6 completely solved additional problems, 4 scientific SVGs.

State: author work ready for separate independent mathematical and historical reviews. This is not independent acceptance or a Born corpus-completeness claim. Only assigned C26 files were edited. Workspace is not a Git repository; no commit, deployment or shared production-file edit performed.

## Packet

- research/ch26-ledger.json: source/result/equation/notation/figure map, dependencies and limitations.
- research/ch26-remaining-obligations.md: explicit source and later-contribution obligations.
- research/ch26-source-manifest.json: source-master and inspected page-image hashes.
- research/ch26-born-oppenheimer1927.pdf: exact original pp. 457–484, extracted from legitimate Internet Archive issue. All 28 actual page images viewed.
- research/ch26-source-p457.png through ch26-source-p484.png, plus enlarged p. 478.
- research/ch26-berry1984.pdf: author-hosted original; actual images pp. 45–50 and57 inspected.
- code/ch26_compute.py and ch26-results.json: executed calculations, constants, environment, figure hashes.
- code/ch26_validate_figures.py and research/ch26-scientific-svg-checks.json: saved SVG vertices checked directly against equations, separate from plotting arrays.
- code/ch26_check.py and research/ch26-validation.json: desktop/mobile/MathJax/print/local-link checks.
- research/ch26-checkers.json: all12legacychecker results and tool-scope limits.
- Four figures: ch26-scales.svg, ch26-franck-condon.svg, ch26-crossing.svg, ch26-phase.svg.
- research/ch26-print-check.pdf: 27-page print test with solutions open.

All paths above are relative to book/.

## Mathematics to reconstruct independently

1. Finite-particle Coulomb domain bridge: pairwise Hardy, finite-dimensional Fourier multiplier/core, graph comparison and two nonreal ranges. Actual C15 stable anchors read. Repair owner reports revised hash c335dfa5543f7f0560b3a1de449b0f28daf5e3462881ff2240936e9cdc472e52, matching-hash recheck without material blocker; root controls C15 acceptance.
2. Exact electronic channels, continuous-spectrum caveat, local isolated finite projection proof, derivative-gap identity. Individual eigenvectors are never assumed differentiable at degeneracy.
3. Positive geometric potential, matrix connection and scalar/non-Abelian gauge signs for momentum minus A.
4. Original fourth-root hierarchy and complete ordered Schur coefficients K2, K3, K4(lambda2), particularly the energy-dependent term minus lambda2 times P L1 S² L1 P. Formal common-test-domain identities are distinct from convergent operator-norm expansions.
5. First-order equilibrium, second-order normal modes, third-order parity with explicit opposite-parity resonance counterexample. No blanket W3=0 theorem.
6. Fourth-order secular operator; all four cubic ladder transitions and quartic norm; electronic angular variance terms.
7. Normalized oscillator/rotor, whole-line versus physical radial half-line, isotope and probability-tail bounds. Tail smallness is not called an eigenvalue error bound.
8. Exact displaced-oscillator amplitudes, dominated generating integral and normalized Poisson weights. Overlap probability is distinct from complete observed intensity.
9. Rotating-equilibrium existence, unique local root and residual-controlled beta² expansion.
10. Finite-grid band theorem: global band-range gap, complete min–max proof, N ordered energy bounds, leakage for each eigenvector, direct Duhamel finite-time error. No continuum or arbitrary-time uniform theorem is claimed.
11. Normalized avoided crossing, derivatives, geometric scalar and gap-closure limitation.
12. Conical ring: half-integer nuclear boundary, periodic complex gauge, exact full two-component Fourier blocks, normalized eigenvectors, self-adjoint domain and two inverse-gap error bounds.
13. All six full solutions, especially resonance and the component-ratio numerical bound.

## Historical/source issues for separate review

- Joint coauthorship and Jordan acknowledgment: actual pp. 457–458. No private division of labor, friendship, motives or dialogue inferred.
- Original oscillator discrepancy: p. 478 (86)–(87) implies frequency 1/(2pi) times sqrt[(1/M1+1/M2)Vn'']; the next printed line and (89) contain 1/(4pi). Same printed factor on p. 483 (111). Read enlarged p.478 and p.483. No cause, unseen erratum or novelty asserted.
- Original p.480 explicitly qualifies its classical electronic angular substitution as needing a quantum check. The exact product-rule equation is retained; the substitution remains heuristic.
- Original reconstruction includes equilibrium, nuclear vibration, fourth-order rotation and vibrational corrections, successive dipole matrices and the alternative rotating diatomic equilibrium.
- Born–Heisenberg1924 original and Born–Hückel1923 full metadata/collation remain source obligations. Their full technical arguments are not claimed read.
- Born–Huang1954 verified edition metadata only; no retroattribution to1927.
- Born–Fock1928 and Born's earlier adiabatic paper are separate source obligations; neither supplies a bare proof here. Conflicting catalogue chronology remains unresolved explicitly.
- Molecular phase originals1963,1979 and1983erratum have verified metadata and stated access limits. Only Berry's controlling original pages were visually inspected. Model proofs do not depend on uncollated equations.
- Franck–Dymond coauthorship retained. The1927 Franck1925 reference differs from publisher1926 volume labeling; stated explicitly. Condon1926/1927 metadata verified, full collation open.
- Bethe's Göttingen account is retrospective, inspected web text pp176–178; AIP institutional context separate. Short episode does not discharge full-life portrait obligations.
- No Bose–Mukherjee microscopic carrier assertion introduced.

## Actual author checks

- Python3.13.5, NumPy2.2.6, SciPy1.16.0, Matplotlib3.9.3, SymPy1.14.0; deterministic float64 plus exact polynomial arithmetic.
- Constants match NIST2022CODATA: atomic mass constant1.66053906892e-27kg, electron mass9.1093837139e-31kg; exact SI h and e.
- 16 signed overlap integrals match normalized formulas. Stable omitted tails above v12: S0.2 gives1.0926815774623428e-19, S2 gives2.0734695813702573e-7.
- All21 low grid energies and eigenvector leakage ratios checked at four mass parameters, plus10fs finite-time comparison.
- At eta1, maximum computed energy error1.2300784631810724e-5eV below proved bound1.9026353298346387e-4eV. Numerical checks supplement the analytic proof.
- Avoided-crossing eigenvectors and residuals on3202points; four exact-ring angular indices checked.
- Saved SVG checks:26bars,36level-line vertices,6404electronic-energy vertices,3202coupling vertices,2402phase vertices. Vertex discrepancy below1.13e-5pt; maximum coupling midpoint discrepancy0.0391pt. Disabled plot simplification after finding about1.29pt distortion of the narrow coupling curve.
- All four actual final figures and desktop/mobile opening viewed; mobile left/right figure crops inspected. External SVGs fit viewBoxes, finite label boxes.
- Chrome159.0.8154.58 at1440/390:860rendered MathJax containers,0math/page errors, images loaded, no document overflow.
- 60local file/fragment links pass,50unique IDs,38consecutive numbered equations.
- All6solutions open at print; one initially open and five closed states restore exactly afterward. Selected actual print images viewed for elimination, source discrepancy, first and last solved problems.
- All12legacycheckers exit0. Limits: legacy checktex/checklt scan dollar delimiters and see0segments; ch26_check.py and MathJax check actual backslash math. Legacy SVG tools see no inline SVG; external data/browser checks cover saved SVGs. No anatomy/problem figures or Python listings exist.

## Next action

Root routes different-model mathematics and separate history reviews against this frozen hash. Do not change the manuscript while review is running. Repair findings and independently recheck substantive repairs before acceptance.


## Independent repaired-hash recheck received

Reviewer review_ch26_math reports a bounded mathematical pass on exact HTML hash5a46c81bf7662dfd37beac7ba1bde5a1cccacdc3b57f617b64b6d37f79fdb9e2. The final report at book/reviews/ch26-mathematics.md and independent evidence book/research/ch26-review-5a46c81b.json were read. The reviewer checked the actual new text, complementary-domain restrictions, full degenerate equations, dipole integrability, holonomy, source qualifications and original figures; the final independent run exited zero with matching hash before and after. All initial repair findings are resolved within that scope. Separate historical acceptance, original-publication completeness, biography and an unrestricted Coulomb approximation are not certified. HTML remains unchanged after this pass.
