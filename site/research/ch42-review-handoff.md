# C42 author freeze for separate review

Manuscript: `book/chapters/ch42.html`

SHA256: `c9b4675975ae602f83840837c0624548063f9416a84271dab70ed1c88a434549`

This is an author handoff, not independent acceptance. Mathematics reviewer `/root/review_ch26_math` has been reading and rechecking substantive successive slices; the final exact-hash verdict is now bounded PASS, recorded in `book/reviews/ch42-mathematics.md`. The author has verified that report against the frozen digest; this is an external verdict, not author self-acceptance. Root routes the independent history verdict. C41 remains untouched at passed `58eb3a03d66145c884e7e81961aadbe8e60e9a341aae7f2aa0cd5d089ab9c2e3`.

## Delivered scope

25 sections, 19,414 whitespace-counted words, 64 numbered equations, 17 boxed theorems, eight complete worked solutions, three quantitative SVGs. Direct HTML, local MathJax, dark screen and white print.

Real and complex scalar, Dirac, massive vector and physical Maxwell free constructions: mass-shell restriction estimates, finite-propagation support, Fock domains, positive Hilbert norms, connected Poincaré/spin-cover representations, exact self-adjoint generator domains and future spectrum, causal (anti)commutators, explicitly defined time-order prescriptions, Proca contact, Coulomb nonlocality and zero modes, controlled field-strength mass limit, four-dimensionally smeared Wick bilinears/current/stress conservation. No interacting4DQED or general spin–statistics theorem asserted.

Bose–Kar1941 §§42.18–19 explicitly reconstruct the original source-plus-surface retarded/advanced formulas, Bessel/cone/vertex normalization, real-variable Love cancellation, analytic pole/log route and its narrower hypotheses, moving-source root/Jacobian, and finite-history massless limit. The literal nonzero fixed-coordinate cone partials and the vanishing required combination are displayed. Sharp finite initial-time formula42.53 is restricted to no spatial-boundary intersection, avoiding an unproved edge trace. Infinite histories require vanishing endpoint Wronskians and differentiated dominating bounds; subluminal motion alone is not asserted to provide convergence.

## Actual checks and artifacts

Run `python book/code/ch42-compute.py`, then `python book/code/ch42-ledgers.py`, then `python book/code/ch42-validate.py`.

- `research/ch42-computation.json`: exact eight-coefficient Bessel recurrence; numeric Dirac spin sums/current and Proca polarization/canonical matrices, max residual2.8422e-14; six full manufactured source+surface retarded/advanced examples at κ=0,.2,1.4, max absolute residual1.5433e-14, 88→140quadrature mesh change≤2.5536e-14. Numerical Gaussian histories truncated at depth10; these checks supplement analytic proofs, not prove infinite-history generality. Origin radial limit residual7.38e-11 at radius1e-5.
- `research/ch42-figure-data.json`: all plotted samples; dimensionless coordinates/units and quadrature tolerances recorded. `research/ch42-figure-manifest.json`: exact SVG hashes. Code is deterministic, no empirical data.
- `research/ch42-validation.json`: exact frozen HTML hash, 61 unique IDs, 849 source math segments, 847 actual rendered MathJax containers. Both1440/390 document widths equal viewport widths; no MathJax merror/data-error or red unsupported-command nodes; no failed images or local links; no page exceptions. Three standalone SVG viewBox/content bounds unclipped. Mobile figures use local horizontal scrolling; left and right screenshots actually inspected.
- Print: all eight solution details open during print and original `[true,false,...]` state restored afterwards. `research/ch42-print-check.pdf`,37pages. Author actually inspected rendered print pages at indices12(DiracCAR),22(Bose–Karfullsurface),33(solutions6–8); images `ch42-print-12.png`, `-22.png`, `-33.png`.
- Author actually viewed `ch42-opening-1440.png`, `ch42-opening-390.png`, all3desktop figure screenshots, all3mobile figure screenshots and their right-scroll screenshots. Original data/units and analytic meanings agree. Independent reviewer separately recomputed SVG path coordinates; that evidence belongs to their own report.

## Source inspection and documentary variants

Exact sources, hashes, editions, pages and access failures: `research/ch42-source-ledger.json`, `ch42-source-acquisition.json`, `ch42-extract-record.json`, `ch42-additional-acquisition.json`, and `ch42-source-audit.md`.

