# C17 author handoff

Status: frozen selected-scope manuscript with independent mathematical PASS at SHA256 4004debaac5ab4d32223952495082d0afc290cfd11f748c2f8309a498381ad42. Separate historical review and root acceptance remain explicit. No complete quantum corpus claim. Own only C17-prefixed assets and `chapters/ch17.html`; no shared files were edited.

## Manuscript and main proofs

`book/chapters/ch17.html`: approximately ten thousand words, 38 numbered equations, six problems with complete solutions, two quantitative figures. Exact SHA256 and actual browser/print outputs are in `ch17-freeze.json`.

* `#basis-theorem`: complete orthonormal coordinate transformation, both normalization identities, norm/convergence/surjectivity and composition; unilateral shift counterexample.
* `#domain-theorem`: full adjoint-domain, closedness, self-adjointness, product-domain and spectral-projection transport. Actual C14 spectral theorem used, not a planned theorem.
* `#born-postulate` / `#amplitude-vs-probability`: Born assignment explicitly a postulate, representation invariance proved; coherent versus intervening projective-update arithmetic separated. Measurement update explicitly additional physical model.
* `#delta-kernel`: physical Fourier kernel normalization, S(R2) Gaussian-regulator proof and quantitative test estimate; legal delta identities versus divergent squared Gaussian; no normalized exact plane wave.
* `#mixed`: C13 actual complete Hermite map with weak kernel normalization; explicit four-block unitary C directsum L2 and full inverse proof.
* `#measure`: measure reweighting; two-sign free energy Jacobian; C16 actual finite-channel velocity factors linked conditionally.
* `#point-transformation`: exact nonlinear sinh coordinate unitary, half-Jacobian, symmetric momentum and transported self-adjoint domain/core.
* `#commutator-scope`: interval full self-adjoint phase momenta share local test commutator yet have inequivalent spectra; explicit global Weyl contradiction. No general canonical representation uniqueness theorem asserted.
* `#polynomial-obstruction`: every reorder term in specialized Groenewold cubic-bracket inconsistency derived. Arbitrary-wave SymPy checks saved separately; they do not replace proof.
* `#qnumber-boundary` and `#jordan-ordered-exponential`: original Dirac cancellation assumption compared with nonzero orthogonal projectors; finite inner-derivation proof; exact Jordan ordered exponential T(c)e_m=(1-epsilon*c)^m e_m, singular projection and bounded/unbounded inverse domains.
* `#dirac-kernel-route`, `#dirac-probability-route`, `#jordan-equations`, `#jordan-long-papers`: original argument and modern repairs separated; finite moving-frame generator, finite moment-postulate interpolation, conjugate kernel equations solved for Fourier model, source proof limitations, discrete Fourier/clock-shift model.

## Controlling original evidence

Full original-volume masters from public IA metadata are retained, with article extracts and exact page maps. No restricted files were used. See `ch17-source-masters.json`, `ch17-archive-acquisition.json`, `ch17-article-extracts.json`, and `ch17-source-claims.json`.

Important original observations for the history reviewer:

* Dirac1926 p561 acknowledges independent Born-Heisenberg-Jordan conditions; p562 explicitly assumes no zero divisors. The chapter does not identify that algebra with all Hilbert-space operators.
* Jordan1926 canonical I and II: all nine original page images inspected. II p515 explicitly qualifies/corrects earlier Hermitian point-transformation proof; pp516–517 discuss ordered series/inverse singularity. Model reconstruction states its smaller domain and generality.
* Dirac1927 original pages625,628,631,633–634,636–638,641 inspected (plus621). His delta caveat and formal Taylor footnote are accurately separated; smooth compact test disproves unrestricted Taylor distribution series, while exact translation survives.
* Jordan short Göttingen note: all original161–169 image pages inspected. Volume designated1926, but p161 says presented by Born on14January1927. Page165 explicitly offers plausibility rather than rigorous proof. Page167 point-indicator definition cannot literally be a Lebesgue identity kernel.
* Jordan1927I original809 received18December1926; original volume40 contentsviii final double issue closed18January1927. Current Springer metadata differs. Proof-stage note809 explicitly acknowledges London and Dirac. Pages811–814 inspected for Born/Pauli credit and postulates.
* Jordan1927II original1 received3June1927; original volume44 contents first double issue closed27July1927. The chapter distinguishes closure from first public delivery. Page1 footnote explicitly corrects I p832 formula1; pp16–18 adopt representation-change interpretation and expressly retain proof/hypothesis limitations; p3 acknowledges repeated Dirac discussions; p25 acknowledges Bohr and International Education Board.
* Dirac1926 theory original661 and677 viewed; correct extent661–677. Phase-averaging caveat677 added as relevant original trail; its other technical contents remain obligations. Literal plus-sign differential substitution661 not silently equated to1927 minus-sign momentum convention.
* Groenewold1946 original449–450 viewed; chapter explicitly credits and specializes equations4.06–4.13 rather than claiming novelty.
* Duncan/Janssen2012 preprint is secondary, despite storage in source folder. Contemporary letters are used through scholarly transcription, not claimed read as manuscript images. Literal1916 parenthesis versus contextual1926 noted in source apparatus, not accepted as1916 date.

