# Current exact-hash author checks — compact-positive-ξ successor

Exact candidate `book/chapters/ch61.html`, SHA-256 `3ab52748447368c81738b1ebfd4df86c30dd4c4bfb1c4825f8941cb59666112b`; byte-exact predecessor B3D6 `b3d6f0344d63d002e8454523f1cd158f99ce030c019871ffa42dc457eb6b6c0b` is preserved as `ch61-xi-compact-predecessor-b3d6.html`. The exact integration delta is `ch61-compact-xi-integration.diff` (SHA-256 `bc228a90cb605adfe17d8b27b61eda24d2a25c68cde241be7072d179259c3f41`).

Section 61.6 now includes the compact-ξ graphwise result after the ξ=1 reduction. The proof note is `ch61-compact-xi-b12-extension.md` (SHA-256 `643bc723d849898fd0701510ec992492364f80647a72bdb9a0ffac718e9f5f21`), independently passed within its stated interface by Terra36 and Terra44; their reports are `../reviews/ch61-compact-xi-b12-terra-review.md` and `../reviews/ch61-compact-xi-b12-terra-audit.md`. The claim is restricted to fixed connected 1PI graphs under the explicit split-line B12 forest prescription. It does not claim unsplit/conventional BPHZ equivalence or any QAP/Slavnov/cohomology/anomaly/stability result.

Author exact-hash browser check (`ch61-browser-check.json`, SHA-256 `6415e7f3e2eed8d51ea4e5ec24cd986951a3211e389c6fc5f27bac1baf868f74`): 1440 px and 390 px have zero document overflow; 621 MathJax containers, zero errors/raw delimiters; no broken images, local links, duplicate IDs or page errors. There are 57 ordered equation tags through (61.43); all six solutions appear in 28-page A4 while mixed disclosure states restore, and text extraction finds no off-page blocks. Pages 18–19 were visually inspected after reflowing (61.42); its full contact term and equation tag are inside the page. Integrated Terra36 exact-hash review is pending.

# C61 author verification record

Candidate HTML: `book/chapters/ch61.html`
SHA-256: `b3d6f0344d63d002e8454523f1cd158f99ce030c019871ffa42dc457eb6b6c0b`

## Browser and MathJax

`ch61-browser-check.py` was run against the current candidate bytes in Chromium. At 1440 px and 390 px, document overflow is 0. Each view renders 587 MathJax containers, with 0 MathJax error nodes, 0 raw delimiters, 0 failed images, 0 duplicate IDs, and 0 page errors. Static inspection finds 531 inline and 56 display delimiters, ordered tags (61.1)–(61.39) (53 tagged displays including lettered subequations), no unescaped `<` in TeX, no control bytes, and no missing local file links. The 390 px figure is a 354 px focusable scroll region with a 900 px image; it can be scrolled fully to the right.

## Print

A4 output: `ch61-author-print.pdf`, 27 pages. Text-bound check: 0 off-page blocks. The actual PDF contains all six complete solutions. Before print, disclosure states were `[open, closed, open, closed, open, closed]`; after print they were restored exactly. The figure is on page 13; title and contents page, equation page, figure page, final sources/status page, and the new graph-reduction pages 15–18 were visually inspected. All new equation tags are visible. Print page backgrounds are white.

## Computation and figure

`ch61-scattering.py` executed in the recorded Python/NumPy/Matplotlib environment and regenerated the JSON/SVG/PNG. Checks include normalized totals 1 at x=0.5, −2 at x=2, −8/7 at x=8; limit −1; tree coupling 0.1294867982; largest tree partial wave 0.0154563480; mass-criterion ratio 2.8944050182 (712.6604 GeV at v=246.22 GeV); one-sided Gaussian tails 2.8665157e−7 (Z=5) and 1.8175079e−9 (Z=5.9). The SVG/PNG were inspected at native size; the figure has no curve bridge across the omitted pole band.

These are author checks, not independent acceptance. See `ch61-browser-check.json`, `ch61-figure-manifest.json`, and `ch61-equation-ledger.json` for machine-readable evidence.


## Successor print inspection

The exact successor HTML hash is `b3d7b2e5a9b568ce581db756105041ff1574a4b2eb6f7a634d201b7aabd71c3c`. The regenerated 19-page A4 PDF was visually inspected at pages 2 and 4 after reflowing equations (61.5) and (61.12); each right-hand equation number is now fully inside the printable page. Exact-hash browser report remains `ch61-browser-check.json`: both 1440px and 390px have zero document overflow, all 355 MathJax containers render without errors, all six solutions print while mixed disclosure states restore, and every horizontally overflowing display is keyboard focusable and labeled.

## C61 source-extended Slavnov successor checks

Exact candidate: `book/chapters/ch61.html`, SHA-256 `A06B111C1F5E0C1FC96056010D8117A1599DB72C3EF2C7810190412F2CFA43A2`. Predecessor: `FC4FD1D30ADEC92F26FB438BCCC6BB4D12FB3B82805B507748339B9B57C671F8`; exact predecessor reconstruction is stored at `book/research/ch61-st-counterterm-predecessor.html` and the unified delta at `book/research/ch61-st-counterterm-integration.diff`.

The successor adds the classical source-left Slavnov algebra and explicit ghost-derivative signs; defines the right-on-first/left-on-second canonical bracket using (q^*=(-1)^{|q|}K), so (c^*=-L); proves nilpotency directly on the even/odd coordinate pairs and includes the (b,\delta_L/\delta\bar c) cross term; and derives one bounded BRST-closed (F^2) counterterm direction. It also adds the separate ghost-number-zero stability classification as assumption (v), not a proved result. Terra36 passed the research note and exact integrated HTML candidate; reports: `book/reviews/ch61-st-counterterm-terra-review.md` and the addendum in `book/reviews/ch61-mathematics.md`.

