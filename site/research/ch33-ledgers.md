# C33 claim, source, equation, notation and figure ledgers

Author-owned bounded contribution, 9 December 2026. No self-acceptance. Final HTML hash and actual check outputs are recorded in ch33-handoff.md and the JSON files. Independent mathematical and historical/source review are separate requirements. Source access is not conflated with original-image inspection.

## Source ledger

| ID | Original publication and provenance | Actually inspected | Claim boundary |
|---|---|---|---|
| A58 | P. W. Anderson, Absence of Diffusion in Certain Random Lattices, Physical Review109(1958)1492–1505, DOI10.1103/PhysRev.109.1492. Institut d'Optique PDF, SHA3811eda146999079857cbd5c080cec7a34ebaaf1146c88813584bf9c10c9ddf3 | All14 actual page images1492–1505; additional high-resolution Eq33 crop | Core original reasoning, not a modern general spectral theorem. Received10Oct1957; issue1Mar1958. Beginning of p1492 includes preceding Steinberg article, explicitly excluded. |
| AALR79 | E. Abrahams, P. W. Anderson, D. C. Licciardello, T. V. Ramakrishnan, Scaling Theory of Localization: Absence of Quantum Diffusion in Two Dimensions, PRL42(1979)673–676, DOI10.1103/PhysRevLett.42.673. ICTP PDF SHA13c6116cb19185c9d328600357a93cc5387cb6c5368e987c2db351f6113bdea8 | All4 actual original page images; exclude next article on676 | One-parameter hypothesis, physical asymptotes, proposed interpolation, critical matching; no general microscopic proof claimed. Received7Dec1978; published5Mar1979. |
| ACT73 | R. Abou-Chacra, P. W. Anderson, D. J. Thouless, A selfconsistent theory of localization, JPhysC6(1973)1734–1752, DOI10.1088/0022-3719/6/10/009 | Only original header reproduced in Altshuler lecture PDFp56, actual image viewed | Author order, affiliations, receipt12Jan1973. Full technical original NOT acquired. IOP article/legacy/CDN PDF routes403. Chapter tree derivations are independent constructions, not an audit of unseen pages. |
| AT74 | R. Abou-Chacra, D. J. Thouless, Self-consistent theory of localization. II. Localization near the band edges, JPhysC7(1974)65–75, DOI10.1088/0022-3719/7/1/015 | Publisher metadata/abstract and bibliographic page range; no original images | Anderson is not a coauthor. No technical result imported. Full original remains open. |
| AM93 | M. Aizenman, S. Molchanov, Localization at Large Disorder and at Extreme Energies: An Elementary Derivation, CMP157(1993)245–278, DOI10.1007/BF02099760 | Project Euclid/author-upload records and abstract; no actual full original images | Fractional-moment attribution and broader stated scope only. Euclid/Springer responses200 were HTML, RG PDF403. No false PDF master saved; OCR is not image inspection. Chapter's selected theorem is proved locally. |

### Controlling original locations and literal recomputations

