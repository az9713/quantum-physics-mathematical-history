# C67-S01 restart checkpoint

Last updated: 2026-12-09

## Objective

Complete a separate, self-contained supplement deriving the Chapter 67 SU(3) winding and local heat-kernel coefficient steps, then obtain exact-hash independent mathematics/history and reader review. Do not change shared index or CSS.

## Current files

- Manuscript: book/chapters/ch67-s01.html
- Proof ledger: book/research/ch67-s01-proof-ledger.md
- Source ledger: book/research/ch67-s01-source-ledger.md
- Equation ledger: book/research/ch67-s01-equation-ledger.md
- Exact computation script/output: book/research/ch67-s01-check.py and book/research/ch67-s01-computation.json

## Current mathematical content

- Chern–Simons derivative and full gauge-transform identity, including its mixed exact derivative, are expanded.
- SU(2) period is normalized from the Pauli coframe and the Gaussian derivation of Vol(S3)=2π².
- The SU(2)→SU(3)→S5 homotopy argument displays an explicit right inverse and correctly ordered ODE path lift, with projection identity proved by uniqueness for u-dot=A(t)u and v-dot=A(t)v; relative smoothing is restricted to smooth boundary/collar data; the continuous disk extension is made equal to its smooth boundary map on a collar before smoothing, and Sard on the projected disk gives the boundary-fixed contraction.
- The flat transport recursion derives E²/2, D²E/6, and Ω²/12; the local invariant basis is exhausted.
- The γ5 trace uses the Chapter 67 sign convention and yields positive +g_s² F F-tilde/(32π²).

## Exact current candidate and checks

- Current manuscript SHA-256: 099ef23a818e119e4ef15a758b8ac511700bcc553b9259f03a04990e50456f25.
- Exact arithmetic run is in ch67-s01-computation.json and binds to that manuscript hash. It verifies 1/2, 1/6, and 1/12 transport factors; the SU(3) tangent right inverse; positive gamma/color coefficient; unit SU(2) period; and the radial Gaussian integral.
- Desktop/mobile reader results are in ch67-s01-browser-results.json: 295 MathJax containers, zero MathJax errors, no page errors or failed requests, zero document overflow at 1440 and 390, all local links found, and the four solution details restore their mixed initial state after print.
- Actual A4 PDF: ch67-s01-print.pdf, SHA-256 32c253852b625ab9789dc5eea00d465c1ae01de6276d17866a2d476b6c07aa69, 10 pages. The three-row (67.S01.11), its correctly placed O(s³) remainder, and its tag were visually inspected in actual PDF page 7. ch67-s01-print-results.json confirms all four solution passages, no empty pages, no word bounds violations, and zero red error pixels. Contact sheet and reader screenshots were visually inspected.
- Mobile SVG figure screenshot: ch67-s01-figure-390.png; responsive labels and the corrected supplement figure number are visible.

## Final status and explicit inputs

- Terra bounded mathematics PASS is recorded in book/reviews/ch67-s01-mathematics.md on the exact hash above. The main C67 integration successor was separately verified at hash dbd0171bee5a59bffc490edac762d906a16d97a286cce39583459b7121504724; see ch67-s01-main-integration.json.
- The supplement explicitly names the degree/fundamental-cycle theorem, Sard's theorem, relative smooth approximation with smooth collar data, local smooth sections, and the finite-dimensional ODE existence facts. The local elliptic heat-kernel parametrix existence is an analytic input; the recursion and coefficient are derived. Global heat semigroup identification additionally assumes semibounded self-adjoint realization and suitable bounds.
- Main C67 original-source limitations remain unchanged in ch67-source-ledger.md. No primary axion-paper access claim was added.
