# C31 author handoff

Frozen author manuscript for separate different-model mathematics and history reviews. No author self-acceptance and no complete Anderson corpus claim.

HTML SHA256: `b9c49b76e68b1fcb67d806793277b2c695984577d725fea369bfca1262fbbb2e`.

## Actual manuscript

`book/chapters/ch31.html`: approximately 10,000 words, 37 numbered equations, 15 substantive result records, six problems with complete solutions, three quantitative two-panel SVG figures. Direct section HTML, not prose in a generator. Only assigned C31-prefixed assets and this chapter were edited.

Proof interfaces:

- `#finite-fock`: explicit normalized occupation prefix action, complete finite CAR proof and finite Hubbard Hamiltonian. Does not depend on pending infinite-field results.
- `#dimer`: full six-state Hubbard dimer spectrum, dressed singlet, exact gap and proved global fourth-order error bound.
- `#projection-theorem`: finite Hermitian H0, H0P=0, QH0Q>=g, PVP=0, w=|lambda| ||V||<g/2; exact low-band counting and Schur elimination; ordered monotone root proof; second-order eigenvalue error w^3/(g-w)^2 and individual eigenvector leakage w/(g-w). This is not uniform in system size.
- `#graph`: exact second-order half-filled graph coefficient4|t|²/U(si.sj-1/4), every cross-bond term excluded by occupations; open-trimer spectrum explicitly derived and exact electronic spectrum checked.
- `#ligand`, `#analytic-remainder`: shared-ligand two-hole model, all singlet4x4/triplet2x2 entries, separate metal/ligand double-hole denominators, coefficient4t^4/Delta²[1/Ud+2/(2Delta+Up)]. Exact finite analyticity and explicit sixth-order Cauchy bound proved, not formal big-O alone.
- `#channels`, `#double-exchange`: distinct-ligand Hund negative exchange model with remainder, conditional direct exchange, classical-core double-exchange projected spectrum plus finite-gap bound. Full quantum-core Anderson-Hasegawa calculation retained as an open contribution.
- `#original`: actual1950 projected permutation calculation, filled-ligand Pauli contraction, third-order source partition versus modern fourth-order hopping distinction.
- `#anderson-bound`: local-star lower/Néel upper bounds, including full finiteSU2 addition argument. No wavefunction-overlap inference from an energy bracket.
- `#spinwave-cutoff`: exact finite HP spin action and site-occupation-compressed error bound JNb(3K²+2K), K<=2S-1. Not an unrestricted ground-state approximation bound.
- `#two-mode`: stable A>|B| quadratic pair, exact coordinate/dilation self-adjoint realization and complete transformed Hermite basis, normalized geometric vacuum and spin reduction. The energy omega is not a frequency.
- `#infrared`: finite lattice regulator h>0, thermodynamic limit then h->0, full-zone factors, monotone/dominated convergence and singularity estimates. Chain reduction diverges; finite d2/d3 quadratic reductions are not proofs of original-spin Néel order. Exact all-to-all collective singlet illustration is separately labeled.
- `#loop-overlap`, `#four-site-rvb`: bipartite oriented overlap2^(loops-N/2), Gram normalization/Rayleigh bound, exact normalized four-cycle resonating groundstate. No triangular-lattice phase determination.

## Original sources actually inspected

Public IA originals acquired with unique masters, extracts and page maps. A50 masterPDF104–110=>printed350–356: all7articleimages read. A51 correctissuePDF182=>printed1260: fullletterimage read; extract's extra1261 is unrelated. A52 masterPDF34–41=>printed694–701: all8articleimages read. AH55 correctissuePDF235–241=>675–681: selected675,678,679,681images read. Scope and claims are in ch31-source-ledger.json; all master hashes in ch31-source-masters.json. Wrong-issue exploratory masters are retained, never treated as inspected Anderson articles.

1959 full original remains an access gap: APS401, Princeton401, no public IA PDF in tested metadata, indexed electronicsandbooks public scan repeatedly timed out (including bounded20-second finalretry). Only publisher abstract/metadata and indexed opening text support its broad three-channel classification. Root explicitly directed keeping this gap honest rather than claiming an unseen original.