- A58 pp1492–1494, eqs1–10B: original evolution, Laplace convention, no external reservoir, small-regulator lifetime/residue interpretation. We use exact bounded evolution and finite-regulator resolvents; no unqualified Abelian limit is called a pointwise late-time amplitude. No delta-function coefficient from sourceEq9 is silently imported.
- A58 pp1494–1497, eqs11–27: typical versus divergent mean; nonrepeating path reorganization; denominator correlations, cutoff and path connectivity. Our Schur removal is exact; source critical estimates remain surrogate/physical estimates.
- A58 p1498, eqs28–36: Poisson/Holtsmark–Markoff first-order sum, integrable three-dimensional hopping, marginal r^-3 case. Actual Eq33 crop saved ch33-anderson1958-eq33-crop.png. Printed prefactor n<V>/(W X^1.5) and exponent −[2n sqrt(pi)<V>/W]^2/X give integral1/2 if read literally as a density on X>0. Our normalized law is independently derived with exponent −a²/(4X), prefactor a/(2sqrt(pi)), a=2n sqrt(pi)∫|V|/W. Executed quadrature checks both integrals. Source says valid at least for largeX; tail exponent survives. No cause, novelty, erratum or unseen correction asserted.
- A58 p1498 also prints (W/V)_0=26 for connectivity4.5. Keep that ratio distinct from later W/(2V). A58 pp1503–1504 eq84/85 and Fig3: at connectivity4.5 the large roots are47.12976421246 and30.91291564610; source quotes rough45 for upper branch, lower plotted near31. No claimed explanation of differing printed summary. No source-plot reading of26 at4.5.
- A58 pp1499–1503, eqs37–85: Green/Møller matrices; repeat-index elimination; truncated denominator transform; large-order saddle regions, power-law approximation limitations. Chapter derives exact surrogate exponential rates by tilting and variance bounds rather than treating original saddle estimates as rigorously controlled remainders for the exact operator.
- A58 pp1504–1505, eqs86–95: poles, distant low-weight eigenstates, finite/infinite issue and explicitly unproved one-to-one site/eigenstate assignment. Last acknowledgments personally inspected. Relationships asserted only at level of named discussions/acknowledgments.
- AALR79 p673 eqs1–6: boundary response divided by level spacing, geometric characteristic shift, exact displayed eq3 g79=2hbarG/e²; same-G conversion gh/pi. Do not identify generalizedG automatically with Landauer two-terminalG.
- AALR79 p674 eqs7–9/Fig1: small/large conductance asymptotes and physically proposed continuity/monotonicity. Eq8 positive coefficient multiplies negative log when g<ga, so signed correction is negative. Figure1 is not reproduced.
- AALR79 pp674–675: later order-one prefactors do not consistently preserve equation3 factor2. Mean-free-path issue explicitly acknowledged by authors; our diffusive-return integral is a postulated kernel with computed geometry, not a full microscopic coefficient proof.
- AALR79 p675 eqs10–16: critical slope/matching and two-dimensional exponential crossover length. s_c>1 proposal is recorded historically, not deduced from monotonicity/asymptotes or asserted as current exact exponent. Quadratic Taylor remainder is an additional explicit assumption for fixed prefactor asymptotics.
- AALR79 institutional lines/footnotes: Abrahams Rutgers; others Princeton; Anderson also Bell; Ramakrishnan on leave IITKanpur. Coauthorship and original acknowledgments only, no invented friendship, meeting, rivalry, motive or dialogue.

## Result ledger

| ID / anchor | Exact category and statement | Hypotheses / dependency / limit order | Status |
|---|---|---|---|
| R01 #model | Definition/postulate: normalized one-particle amplitudes and Born site probabilities; iid quenched box disorder | Countable independent uniform coordinates constructed from disjoint binary digits; t0,lambda>0 | Fully stated; not an empirical claim for every material |
| R02 #model | Exact: full-domain bounded SA H, unitary exponential and strong finite-volume convergence | l2 completeness/density/adjoint proved; bound lambda+2t0; compact-time convergence only | Complete local proofs |
| R03 #resolvent | Exact: resolvent inverse, positivity, Schur depletion and independence | eta>0; range/kernel argument; removed coordinate independent of depleted matrix | Complete local proofs |
| R04 #fractional-theorem | Exact: E|Gxy|^s≤A_s a_s^distance in any finite interval | 0<s<1; A_s=lambda^-s/(1−s), a_s=t0^s A_s; no contraction needed for finite inequality | Complete conditional integral and unique-path proof |
| R05 #fractional | Exact: finite graph self-avoiding bound A_s q^r/(1−q) | Deterministic Hermitian hoppings≤t0, degree≤D, q=D a_s<1 | Resolvent result only; no general-graph dynamical theorem claimed |
| R06 #averaging | Exact: rank-one averaging and finite eigenfunction correlator bound | Simple finite Jacobi basis proved; Borel kernels; deterministic Borel energyI; define ratios0 at poles; zero weights removed first | Full Poisson-kernel/measure extension/residue split proof |
| R07 #dynamic-theorem | Exact: E sup_tau |Uyx|≤C a_s^distance; all polynomial moments finite in expectation and a.s. | Infinite iid chain, a_s<1, C=2+4t0/lambda; finite matrix→strong limit→countable rational-time sup/Fatou | Meaningful selected localization theorem fully proved. No infinite pure-point classification asserted |
| R08 #transfer | Exact: flux, transfer/Green scattering, T+R1, rate comparison | Finite sample, matched leads,0<k<pi,E=−2t0cosk; actual lead root limit; both incidence directions | Full derivation, numerical independent descriptions agree |
| R09 #transfer | Exact: E T≤E T^(s/2)≤(2t0sink)^s A_s a_s^(N−1) | Same iid sample, positive absorbing lead self-energy; eta regularization then Fatou | Complete model bound |
| R10 #transfer | Reservoir model: G=e²T/h spinless | Incoherent ideal incoming occupations0≤f≤1, no left/right coherence; fixed bias-independent H; both mu→interiorEF; propagating band only | Explicit additional physical postulates; mode flux derivation complete |
| R11 #original | Historical/formal: original return resummation, cutoff/connectivity estimates and spectral qualifications | Original actually inspected14pages; distinct continuum/graph ensembles and width/sign conventions | Source-critical narrative; original argument not promoted to modern theorem |
| R12 #original | Exact within approximation model: normalized one-sided Levy law and moment/tail distinctions | Poisson measure intensityn/W on R3×R, n,W>0,0<∫|V|<∞; constant energy intensity is approximation | Full Laplace/normalization/uniqueness proof; literal source normalization checked |
| R13 #tree | Exact finite/infinite tree cavity identity and law recursion at eta>0 | Bounded iid potentials, finite degree, disjoint branches; fixed regulator before depth limit | Proved; no uniqueness of all formal law solutions, no random-graph identification |
| R14 #scaling | Conditional phenomenology: one-parameter beta flow, asymptotes, critical/crossover relations | Defined conductance statistic; differentiability/Lipschitz for flow, assumed asymptotes/monotone interpolation; quadratic critical remainder | Exact deductions under explicit assumptions, no universal microscopic theorem |
| R15 #numerics | Exact infinite clean benchmark MSD=2(t0tau/hbar)² | Initialdelta0, unboundedX domain justified by support/series bounds | Complete proof |
| R16 #numerics | Numerical: four finite illustrations and34 cross-checks | Explicit seeds, units, finite sizes/times/regulator; sample SE descriptive, weak Chebyshev bound derived | Executed saved results; no inference of general3D localization or infinite theorem from IPR |
| R17 #problems | Exact exercises: optimized criterionlambda>e t0, Levy powers, scattering, nonunit asymptotic prefactor20/9, clean tree, critical derivative, diagnostics, sampling bound | All8 complete solutions; exercise results do not discharge hidden prerequisites of earlier essential proof | Written and independently slice-checked; full freeze recheck pending |

