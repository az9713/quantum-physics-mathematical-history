# C41 author freeze and independent-review handoff

Manuscript: `book/chapters/ch41.html`

Current repaired SHA256: `58eb3a03d66145c884e7e81961aadbe8e60e9a341aae7f2aa0cd5d089ab9c2e3`.

Substantive repair/recheck delta: `book/research/ch41-mathematics-repair-response.md`. Initial author freeze was `302755167b614838d78694b477c64add6981259e46af9979be35232bd09aecd6`; historian repaired its course-footnote and Bergmann wording at `6c86010c5bb83d814ca83080d33224e776981df69c4a4bfcc11ac619b4a3ea2f`. Current author repair preserves that history and resolves the independent mathematics findings. Current counts are10,395 whitespace text/TeX words and867MathJax containers; other numbered result/problem/figure counts unchanged. Final validation and all ledgers now match the current repaired hash; three SVG hashes unchanged. Independent substantive mathematics and documentary delta rechecks are requested, not self-accepted.

Status: complete **author draft**, frozen for distinct-model mathematics AND history review. Author checks are not independent acceptance. No full Dirac corpus or full biography completion claim. Do not edit other chapters/shared files. C16 was not edited during C41 work; root was notified its current bytes had changed externally from its earlier review freeze.

## Manuscript and mathematical scope

15 sections, 18 result ledger entries, 43 numbered equations, 7 numbered theorems, 7 full problems/solutions, 3 quantitative SVGs; 9,671 whitespace text/TeX words by BeautifulSoup text extraction. Scope is rigorous local regular constrained mechanics plus an exact finite periodic free Maxwell model and specified quantum realizations.

Read all main-body and solution arguments, especially:

- `#canonical`: general closed-two-form inverse Jacobi, sign convention omega=sum dq wedge dp, i_XF omega=dF, X_G F={F,G}; all second derivative cancellations.
- `#legendre-theorem`: constant Hessian rank, principal block/Schur complement, connected local fibers, projectable energy, exact local EL/Hamilton equivalence. IFT is used explicitly, not a global fiber/quotient theorem.
- `#algorithm-theorem`: stage multiplier ranks and pivot elimination, finite-progress hypothesis, sufficiency through regular ideal lemma and homogeneous ODE. Irregular q-squared counterexample and Problem41.1 require regular replacement; no unconditional termination claim.
- `#gauge-chain`: first-class split and closure; L=(q1dot-q2)^2/2 demonstrates linked epsilon and epsilon-dot for full trajectory/action generator. It is explicitly not claimed to refute all formulations of Dirac's physical-state conjecture.
- `#dirac-theorem`: nondegenerate pulled-back symplectic form, tangent vector, extension independence, six embedding-derivative cancellations, inverse-form Jacobi, nearby level leaves for full neighborhood bracket. Moving constraints retain the extra chi_t term, eq41.17.
- `#sphere`: all four constraint stages including p_lambda and multiplier fixing, nested reductions, all brackets and angular momentum, exact great-circle solution including stationary branch.
- `#sphere-quantum`, `#rotor-domain`: tangent momentum divergence/commutators/ordering, explicit L-squared derivative cancellation, harmonic-polynomial decomposition/density and diagonal self-adjoint domain; complete-flow deficiency argument for momenta and angular momentum. Scalar rotor and embedded momenta differ only by a stated constant; no unique-quantization assertion and no reliance on unrepaired C15.
- `#clock`: canonical p_mu=-physical P_mu from chosen negative action, future p0<0, mass shell, moving x0=c*t gauge, correction yielding velocity c^2 p/E. Massive m>0 branch only.
- `#maxwell`: finite real Fourier derivatives, exact periodic identities, Hessian rank, primary pi_varphi and mean-zero secondary Gauss, full gauge generator with time-linked coefficients.
- `#transverse-projector`, `#coulomb`: mean-zero inverse only, Coulomb consistency and scalar-potential gauge, full constant matrix Dirac projector; test-function finite kernel; periodic real gauge group and independent three uniform free pairs. No large compact-U(1) identification or nontrivial magnetic bundle sector assumed.
- `#group-averaging`, `#maxwell-domain`: normalizable kinematic gauge kernel is zero; flat translation averaging on Schwartz gives quotient physical L2; finite positive-frequency oscillators use actual C13/C29 interfaces; zero modes are separate free L2(R3). Hamiltonian self-adjoint domain, invariant graph core, exact phase evolution, no normalizable full ground state, and real smeared field observable domains. No interacting4DQFT existence claim.

## Durable ledgers and executed evidence

- `research/ch41-ledger.json`: result/hypothesis/prerequisite interface inventory.
- `research/ch41-equation-ledger.json`: all43 numbered TeX equations.
- `research/ch41-notation-ledger.json`: notation and sign/units conventions.
- `research/ch41-source-ledger.json`: original/reprint/catalogue/abstract access and actual-image limits.
- `research/ch41-source-equation-map.json`: exact source pages/equations versus modern reconstruction.
- `research/ch41-remaining-obligations.json`: explicit root-routed original-source, gravity/continuum/BRST/life/corpus obligations.
- `research/ch41-figure-manifest.json`: equation definitions/units/precision/geometry/checksums/inspection.
- `code/ch41-compute.py`, `code/ch41-results.json`: executed exact symbolic and quantitative checks.
- `code/ch41-validate.py`, `research/ch41-validation.json`: executed final browser/static/print/SVG checks at frozen hash.
- `code/ch41-sources.py`, `code/ch41-more-sources.py`, acquisition JSONs: reproducible fetch paths and honest403/nonPDF failures.
- `code/ch41-ledgers.py`: only supporting metadata generation; chapter prose was written directly in HTML.