1973 full original remains an access gap. The title/abstract reproduction on PIRSA21020003PDF5 was actually viewed, showing receipt5Dec1972 and Bell/Cavendish affiliations. This is a later partial reproduction, not the full original. Publisher1973abstract and1974Fazekas-Andersonabstract/metadata inspected. Modern finiteRVB examples do not replace their full variational arguments.

Other verified metadata include Kramers, Serber, Goodenough, Kanamori, Kubo, Holstein-Primakoff, Hubbard, Yamashita-Kondo, Keffer-Oguchi and Shull-Smart. Not all originals inspected. Correct Shull DOI is10.1103/PhysRev.76.1256.2; bare1256 is a different letter. Correct Kubo is87,568–580, not148. Exact source inspection versus metadata is recorded locally. No historical images embedded under assumed rights. Cambridge source is retrospective institutional testimony, explicitly distinguished from correspondence.

## Author execution and visual evidence

`ch31_compute.py`: Python3.13.5, NumPy2.2.6, SciPy1.16.0, SymPy1.14.0, Matplotlib3.9.3; exact algebra and binary64, seed310031. CAR residual0; dimer/trimer second-order spectra match analytic operators; ligand fourth-order coefficients exact symbolically; RVB residual0. Finite midpoint grids and exact model curves stored in ch31-results.json. Three figures generated with stable SVG hash salt, no date metadata and legends geometrically asserted above axes.

`ch31_extended_checks.py`: complete15-state three-orbital CAR spectrum versus spin-adapted blocks at three hoppings, maximum residual5.329070518200751e-15;20random complex finite projection tests satisfy proved energy/leakage bounds;25finiteHP cutoff cases satisfy the compression bound. These author tests supplement analytic proofs and are not independent review.

`ch31_check.py`: Chrome159.0.8154.58 at1440/390 waits for MathJax;807mathcontainers,37tags,67resolvinglocal links,0matherrors/documentoverflow/failedimages/failedrequests/pageerrors. SVG geometry no clipping.794px print has0displaymathoverflow;28-page PDF opens all6solutions and restores deliberately mixed original states. Final desktop figure renders and mobile left/right views inspected; print projection/ligand/HP/solution pages inspected. Advisory prose/SVG and literal-angle checks0flags. The dollar-delimiter skill checker does not cover the book's backslash delimiters; custom check validates all actual segments and browser rendering.

## Review routing and explicit remaining work

Root must route actual frozen HTML, source images, ledgers, code results and figures to separate different-model mathematics/history reviewers. Draft model identity is not exposed; do not invent it. No independent acceptance is claimed here.

The14-item remaining crosswalk preserves full1959/1956/1963/1955quantumcore/1973–74source-depth obligations, contemporary comparison originals, experimental reanalysis and later quantum-relevant contributions. Impurity/Kondo toC32; localization/coauthored scaling toC33; glass programs toC34; superconductivity/superfluids/tunneling/RVBhighTc toC54 and relevant expanded chapters; full-life portrait separate. Scope and numerical success must not erase these obligations.

C28/C29/C32/C33 interfaces coordinated. C28s=sphysical/hbar,JpositiveAF; no AF Bogoliubov theorem was imported. C29finiteCAR convention locally reproved. C32 was sent the exact finite projection hypothesis and remainder. No clean Bloch/transport theorem is supplied toC33.

## Routed independent-review repairs

History passed on831819f3 by history_wave3. All mathematics findings from review_ch26_math repaired in b9c49b76; actual substantive recheck pending. See ch31-math-repair-response.json for every finding, code and evidence. Source1950pp353–354 algebra expanded; no1959 or1973 fulltext gap closed. Shull–Smart complete1949 original offprint now actually inspected, and published1949 observations separated from Anderson1950 latercommunications. Current figure glyphs and stable dimer error formula regenerated and inspected. Focused arbitrary magnetic-representative transforms, disjoint-channel CAR signs, original-source contraction and multiplicity checks pass. No independent acceptance claimed by author.

Actual review updates: review_ch26_math returned bounded mathematics PASS and history_wave3 historical transfer PASS on b9c49b76. No full-corpus acceptance inferred.