## Equation ledger

All tags are unique consecutive33.1–33.50; local proofs accompany each result. No external theorem is silently imported from concurrent chapters.

| Tags | Content | Scope / dependencies / source relation |
|---|---|---|
| 1–4 | H, boundedness, unitary series, strong compression evolution | Exact iid bounded chain; all local functional analysis supplied |
| 5–8 | inverse estimate, resolvent identity/Im, Schur and removed-site formulas | eta>0; finite/infinite boundedH; signs stated |
| 9–10 | conditional integral and 1D fractional bound | uniform law,0<s<1, unique path |
| 11–12 | graph inequality/self-avoiding bound | deterministic hoppings,degreeD,q<1; finite graph |
| 13 | infinite resolvent strong limit/Fatou | fixed eta>0, bounded strong compression |
| 14–15 | finite spectral weights/correlator; rank-one measure averaging | finite simple Jacobi; Borel/domain restrictions |
| 16–18 | removed ratios, amplitude split, averaged correlator bound | fixed deterministicI; zero poles arbitraryBorel definition; boundary integral/Fatou |
| 19–20 | infinite all-time propagation and second moment | a_s<1; C2K/lambda; countable sup, Tonelli |
| 21–27 | lead dispersion, ordered transfer, flux, amplitudes,T,barrier,log rate | t0>0,0<k<pi; real onsite potentials; gamma>0 for decay lengths |
| 28–30 | eliminated leads, transmission moment, electrical conductance | exact scattering plus explicit reservoir occupation model for30 |
| 31–32 | source Laplace sign translation and two-site resolvent | hbar1 in source; no unjustified pointwise long-time inference |
| 33–34 | Poisson sum Laplace law and normalized density | marked-Poisson approximation; a>0; literal sourceEq33 distinguished |
| 35–37 | exponential-log denominator products, truncated transform, balance roots | independent surrogate factors, L≥1,Vnonzero,0<Delta<W; actual operator correlations not discarded as theorem |
| 38–40 | cavity identity, recursive law, imaginary response | finite/infinite bounded trees; eta fixed; real-denominator leaf-response linearization qualified |
| 41–43 | g79/gh units, beta definition, asymptotic ansatz | sameG for conversion; phenomenological asymptotes/interpolation |
| 44 | 2D diffusive-return integral | postulated response kernel and coefficient; elastic/coherence cutoffs |
| 45 | critical crossover exponent | s_c>0, |R(x)|≤Bx²,delta small; separate matching assumption |
| 46–47 | sine eigenbasis, infinite ballistic second moment | exact finite clean/open vs infinite clean/site initial state |
| 48–50 | Levy power moments, constant barrier prefactor, clean cavity root | p<1/2,a>0; eta>0 barrier; b≥1 clean cavity, interiorband |