Symbolic exact residual zero: sphere Dirac brackets/Casimirs and all20 coordinate Jacobi triples; nonlinear second-class example C12=1+2q1^2 and all four coordinate Jacobi triples; sphere differential ordering/commutator identities on7 test polynomials modulo n.n-1. These diagnostics support, not replace, general analytical proofs.

Binary64 checks at tolerance2e-12: sphere radius/tangency/momentum residual2.220446049250313e-16; Maxwell projector idempotence/symmetry/divergence residual1.1102230246251565e-16; finite Fourier grid quadrature orthonormality1.5756704133246665e-15. Numerical sample L=2pi,Kplus={(1,0,0),(1,2,2)}, scalar d=5, reduced phase dimension22; correct uniform sector retained.

Three final SVG hashes:

- `figures/ch41-legendre.svg`: `839d0c0bfdc297511364899dacfdbbc292d8238c330d53059fa17a2f817d57f9`
- `figures/ch41-sphere.svg`: `920d247bbf40c4316375c2e1783e4702c604a339314797da5819bf909bfb2c69`
- `figures/ch41-projector.svg`: `0d049de6f301446ba40e6dd1b3eff6e0c51fd9a8c6dc06c103202f0ef55af1ca`

All actual HTML-host figure images viewed at1440 and390, including right-scroll mobile captures; opening mobile viewed after Unicode repair. Wide figures scroll locally under book CSS while document width fits. Standalone SVG bounding-box checks pass (1-point glyph tolerance; actual labels visually present). Initial direct standalone full-page bitmap call timed out after fonts loaded; changed to already-successful HTML-host element screenshots, kept SVG geometry checks. No concealed test failure.

Final Chrome159.0.8154.58: widths1440/390, document widths exactly1440/390,806 MathJax containers,no MathJax/page errors,all images loaded,all local files/anchors valid. Print `research/ch41-print-check.pdf`: seven solutions all open at print, original mixed `[true,false,false,false,false,false,false]` states restored afterward. 43 consecutive tags,44 unique IDs, no control characters or detected mojibake.

## Actual source inspection and limits

- **Dirac1950 original publisher scan**,20pages129–148: all20page images actually viewed, including original algebraic Jacobi appendix147–148. PDF `research/ch41-sources/dirac1950-publisher.pdf`, SHA `b773fa228467c055f624d1e0d628ffe582469a924e0ee9a56276e8a55e93d4d6`. Strong/weak originalfirst-order convention distinguished from our modern identity/restriction convention.
- **Dirac1951 original publisher scan**,23pages1–23: actual controlling images1,13–16,20–23 viewed; not all23images. PDF `research/ch41-sources/dirac1951-original.pdf`, SHA `9ebd37a3d0ec76a318f1862d0ec6f68865f11b09ef6152ec4e3c2dbb887f3a70`. Page1 gives receipt2Aug1950 and Vancouver1949lectures. Page23 explicitly describes enlarged Hamiltonian not derivable from action density; do not present fullactiongenerator as literal originalformula.
- **Detached Lecture1 scan**,public UCSD2016course: all13PDFimages, printed1–24, viewed. PDF `research/ch41-sources/dirac1964-lecture1-ucsd.pdf`, SHA `3b77f0a05220142e92f55b2a325a81e69c32af8a7ee23e285e8fd11037f8ac27`. P8 credits Bergmann primary terminology; P14 introduces secondary terminology; p18firstclassclosure; pp23–24explicit unprovedphysicalstate generalization. No title/copyrightleaf, so1964firstedition identity unverified. Remaining3lectures not technically inspected. Catalogues separately establish1964 v+87 and2001Doverfacsimile, not technical content. Parent informed access gap.
- **Bergmann–Brunings1949**,originalpublisherPDF403; original folio480 actually viewed within separately labeled2018Blum/Rickles sourcebook facsimile, PDFp3 only. Originalauthors andJuly1949header verified. No adoption of its complete formal quantization as theorem.
- **Anderson–Bergmann1951**,publishermetadata/abstract only; PDF403. Full range1018–1025 verified from Crossref/INSPIRE, receipt7May1951 andissue1Sept1951 frompublisher. Bibliography flags technical limit.
- **Dirac1958**,twoRoyalSocietyPDF403. Abstract/metadata only, explicit remaining C41 documentary task.
- **1933/1949precursors**,1950reference list actually viewed, metadata checked;1933request returnedHTML notPDF, no technical inspection upgrade.
- **Later Faddeev–Popov/Becchi–Rouet–Stora/Tyutin trail**,metadata/abstract only and clearly later;2008Tyutin corrected deposit distinct from1975preprint. Not claimed complete later corpus or originalRussian text read.
- No archival images embedded in the chapter. Source assets support review; public viewability is not asserted to grant republication rights.

## Cross-chapter interfaces

C29 owner supplied frozen draft `c90d919f925cdcf98940ecbc4c609cd92249bc4351e4f3a8979ba4b7ff4c7a3e`, independent reviews pending. Use only actual anchors `#fock-definition`, `#creators`, `#ccr-car`, `#number`, not a Maxwell derivation. C41 builds Maxwell reduction/zero modes itself. C13 normalized/completed tensor Hermite model was actually read (`#oscillator-ladder`, `#hermite-completeness`, `#separable-oscillators`). C14 supplies Fourier and self-adjoint evolution, not an assumed Stone converse. C42 may use C41 `#transverse-projector`, eq41.37–40, and `#maxwell-domain`, eq41.43, with finiteK and explicit independent zero-mode sector. Continuum/locality remains C42/later work, not proved by cutoff fields.

Reviewers should give bounded verdicts tied to the exact hash and flag every required repair. Root integrates and routes distinct-model checks; author must not self-accept or silently close remaining source/corpus obligations.
