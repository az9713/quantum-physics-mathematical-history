# C07-S01 repair checkpoint — Bose 1920

Status: author repairs complete; independent Terra recheck pending. Author model label: `gpt-6-luna`. This is not independent acceptance. Only the C07-S01 supplement and its prefixed sources, ledgers, code, and figure artifacts are owned here; reviewed main Chapter 7 and shared CSS were not edited.

## Current candidate

- Chapter SHA-256: `53fbe956847989d23d8bdf75b5b00f4cd0c86940411c9db37236ed2cf9603e3c`.
- Original journal scan: `book/research/ch07-s01-philmag-v40-1920-ia.pdf`, SHA-256 `102a0e6ec13708db7c46cfa5c0bbcd8d356ce4589ca245a915f365bae89f6c43`; original volume contents and printed pp. 619–627 visually inspected. Technical sources are the original bound-volume page images; the reprint is a secondary cross-check.
- Source finding repaired: §7.S1.8 now accurately describes Bose writing the angular action as a quadrature, differentiating in `D`, reducing the derivative to complete `K` and `E`, then expanding; verified against original pp. 622–623.
- Domain finding repaired: equations (7.S1.30–31) state the nondegenerate perturbative inversion requires positive angular integers `n_phi > 0` and `n_theta > 0`; zero-action boundaries require separate limits.
- Print finding repaired with chapter-local CSS: A4 page size, 12 mm top/bottom and 10 mm side margins, white print background. No shared CSS edits.

## Regenerated checks

- Chromium reader at 1440 and 390 CSS px: zero horizontal document overflow, broken local targets/fragments/images, console errors, or MathJax errors; 31 display equations render. Details: `book/research/ch07-s01-browser-check.json`.
- A4 PDF: 13 pages, SHA-256 `52e4402c1af0bbbbfba0dcd0d3add7ca509211816886b39682d3e96823c714e6`. Every extracted text bounding box remains within its 594.96 × 841.92 pt page. Pages 1, 7, 9, and 13 were rendered and visually inspected; page 9 no longer clips at the page edge. Details: `book/research/ch07-s01-print-review.json` and `book/research/ch07-s01-print-check.pdf`.
- A second repair-specific checkpoint is in `book/research/ch07-s01-luna-repair-checkpoint.md`.

## Remaining scope limits

1. Terra must independently recheck both repairs and the exact chapter hash before any bounded acceptance.
2. The small-`D` remainder constant is finite only on the stated fixed-`ρ` compact nondegenerate branch; no numerical value is supplied.
3. No empirical line dataset or fitted/validated core dipole is supplied. The energy shifts are conditional model consequences, not measured term values.
4. The separate Bohr, Sommerfeld 1916, Sommerfeld–Kossel 1919, and Landé references are not technically collated here; Landé’s abbreviated item remains unidentified.
5. The broader Bose corpus audit remains open.
