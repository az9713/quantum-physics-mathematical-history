# C66 author checks

**Frozen author candidate:** `book/chapters/ch66.html` SHA-256 `6acad01ba7a758bcd83651fbf1c5ebcc1ce3b0e205bfd5cfc5b7348201c98f15`.

## Reproducible checks

- `python book/research/ch66-author-verify.py` passes: no missing local paths or fragment targets, duplicate IDs, control bytes, unescaped HTML angle signs inside TeX, or unbalanced delimiters. It finds 18 consecutive numbered display equations and five complete solution panels.
- `python book/code/ch66-topology-figure.py` regenerates the chapter SVG and CSV and executes the half-turn, noncollision, and double-exchange checks. The exact outputs and limitations are in `book/research/ch66-figure-manifest.json`.
- Edge desktop render at 1440 × 1000: document scroll width 1425 px; 243 MathJax containers, 18 display equations, zero MathJax error nodes, raw delimiters, broken images, or console messages after reload. Local relative paths and anchors pass the static script.
- Edge mobile emulation at 390 × 844: document scroll width is exactly 390 px. Fifteen overwide display equations scroll inside their own wrappers and all 15 wrappers are keyboard-focusable. The figure is 354 px wide in the viewport, 900 px wide internally, and keyboard-focusable; the right-axis label remains visible after scrolling fully to the right.
- Print-to-PDF produced 15 A4 pages. Extracted PDF text contains all five “Solution” panels and the sources heading. The beforeprint/afterprint handler was exercised with `[open, closed, open, closed, open]`; all details opened for print, screen equation widths cleared, and both the original details states and screen widths restored afterward.
- Visually inspected PDF pages 3, 6, 10, and 11: Figure 66.1 has no shared-CSS duplicate prefix; both panels, the right-axis label, and (66.4) are legible; equations (66.11)–(66.14) and their tags are visible; all five solutions print across pages 10–11.

Exact browser, print and generator measurements are in `book/research/ch66-browser-check.json`. The PDF and page captures are `book/reviews/ch66-author-print.pdf` and `book/reviews/ch66-author-print-page{3,6,10,11}.png`.

## Review boundary

This candidate is frozen for independent mathematics/history/presentation review, not accepted. The full Artin presentation proof, the relative general-position lemma, the microscopic derivation and derivative control of the screened two-hole norm, original-page collation for access-limited sources, and full detector/systematics reconstruction remain explicit obligations. See the source and result ledgers and the restart checkpoint.
