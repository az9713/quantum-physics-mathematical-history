# B12 double-bubble review

## Verdict and reviewed bytes

Bounded mathematical and source-scope PASS for `book/bridges/b12-double-bubble.html`, raw SHA-256 `05fe183d465572fd3e266b5f29880239b14fa5b8b152e7b6b49488d9af841fd4`. The calculation is internally correct under the stated massive Euclidean scalar model and the book's complete-boundary, inside-first, vertex-disjoint forest convention. It is a modern worked example, not an attribution to an original Hepp or Zimmermann derivation. The explicit exclusions from a full scattering amplitude, alternate forest conventions, the massless case, QAP/gauge claims, and nonperturbative theory are appropriate.

## Independent check of the argument

The graph has `I=4`, `V=3`, `L=2`, and `E=4`; hence `ω=4L−2I=0`. Removing any internal edge leaves it connected. The only proper loop-bearing 1PI subgraphs are the left and right parallel-edge bubbles. Any cross-side edge subset missing one edge from either parallel pair has a bridge; including both pairs gives the whole graph. The two proper bubbles share C, so their pair is excluded by the declared vertex-disjoint compatibility rule.

On the full product proper-time domain the two loop integrations factor as `Bδ(q)²`. The proper-forest sum is `Bδ(q)²−2Bδ(0)Bδ(q)`, and subtracting its zero-momentum value gives `(Bδ(q)−Bδ(0))²`. This algebra also holds at fixed original line parameters before integration; the page correctly warns that the two parameter variables cannot be independently integrated inside a single coupled ordered sector.

Completing the square in the bubble gives the factor `1/(16π²)` and, with `τ=α+β`, `u=α/τ`, Jacobian τ, and exact domain `τ≥2δ`, `δ/τ≤u≤1−δ/τ`. The finite difference has integrand bounded in absolute value by `Q²e^(−m²τ)/4`, which is integrable for `m>0`, uniformly for q in compact sets. Differentiating the auxiliary `J(a)` is dominated by `e^(−m²τ)` and gives `J(a)=−log(1+a/m²)`, establishing (DB.5) without an imported logarithm identity.

The divergent reference-bubble lower bound is valid: on `4δ≤τ≤1/m²`, `1/4≤u≤3/4`, the integrand is at least `e^(−1)` and the u interval has length 1/2, yielding the stated `e^(−1)/(32π²) log(1/(4m²δ))`. For fixed `Q>0`, this makes the overall-only subtraction `Fδ(q)[2Bδ(0)+Fδ(q)]` diverge to `−∞`. The small-z expansion coefficients and remainder bound also check: `∫a=1/6`, `∫a²=1/30`, `∫a³=1/140`, giving `0≤ε₃(z)≤z³/420` and `R(q)=z²/(9216π⁴)+O(z³)`. The compact-uniform external-derivative argument is sound because the undifferentiated difference supplies a τ factor near zero and each nonzero derivative of the exponential supplies at least one τ; positive mass controls large τ.

The first solved check correctly notes that adding the forbidden constant double subtraction happens to be annihilated by the final overall Taylor remainder in this graph, without establishing prescription equivalence elsewhere. The massless infrared limitation in the second check is also correct.

## Figures, data, and source limits

The figure manifest agrees with the live SVG and CSV SHA-256 values. I independently recomputed all 321 `scaled_F` data rows by adaptive quadrature of the derived one-dimensional integral; the largest absolute discrepancy was `1.03×10⁻¹⁴`. The data and curves are illustrative numerical quadrature only; the manuscript does not treat them as proof. The graph schematic, axes, dimensions, and captions are consistent with the text.

The source paragraph labels the work as modern and links to B12 for exact Hepp/Zimmermann access limits. It does not imply original technical-page inspection or claim this calculation reproduces either source. No historical-source overclaim was found.

## Reader and print check

Independent Chromium 159 validation is recorded in `book/research/history-s02-luna-prefixed-b12-double-bubble-reader.json`, with prefixed screenshots and a five-page A4 PDF. At 1440 px and 390 px, document and body widths equal the viewport; 92 MathJax containers render without errors, both figures load, both solved checks expand for print and restore afterward, all links and anchors resolve, and no browser page errors occur. The five A4 pages have no text outside page bounds and minimum word margins 28.50 pt left, 35.91 pt top, 28.19 pt right, and 38.72 pt bottom.

One print-flow repair is recommended: the second `<details>` problem is split across pages 4 and 5, leaving its question at the bottom of page 4 and its answer at the top of page 5. Add a print rule such as `details { break-inside: avoid; }` and recheck the page count. This is a readability defect, not a mathematical or clipping failure.

## Independent successor transfer: current 4df78c64

I independently rechecked the live successor `book/bridges/b12-double-bubble.html` at raw SHA-256 `4df78c64c48a399cf7c52e8948e66ca9615c779972d6ecb23e8ce288f59f6df4`. The previous report's mathematics and source-scope PASS transfers: all 94 displayed TeX expressions are byte-for-byte identical to the preserved `05fe183d…` candidate; the model derivation, figure captions/data and source limitations are unchanged. The successor adds accessible horizontal figure scrollers, responsive/print CSS including `details { break-inside: avoid; }`, updated review/status wording and links. The graph and plot SVG and CSV hashes still match the figure manifest.

My independent Chromium rerun at 1440 px and 390 px finds 92 MathJax expressions, zero MathJax errors, no failed images or page errors, and document/body widths equal to the viewport. Both 390 px figure regions are keyboard-focusable, labelled, 354 px wide with 800 px content; focusing and pressing ArrowRight scrolls each and keeps focus. Both solved checks are closed on screen and fully present in the five-page A4 PDF. I inspected printed pages 4–5: Problem 1 and its answer remain together on page 4; Problem 2 and its answer remain together on page 5. All text stays within page bounds, and the graph/plot are legible on the print pages. Local links resolve and IDs are unique.

Thus the old presentation HOLD is closed for this successor. Bounded PASS binds to raw HTML `4df78c64c48a399cf7c52e8948e66ca9615c779972d6ecb23e8ce288f59f6df4` and the original figure manifest/content. It remains a model-specific example under the declared massive scalar and forest convention, not a proof of other prescriptions or general QAP.
