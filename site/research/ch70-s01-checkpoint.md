# C70-S01 exact candidate checkpoint

Current manuscript SHA-256: `c92eab4599e8577b71adab163f8c056b54612a772014380b9300886e9fa9bd52`

## Bound verification artifacts

- Reader check: `book/research/ch70-s01-reader-check.json`, status `PASS`, bound to the hash above.
- Browser views: 1440px and 390px; 506 rendered MathJax containers at each width; no math/page errors, raw TeX, broken local links, image failures or document overflow. On mobile, the quartet diagram has a labeled focusable horizontal scroller and visible swipe/scroll guidance; its 354px viewport exposes a 720px graphic, and horizontal scrolling was verified.
- Print: A4 PDF SHA-256 `ab96a590863183b7057b2763db7e2782445c2fd43866dddc46dd3d9c411b8d3f`, 15 pages. All five required solution passages are present in extracted PDF text; mixed open/closed exercise states open before printing and are restored afterward. The actual PDF has a white page/background and prints the quartet graphic at full article width. Actual pages 4–6, 8, and the 15-page contact sheet were inspected: the four-pair contraction table, complete OPE and mode anomaly are visible without clipping or blank pages.
- Exact algebra check: `book/research/ch70-s01-exact-check.json`; 100 quartet monomials pass `d²=h²=0` and `{d,h}=N_q`; DDF residue checks for modes 1–8 and reference-shell checks pass; 24-species partition coefficients through level 8 are recorded; repeated-mode occupation norms are 2, 48 and 4 for the listed examples.
- Figure: `book/figures/ch70-s01-quartet.svg`, SHA-256 `5aaa39e675cb14cead1063e57ceec111b54b851e4e227f2421061ada4bf77bf9`; its generator and signed-arrow assertions are documented in `book/research/ch70-s01-figure-ledger.md`.

## Proof and source boundary

The theorem is restricted to the stated free open-string Fock representation, `D=26`, intercept `a=1`, fixed finite level, nonzero `p⁺`, and ghost-number-one relative BRST cohomology. It does not claim the `p⁺=0` sector, absolute cohomology, interactions or a global direct-integral theorem. The quartet proof uses an explicit finite recursive lift. The relative physical form is sesquilinear with the `c₀` insertion, and the DDF norm is given in the occupation basis.

The manuscript now derives the BRST-current self-OPE and intercept boundary from the displayed CAR/Wick contractions, including all four double pairings, the vanishing single-contraction terms, improvement term, contour-mode residue, and the `−c₀` shift between SL(2) and down-vacuum normal orders. Terra36 gave the standalone derivation a bounded mathematical PASS before integration; integrated chapter review is still pending. Polchinski, *String Theory*, vol. 1, §4.3, Eq. (4.3.10), p. 133, is a comparison citation only. The source ledger records PDF text extraction, not direct original-page image inspection. Original-source page-image coverage for the history section is incomplete as itemized in that ledger.

## Review status

Terra36 recorded a bounded mathematics and reader PASS for this exact hash in `book/reviews/ch70-s01-mathematics-terra.md`, including the integrated Wick calculation, finite lift, DDF proof, relative form, mobile navigation and actual print. The review accepts only the stated free critical `p⁺≠0` relative sector. Full original-paper page-image collation and broader string-theory extensions remain outside the accepted scope. Any later manuscript change requires rebinding the browser, exact algebra, figure and actual-print checks and obtaining a fresh review.
