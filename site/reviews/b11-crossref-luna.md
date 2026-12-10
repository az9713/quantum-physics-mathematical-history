# B11 cross-reference transfers — Luna

## Exact artifacts checked

This was a static text/diff check only; no C43 or C45 browser, preview, or print rendering was opened.

- C43 main chapter: `book/chapters/ch43.html`, SHA-256 `5aacde0c2c783c960e611a712426d420c6db983840d3d11d9b25eea80441c8b8`. The held candidate `book/research/ch43-candidate-5aacde0c.html` has the same hash. I checked the exact one-paragraph insertion in `book/research/ch43-5aacde0c-successor.diff` against its stated predecessor `77a5ce4a…`.
- C45 main chapter: `book/chapters/ch45.html`, SHA-256 `a0d037b3c9a2b208b3d4af27c215d5dcda95dcd86f595d94461bf43429b17278`. The held candidate `book/research/ch45-candidate-a0d037b3.html` has the same hash. I checked `book/research/ch45-a0d037b3-successor.diff`, the one-paragraph insertion from predecessor `5a539995…`.

## Findings

Both inserted pointers match the reviewed B11 scope. C43 directs readers to B11 §§8–9 for functional-axiom local cyclicity and finite-component wrong-statistics, with positive Hilbert metric, joint forward-cone support, and adjoint/relative-locality assumptions made explicit; it preserves the separate positive-mass hypothesis in C43 and does not claim general unbounded-field-first equivalence or interacting-field construction. C45 points to B11 §§1–10, states that joint cone support is a postulate in that functional formulation, and leaves field-first equivalence open. Those qualifications agree with the B11 mathematics review at its held exact successor `f9289fa14647d6531bcd353bb7c8313f99d223962d1da60521a5f2191078dfc9`.

The local relative links in both insertions target `../bridges/b11.html`; this path exists. I make no browser, rendering, or print claim for either main chapter. The two exact-hash pointer transfers pass within this static scope.