## Notation / dependency ledger

- Quenched probability expectation E is distinct from complex Hilbert amplitude. Site positions integer, physicalspacingell0. t0 energy; time tau; amplitude tau_k; eta regulator energy.
- lambda halfwidth, Wfullwidth2lambda. Source W/V and laterW/(2V) retained literally. Source hbar1. Ours G=(H−z)^−1 positiveIm; original mathcalW=(z−H)^−1 negativeIm.
- A_s energy^-s, a_s dimensionless, C dimensionless, Kenergyoperatorbound vs K_connconnectivity. Critical slope s_c differs from fractional s.
- Qxy(I) eigenfunction correlator differs from matrixQ transfer. ConductanceG differs from GreenG by descriptive subscript/context.
- Prerequisites actual C13#operator, C16 finite channels, C29#bounded-perturbation read/confirmed; no general infinite spectral theorem imported. C31 author finite Hubbard only, C32 finite impurity tools only; all random-operator/transport estimates derived here.
- Ordinary real/complex analysis, Lebesgue/Tonelli/Fatou/dominated convergence are the advanced classical baseline. Hilbert completeness/adjoint, finite diagonalization, approximate identity, Borel extension, contraction flow, norm-series convergence and all essential selected quantum steps are supplied locally.

## Figure ledger / actual rendering

All figures generated by book/code/ch33_checks.py, units t0=hbar=ell0=1. No archival facsimiles embedded. SVG+PNG and data/hash manifest in ch33-check-results.json. All4 actual PNGs and browser-rendered SVG desktop captures personally viewed; heatmap regenerated with correct centered bins and nearest interpolation, final SVG viewed. Source images used for audit only, not as rights-cleared publication illustrations.

| Figure | Definition and input | Checks / limitations |
|---|---|---|
| 33.1 profiles | N160, cleanm80; iid[-8,8] seed3301 eigenvector nearest0; probabilityfloor1e−30 displayonly | normalized eigenpairs/residuals and exact cleanIPR; below-floor/near-roundoff components not certified; stores probabilityvectors, not signedvectors |
| 33.2 spreading | N301,91times0:.5:45,centraldelta; clean and oneiidseed3301 | unitnorm/energy, exactballisticMSD,largerN401amplitudes; heatmapcenters±150.5/time−.25:45.25 colorsaturates.10; amplitudearrays reproducible not alltabulated |
| 33.3 transmission | lengths1,5,10,20,40,80,120;kpi/2;500samplesforeachlambda1,8;seed3302 | raw7000logT saved, stable rescaling; denseGreen/boundary/current independentcrosschecks; sameprefixcrosslengthcorrelations; SEdescriptive, no rareevent guarantee |
| 33.4 fractional | N61,centercolumn,E0,eta.15,s.5,lambda8;1500samplesseed3303 | dense/tridiagonalcrosscheck; analyticuniformboundvsonefixedregulatorsample; SEdescriptive, explicitabsoluteChebyshev/union bound supplied |

Mobile figures have local horizontal scroll to retain legible axes; document fits390px. Desktop1440 and mobile390 MathJax/errors/images/links checked. Printing opens all8solutions and restores prior mixed open states. Final actual checks/hashes are in handoff; this ledger does not self-certify independent acceptance.

## Final independent historical recheck

FinalrepairedHTMLfe948f0e7affb1590ff47d89e2d23bb9ee01ad69f9a3db179d0cf7a054da0b0b. history_wave3PASSatthishash. A58Walkercorrectpinpointfn11p1498suggestingMarkoffmethod; Wolfffn14p1500discussionsandpointingout(43)trueonlyinperturbation-seriessense. AALRaffiliationfootnoteson675,not676. Unchangedbranch/impurityargumentsnowinsidecorrectsolutiondetails. Review26mathPASSpriorfreeze,source/placementtransferrequested. Authorhasnoteditedreviewfiles.