Author exact-hash check: 1440 px and 390 px both have zero document overflow; 505 MathJax containers, zero errors, raw delimiters, duplicate IDs, failed images, or page errors; all six solutions appear in a 24-page A4 PDF and mixed disclosure states restore exactly; no off-page text. Visually inspected actual PDF pages 6–7, including equation (61.16d) and the coordinate proof. Full general-(\xi)/loop equivalence, BPHZ forest/locality, QAP, and selected-model ghost-number-one/zero cohomology/stability remain open.

## Historical-credit citation successor

Historical-citation successor before the final pagination qualification: `382b5b9cc9a3b83cd4a75e3319a90b1ed62d151dab318b2aed97557ad8f73c91`; exact predecessor `a06b111c1f5e0c1fc96056010d8117a1599db72c3ef2c7810190412f2cfa43a2`; unified delta `book/research/ch61-historical-citations.diff`. The chapter and source ledger add source-bounded Taylor (1971), Slavnov (1972), Zinn-Justin (1975 proceedings), and Batalin–Vilkovisky (1981) citations, while preserving the inspected BRS and Tyutin access limitations. This distinguishes the later source/antifield framework from ’t Hooft’s 1971 massive-vector work and limits the displayed BV bracket to a classical antibracket; no BV Delta/quantum-master/contact-term result is asserted.

Exact-hash rerun passed: 1440/390 zero overflow, 505 MathJax containers and zero errors/raw delimiters, no failed image/local link/duplicate ID, all six solutions in 25-page A4 with mixed disclosure states restored, no off-page text. Independent Terra36 history/citation recheck pending.

## B12 graph-reduction integration successor

The exact predecessor E639 is preserved as `ch61-xi1-b12-predecessor-e639.html`; the successor delta is `ch61-xi1-b12-integration.diff` (SHA-256 `441d82f628b85f8cc301eb662e8110182749ba5bf6b890ca9b8c7a23ebb07a13`). The integrated chapter SHA-256 is `43814c5ba58e32d3f5eb0f7ed05762e12ea4bf4040936eb465a031dc6193974a`.

The new §61.6 proof maps the selected \(\xi=1\), fully massive broken-SU(2) action to B12's frozen complete-independent-boundary, inside-first forest theorem: it derives the positive Euclidean denominators and action vertex degrees, displays the FP operator, proves the auxiliary-b partial-matching contact identity, derives the nonpropagating-source power count and finite component reduction, and states the fixed-graph convergence result. It also translates the symmetric ghost/source dimensions used for graph counting into the distinct cohomology grading; a ghost-number-one breaking of cohomological dimension at most four must be allowed symmetric dimension five. Terra36 passed the exact note's mathematics; Terra44 passed the B12 interface. This does not prove equivalence with a conventional BPHZ prescription, QAP, source-extended H¹/H⁰ classification, anomaly cancellation, or a general-\(\xi\)/loop equivalence theorem.

Author exact-hash rerun on the first integration 43814: 1440/390 zero document overflow; 586 MathJax containers, zero formula errors/raw delimiters, no failed images, page errors, duplicate IDs, or broken local links; 53 numbered tags (61.1)–(61.39), no control bytes or unescaped TeX `<`; 27-page A4 contains all six solutions and restores mixed disclosure states. Actual pages 15–18 containing the derivation and dimension conversion were visually inspected; equation tags (61.35)–(61.39) are visible. Terra36 then flagged that the conditional paragraph assigned symmetric dimension five to the ghost-number-zero counterterm rather than its ghost-number-one variation. That exact sentence was corrected in the current B3D6 successor; the predecessor 43814 and one-line `ch61-grading-fix.diff` are retained.

## Current integrated candidate B3D6

Current exact HTML SHA-256: `b3d6f0344d63d002e8454523f1cd158f99ce030c019871ffa42dc457eb6b6c0b`. Terra36's integrated bounded mathematics/presentation PASS conditional on the exact B12 theorem is in `book/reviews/ch61-xi1-b12-reduction-terra-review.md`. It verifies the corrected \(\Xi_n\) ghost-number grading, source map, auxiliary-b contacts, power count, and assumptions; independently checked 1440/390 and visually inspected A4 pages 15–17 with equations (61.35)–(61.39). The reviewer did not repeat mixed disclosure-state interaction; the author check did and found exact restoration. QAP, standard-BPHZ equivalence, source cohomology/anomaly/stability, general-\(\xi\)/loop ET, and full original-page source collation remain open.

## Earlier source-credit candidate E639DEB5

Exact HTML SHA-256: `e639deb5c5254310ec349ae858ec523b04eebdaaccf6b1cf054f4301f95ff2a3`; byte-preserving historical delta: `ch61-historical-citations.diff`. The final source-ledger paragraph distinguishes MathNet’s English pagination 99–104 for Slavnov (1972) from 99–107 in other indexes, pending original English-page inspection. Author check rerun on these bytes: 1440/390 zero overflow; 505 MathJax containers, no errors/raw delimiters; no broken images, duplicate IDs or local links; six solutions appear in the 25-page A4 output while mixed disclosure states restore, and no text is off-page. Terra36’s bounded historical-credit/source recheck PASS is recorded in `book/reviews/ch61-historical-credit-terra-review.md`; the integrated math/browser checks and all-orders/source limits remain scoped as stated above.
