# Chapter 45 author checkpoint

Successor repair candidate after two review-scoped analytic clarifications. Chapter: `book/chapters/ch45.html`; current SHA-256 `e4c2906828f81bbb4d1a8a815b316831142967b857625486555da02d99fb7fe6`. This exact candidate is sent to Terra/root for mathematical recheck. The prior freeze `1b94cb8ed4143f3ef4527c1b1128533ae65ccdc48b08632693be1da897766bb0` remains superseded for review. Scope is only C45 chapter and C45-prefixed artifacts; no shared metadata/CSS edited.

## Complete work

- §§45.1–45.6: second-moment polarization; Jordan identity and trace/unit/simple-ideal reduction; primitive frames and Peirce joint spaces; rank-two spin factors and faithful exterior-algebra Clifford representation; coordinate Jordan proof for the 27-dimensional Albert algebra; exact real associative-corner obstruction.
- The Albert proof now derives the Cayley–Dickson component identities from the printed quaternion decomposition and verifies the edge-specific automorphism. Independent Terra narrow check confirmed the Cayley–Dickson identities, cross terms, corner map and η chain. Exact rational audit `book/code/ch45_exceptional.py` reports 531441 polarized basis evaluations, zero residuals. Code is supporting evidence; the chapter gives the proof.
- §45.7: conditional CPT theorem for a neutral Hermitian scalar multiplet. The theorem now states Fourier–Laplace uniqueness, edge-of-the-wedge uniqueness and the endpoint distributional limits along the chosen complex-boost paths as analytic hypotheses. The text derives tube uniqueness from the Cauchy–Riemann equation after Fourier transformation, applies the one-variable identity theorem to the connected in-tube boost orbit, regularizes a real Jost vector as `xi - i epsilon e_0`, gives the past-timelike margin through `theta <= pi-delta`, then takes the stated boundary limits and transverse half-turn. The same-backward-tube comparison, reversed differences and complex-smearing rule `f^Theta(x)=overline(f(-x))` remain explicit. New analytic-bridge proof and frame correction require Terra recheck; previous narrow validation applies only to the old hash.
- Four problems have complete worked solutions. Source records distinguish originals actually inspected from bibliographic antecedents and modern reconstructions. Claim/source/figure ledgers are `ch45-claims-ledger.json`, `ch45-source-ledger.md`, and `ch45-figure-manifest.json`. A recent provenance audit corrected the Jordan 1933 title/DOI and restricted JvNW/Lüders page claims to pages actually seen.
- Inline CPT geometry figure is equation-defined and schematic; rendered screenshot `ch45-cpt-figure.png`, label bounds checked against SVG viewBox.

## Executed checks

- `python book/code/ch45_exceptional.py`: exact Fraction arithmetic, dimension 27; 531441 polarized identity basis actions; 0 nonzero residuals. Output: `book/research/ch45-exceptional-audit.txt`.
- `python book/code/ch45_validate.py`: Python 3.13.5, Playwright Chromium; MathJax awaited. Structural IDs/local links/TeX delimiters checked. Desktop 1440 px and mobile 390 px: 443 MathJax containers, 0 MathJax errors, 0 page errors, 0 missing images, no document overflow. Wide equations stay in local horizontal scrollers. Print media shows all 4 worked solutions: 0 hidden solution paragraphs; a synthetic mixed open/closed state was opened for print and restored exactly afterprint. SVG text has no out-of-viewBox elements. Report/console: `ch45-validation.json`, `ch45-validation-console.txt`; screenshots: `ch45-desktop.png`, `ch45-mobile.png`, `ch45-cpt-figure.png`.

## Source limits and remaining reviews

- Original JvNW scan pages actually inspected: 29–31, 41–49 and 56–64. Albert 1934 pp.65–73, Albert 1950 pp.372–374, Jost 1957 pp.409–416 were inspected. Lüders pages inspected: introduction, 4–5 and 12–17. Hall–Wightman printed pp.33–37 were inspected. Jordan 1933 is bibliographic only. No claim of complete contribution-corpus or biography coverage.
- No full Jordan classification is proved; the theorem boundary is explicit in §45.11. CPT does not prove interacting-field existence and is restricted as stated.
- Request root to route independent different-model mathematics and history/source reviews of this exact SHA. Any whole-chapter acceptance remains theirs.
- C36: handoff says frozen candidate ba802a…; current `book/reviews/ch36-review-checkpoint.md` shows the independent mathematics review is incomplete and no acceptance has been issued. Root reports independent mathematics and history PASS at ba802a68fe1be488bc83128bd1f158a275010d3c802dba12e7fc1163bff1d557. No C36 repair finding assigned in this turn; it remained untouched.


## Successor repair log — 2026-12-09

Root authorized two C45 repairs from Terra's bounded review. In §45.4, the spectral frame split now includes `e_0=e-sum_{lambda != 0}e_lambda`, proves it is idempotent and orthogonal from the interpolation identities, and counts it when showing that a nonproportional element splits the internal unit. In §45.7, the previously abbreviated real-to-complex covariance step is expanded as above; real covariance plus tempered Fourier–Laplace uniqueness yields equality inside the tube, and the regularized boost path avoids assuming boundary equality at timelike points.

Latest executed author validation after both repairs and the final Problem 3 wording correction: `python book/code/ch45_validate.py` passed desktop 1440 and mobile 390, MathJax 488 with zero errors, zero page errors/missing images, local links resolved, balanced delimiters, no document overflow, all four solutions visible in print and disclosure states restored. The final validation hash is `e4c2906828f81bbb4d1a8a815b316831142967b857625486555da02d99fb7fe6`; the zero-eigenvalue split criterion, common tuple regularization, escaped MathJax comparisons and precise Problem 3 wording are included. Independent mathematical recheck is now pending.