Author actually inspected JP1928 original151–152,155–157,159–164,173; HP1929 original1,17,20,24–25,30–31 and issue-contents leaf; HP1930II facsimile168,171–175 plus1970copyright and reproduced issue contents. All10Bose–Kar pages actually viewed: original93–102 reproduced in1994collectionPDF237–246. PW1934 original709–715 plus modern ETHcover; Dirac1927radiation243,245,251–252,264–265; read-only C20 original Klein895,897,903–904; Gordon117,119,121; Dirac1928a610,612; Dirac1928b351,353.

JP finite spherical cutoff is not invariant although its tested limit is; p163 barred |q| factors with no legible numerator are described literally, the mixed 2/|q| variant is distinguished from recomputation. HP II is explicitly a1970facsimile, not an acquired1930firstprinting; its finite exponent denominator h versus infinitesimal hc is recorded only for that reproduction. PW h means ℏ; JP/HP h means2πℏ. Receipt, issue closure and publication/catalogue dates are kept distinct. No archival image embedded in public chapter.

## Precise remaining documentary obligations

`research/ch42-remaining-ledger.json` is authoritative for author scope; root owns shared `contribution-obligations.json`, which this worker did not edit.

BOSE-O05 mathematical/source reconstruction is delivered from all10 inspected original-language reproduced pages. The Bhabha1939 boundary comparison remains explicitly open because original full text was unavailable (publisher PDF403, IAS read failure, separate reviewer also failed alternative routes). The chapter makes no criticism of his own boundary assumptions and does not claim the entire Bose corpus is closed. A whole-space no-incoming/decaying solution can legitimately lack a finite spatial boundary term.

Proca1936 original technical PDF returned403 at DOI publisher and legacy original route; title/DOI trail identified, modern real-vector theorem independently proved, translation not promoted to original reading. Broader Proca1937 trail remains source-supplement work. Dirac1927dispersion is bibliographic companion here; interactions/statistics/higher-spin scope belongs to subsequent chapters. PW1934 full24page master delivered to C43 author for their independent full-source reading.

## C43 stable interface

`#dirac-field`42.25; `#dirac-spin-sums`42.23–24; `#dirac-locality`42.26/equal-time; `#dirac-poincare`, `#spinor-unitarity`42.27–30; `#dirac-propagator`42.32; `#wick-domain`42.61.

η+---,x0=ct,κ=mc/ℏ,ω=E/(ℏc),dμ=d³k/[(2π)³2ω],u†u=v†v=2ω; spin sums slashk±κ. v(k)=√2ωw_C20(−k). Ψ=∫dμ[uae−ikx+vb†e+ikx]; both particle and antiparticle states momentum+ℏk. CovCAR2ω(2π)³δ. Smeared components bounded on full fermion Fock and preserve D∞; {Ψ,barΨ}=(i slash∂+κ)(−iΔκ). Separate Du and conjugateDv give active covariance UΨU−1=S−1Ψ(Λx+a), including κ0 away the null point. Box massless zero sector must be omitted explicitly or represented separately by4CAR,H0=0,16states. No general spin–statistics theorem imported by this interface.

## Documentary repair after the original freeze

See `ch42-history-repair-response.md`. The JP original p163 positive prefactor is now transcribed faithfully, compared to the modern negative sign under an explicit imaginary-unit/frequency dictionary, and never silently corrected. Both reviewers accepted the substantive e0c45b17 repair; the final hash above adds the requested read-list locators and a coefficient-symbol clarification. Exact-hash verdicts belong to the separate reports.

Final separate reviews confirmed on actual saved c9b46759 hash: mathematics bounded PASS (`reviews/ch42-mathematics.md`) and documentary bounded PASS (`reviews/ch42-history.md`). Final browser/print validator also records that exact hash, 847 MathJax containers, both widths fitting and solution-state restoration. These are separate recorded checks; no full-corpus acceptance is implied.

The final repaired print has37pages. The new JP sign/dictionary paragraph was actually inspected on rendered PDF index30 (`ch42-print-sign-repair.png`); the earlier Dirac/surface/solution sample screenshots refer to the prior author freeze. All exact-hash final print-state tests still pass.