Exact inspected page lists are in the ledger. Full scan acquisition is not a claim to have inspected all pages. London originals, Dirac Quantum Algebra, and full long-paper collation remain explicit source/proof obligations.

## Author checks actually executed

`python book/code/ch17_compute.py`: finite rotation and mixed-block residuals below4e-16; coherent00 weight below2e-33 versus intermediate-measurement0.5; regulated Gaussian test integrals match analytic values within2.3e-16; five-state Fourier/clock residuals below5e-16. Saved numerical environment, seed, precision, data definitions, figure hashes.

`python book/code/ch17_symbolic.py`: arbitrary symbolic-wave quartic operators and nonlinear canonical commutator residuals all exactly0 (SymPy1.14). Analytic proof remains in text.

`python book/code/ch17_check.py`: real Chrome159 browser, MathJax awaited. Both1440/390 widths:804 math containers,0 merror/MathJax error nodes,0 document overflow, images loaded,0 failed requests/page errors;109 local links resolve. SVG geometry has no clipping. At794px print layout no display-equation overflow. All six solutions open for printing, and a deliberately mixed original open/closed state is restored exactly. PDF saved, page count in freeze record. Desktop/mobile openings, both figures and right-scrolled mobile views inspected.

Skill advisory prose/SVG scripts report0 flags. Their dollar-delimiter TeX checker detects0 segments for this book's backslash delimiters, so it is not claimed as meaningful TeX validation; the chapter checker validates all804 actual segments, braces, literal angle signs, equation sequence and rendering.

## Review and remaining work

Independent mathematical review is saved in `book/reviews/ch17-mathematics.md`, with executed results in `ch17-review-results-4004debaac.json`. Its actual final-hash recheck is PASS within the stated mathematical scope; root retains separate history and release integration. No self-acceptance. Drafting model identifier is not exposed here; use the two explicitly different required reviewer models if necessary.

`ch17-remaining-corpus-work.json` preserves C13-O04's exact proved scope and open general Weyl uniqueness; Jordan long-paper matrices/relativistic/jump and complete discrete-spin reconstruction; Dirac algebra/hydrogen/statistics/radiation/action; Jordan gas/field/algebraic work with all relevant coauthors; London originals and separate full lives. Parent integration must not silently remove those obligations.

Stable interfaces supplied to C18 and C23; C16 finite-channel conditional link obtained from its author. No future or unfinished theorem imported. Public source routes shared with C15/C16/C18/C19/C29 authors; their derivatives and chapters remain their ownership.

## Completed focused repairs and final recheck

`ch17-review-response.json` maps all eleven findings to exact anchors. Added the full scalar-unitary criterion and matrix-unit proof; full transported H2 kinetic action, graph extension and sinh integrability argument; literal original Jordan515 sign comparison and symmetric momentum derivation; correct canonical-alpha inverse premise on516 and complex range counterexample; explicit phase-label, spin-scale and published conjugation corrections; expanded cubic reordering and corrected mixed/oscillator/channel statements. The interference legend is entirely above the axes and its non-overlap is asserted during generation.

All nine symbolic residuals vanish, including the kinetic square and Jordan515 direct/inverse identities. Actual repaired browser checks retain38 numbered equations, six solutions and two figures; count804 rendered MathJax containers and109 resolving local links. Both1440/390 layouts show no math errors, document overflow, failed images/requests or page errors. Print at794px has no display-equation overflow; the29-page PDF opens all six solutions and restores their original mixed states. The reviewer independently reran exact/numerical and SVG checks, viewed both revised figures, and confirmed the HTML and both SVG hashes. Print is author-checked and outside that independent verdict.

Final HTML SHA256: `4004debaac5ab4d32223952495082d0afc290cfd11f748c2f8309a498381ad42`. No HTML change followed this independent pass. General representation uniqueness, uninspected originals and broader historical/corpus obligations remain in the explicit remaining-work ledger.
