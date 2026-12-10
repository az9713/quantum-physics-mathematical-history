# C47 restart checkpoint — author freeze

Status: chapter text is frozen for independent Terra review. This is not acceptance. Author model label: gpt-6-luna. Exact HTML SHA-256: `ef8bece88863e19c91e4d888e5a4b03a7fcc05e0a3007422ed2e0007a5a95a4a` (also recorded in `book/research/ch47-author-freeze.json`).

## Work completed

- Wrote `book/chapters/ch47.html` with conditional Dirac quantization, two regular patch potentials, transition winding, explicit line-bundle gluing, holonomy/string qualification, and charge-monopole operator identities. Four problems have complete solutions.
- Corrected and visually rechecked all 28 display formulas after Terra found damaged delimiters and missing mathematical parentheses. Browser reports 281 MathJax containers, no unprocessed TeX, zero MathML/SVG MathJax error nodes, and zero document overflow at 1440/390.
- Figure/code/data are `book/figures/ch47-patches.svg`, `book/code/ch47_figure.py`, and `book/research/ch47-figure-data.json`. Unit-circle tests: 361 samples, radius error 1.11e-16, endpoint gap 2.45e-16, tolerance 1e-12. Figure visually inspected; overlap band explicitly marked as a subset of the full overlap.
- A4 print output: `book/research/ch47-print-check.pdf`, 13 pages; first page and final bibliography page inspected at readable scale; bibliography dates retain spaces as ordinary text.
- History/source limits and claim/equation/notation/remaining ledgers are in C47-prefixed JSON. Dirac 1931's local PDF is a retypeset transcript, not a facsimile; original page images remain unavailable. Dirac 1948 pp.817-830 are visually inspected. Wu–Yang 1975 and both distinct 1976 papers have separate entries and access limits.

## Remaining obligations

1. Terra final mathematical review and any requested repairs, especially necessary-vs-sufficient angular-multiplet language and all TeX.
2. Terra final history/source review, especially D31 original page limitations/date discrepancy and D48 equation (73) units.
3. Original page images for D31, Wu–Yang 1975, Wu–Yang 1976 monopole harmonics, and Wu–Yang 1976 classical Lagrangian remain unobtained. Do not imply visual original-page verification.
4. No global SU(2) lift, self-adjoint closure, actual multiplet existence, or monopole-harmonic completeness is claimed.

Next step: root routes final independent Terra review at the frozen hash; author repairs only in C47-owned files and reruns affected checks.

