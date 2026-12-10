# C58 restart checkpoint — 9 December 2026

## Assignment and scope

Own `book/chapters/ch58.html` and C58-prefixed research/source/review artifacts only. Shared metadata, shared CSS and other chapters are outside this assignment. C58 independently proves the flavor-tensor decompositions it uses; no B05 lemma or C57 theorem is assumed. The flavor labels use (S(s)=-1), (S(\bar s)=+1), (Y=B+S), (Q=I_3+Y/2).

## Author state

The chapter is complete for independent review. It contains seven numbered sections, stepwise proofs of (V\otimes V^*=1\oplus8) and (V^{\otimes3}=10\oplus8\oplus8\oplus1), charge/strangeness bookkeeping, a conditional weak-current rate derivation, an explicit one-body isospin-selection-rule proof, bounded documentary history, six worked solutions, and a generated exact-arithmetic figure.

## Source limits

Gell-Mann's original two page images and selected pages from both Zweig CERN report versions were visually inspected; the source ledger records exact page coverage. Petermann's receipt date is limited to the available CERN slide text extraction and bibliographic metadata. Neither the Petermann full paper nor slide image was directly inspected, so the chapter draws no conclusion about conception, circulation, scope equivalence or motives from that date.

## Verification on current bytes

- Desktop viewport 1440 px and mobile viewport 390 px: 369 MathJax containers, zero MathJax errors, no horizontal page overflow, figure loads, both data tables remain focusable scroll regions.
- Browser page errors and local-link failures: zero.
- Actual print-to-PDF: 13 pages, no blank pages, all six solution headings and five key passages from the initially closed solutions present; alternating open/closed states are opened during print and restored afterward. Text bounds are 28.5–567.7 pt on the 595.9 pt A4 page width; page 2 and the exercise page were visually checked.
- Figure generator `ch58-make-figure.py` rerun; exact rational assertions pass and generated SVG SHA-256 is `8b7892e2b8c2e581c5ef97aa94a9659cf0a9258af9df7666df375c7885fbe456`.
- Rate ratios state (C\ne0), positive masses, nonzero (cos\theta), and a positive reference integral. For the exact necessity of the matched-factor condition, (sin\theta\ne0) is required; at (sin\theta=0), Γ0 remains positive and Γ1 vanishes, so the ratio is zero without that condition. The selection rule states the charged (s\leftrightarrow u) scope explicitly.

## Author-frozen files

- `book/chapters/ch58.html`
- `book/research/ch58-constituent-map.svg`
- `book/research/ch58-make-figure.py`
- `book/research/ch58-figure-manifest.json`
- `book/research/ch58-browser-check.py`
- `book/research/ch58-browser-validation.json`
- `book/research/ch58-source-ledger.md`
- `book/research/ch58-proof-ledger.md`
- `book/research/ch58-equation-ledger.md`
- `book/reviews/ch58-author-check.pdf`

Independent author-freeze SHA-256 for the chapter HTML: ffbe33286dc134b6def2124c83648603b27ecc147ad4470789d0b5106ac9a0a5 (also recorded in `book/reviews/ch58-review-handoff.md`).
