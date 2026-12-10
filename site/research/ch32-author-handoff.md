# C32 author handoff — frozen for bounded independent review

HTML: `book/chapters/ch32.html`
SHA256: `402ecce8422ba94133443b1d9b9ffe7a7bbaf674d3f3892b20a53f566a07a639`

This is the saved complete author manuscript, not independent acceptance or a declaration that all source/corpus obligations are closed. Preserve the HTML while reviewers finish. C15 and C23 were preserved. Only owned C32/prefixed assets were changed.

## Delivered mathematical scope

Sixteen sections, 59 numbered equations, nine fully worked problems, six executed quantitative SVG/PNG figures. Full finite CAR model; finite resonant-level resolvent/poles/weights/moments and grouped degeneracies; fixed-resolution bath convergence; finite flat band with both exterior poles and contour normalization; controlled wide-band occupation limit. HF approximation includes magnetic bifurcation, general instability curve, response, stationary free-energy/double-counting derivative and heat, original Appendix two-orbital spin/orbital channels. Original printed discrepancies are reported separately without cause/erratum/novelty inference.

Finite SW theorem gives explicit anti-Hermitian generator, scalar/spin/potential coefficients from ordered virtual products and Fierz identity, BCH operator-norm remainder, bandwidth replacement error, dynamics and separately assumed global spectral-group bounds. Exact local correlated Anderson spectrum/gap/ionic weight and a distinct finite strong-exchange singlet theorem have all needed proofs. Neither local atomic gaps nor a finite gapped rest theorem is promoted to a thermodynamic metal theorem.

The Kondo part has full particle/hole spin contractions and signs, actual logarithmic integrals, low-frequency and quadrature errors, a finite-shell Neumann/Schur remainder, the original3D free-electron principal-value integral, selected thermal integral and cutoff bound, kinetic hypotheses and transport derivation, and the fifth-root minimum with exact depth and parameter sensitivities. Running convention is H=J S·s, dimensionless s=σ/2, fixed DOSρ per spin; dg/dell=g². Original Kondo Jold=−J/2. All anisotropic ODE branches and a conditional higher-order scalar-flow error bound are proved. The pole is a formal breakdown scale, never a perturbative strong-coupling proof.

The orthogonality section fully proves an exact spinless ring boundary-twist Cauchy determinant, sine product, constant and explicit finite-N asymptotic bound, with amplitude/squared-overlap, edge and geometry qualifications. Finite spin histories use a proved exterior-power fermion trace identity and absolutely convergent alternating expansion; selected free kernels and a regularized Gaussian logarithmic gas are proved with cutoffs. The historical phase-dependent longitudinal fermion asymptotics is explicitly separate. Finite numerical foundations prove logarithmic step-bath/resolvent errors, exact Lanczos/CAR conversion and one kept/discarded min–max/residual theorem, with no automatic full NRG convergence claim.

## Executed author evidence

`python book/code/ch32_compute.py` passes finite64matrix complex two-bath SW/generator/coefficient/BCH tests, exact rational local spectrum, HF root, continuum+exterior-weight normalization, finite strong-coupling32matrix checks, all anisotropic branches, thermal cutoff, noncommuting finite fermion trace, twelve55-digit overlap bounds and finite chain/truncation tests. These support rather than replace the manuscript proofs.

`python book/code/ch32_more_figures.py` executes all six figures with saved arrays/environment/units and no RNG. Final six PNGs and actual Chromium SVG rendering inspected. HF xlabel overlap was fixed before final regeneration; final images have measured model axes, proper probability normalization, no3D scattering inference from the ring, and stopped weak-coupling flows. SVG geometry checks find no clipping.

`python book/code/ch32_check.py` checks actual backslash delimiters/braces, sequential59tags, IDs and all local links; Chromium159 desktop1440/mobile390 await MathJax. All574 expressions render without errors, all figures load, no document overflow. Long local equations and mobile figures scroll within containers. A4 print49pages opens all nine solutions, fits display SVGs despite MathJax min-widths, and restores every prior detail state. Opening/mobile/figure/source and sample print images were actually inspected. The final saved JSON records the exact matching HTML hash.

## Source inspection and remaining access obligations

Actually viewed all original images: Anderson1961 pp41–53(13); Kondo1964 pp37–49(13); Schrieffer–Wolff1966 pp491–492(2); Anderson–Yuval1969 pp89–92(4); Anderson–Yuval–Hamann1970 pp4464–4473(10). Total42 original article page images; source ledgers preserve unaltered hashes and exact public hosts. Root Kondo and AYH masters preserved. Publisher guestcache is separate from local course-mirror master. BasicNotions2018CRC public preview copyright and contentsxi page images also viewed; original corrections themselves were not in that preview.

OPEN substantive source work: full Anderson1970 poor-man paper; Wilson1975 original especiallyVII–IX; Yuval–Anderson1970PRB1,1522–1528; Anderson1967 orthogonality/PR164 variational paper; scaling reprint errata texts; complete precursor/competing infrared correction trail. Public acquisition attempts/failures are saved. Metadata, clipped lecture facsimiles and popular compilations never stand in for full original technical inspection. Broad source/corpus completion must not be inferred from a bounded mathematical or historical review.

Historical source precision: AYH p4473 prints divisor(2−ε₀), retained literally. AY1969 epsilon69 and AYH1970 epsilon70 differ by2; pair power is common2−2epsilon69=2−epsilon70. SW bare potential coefficient requires its projected charge term before comparing W. Anderson51 printed heat/density differences and printed47approximate occupancies are distinguished from verified recomputation.

## Interfaces

Stable finite `#finite-model`, `#finite-resolvent`, `#sw-operator-theorem`, `#exchange-coefficients`, `#finite-singlet-theorem`, `#fermion-trace-theorem`, `#log-discretization-theorem`, `#lanczos-theorem`, `#truncation-theorem`. Exact hypotheses are local. C31's actual `#projection-theorem` is contextual, not imported as an unreviewed proof. C29 bounded CAR normalization is reconstructed locally. C22 only Fermi moment evaluations are imported at its actual theorem. No localization or thermodynamic-screening theorem is exported to C33.

Ledgers: `ch32-results.json`, `ch32-equations.json`, `ch32-notation.json`, `ch32-sources.json`, `ch32-figures.json`, `ch32-remaining-obligations.json`, `ch32-author-freeze.json`. Final reviewers own their independent reports/checks; author did not edit them or self accept. Root integrates shared metadata and assigns any successor chapter.

## Independent review receipts (superseding pending status above)

Independent bounded mathematics PASS received for exact HTML402ecce8422ba94133443b1d9b9ffe7a7bbaf674d3f3892b20a53f566a07a639: `book/reviews/ch32-mathematics.md`. Reviewer independently reconstructed proofs/computations/figure vertices, repeated render/print, and checked repaired clean equation ledger plus asset hashes. Independent bounded history PASS for the same HTML: `book/reviews/ch32-history.md`; all42pageimages of the five acquired originals independently inspected. These are separate reviewer verdicts, not author self-acceptance or closure of source/full-corpus obligations. Preserve frozen HTML. Root owns integration and successor assignment.
