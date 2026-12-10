# C65-S01 proof and source handoff (author; review pending)

Candidate HTML SHA-256: 1d9f6178877ba88ca91e1f66343e09d66c16e4167fc33bf20b1a952a21e48b2b. Model and limits are stated in the chapter. No independent mathematical or historical verdict is asserted.

## Proof inventory
- (1)–(6): square-root SU(2) coordinates, expansion, full off-shell four-point vertex, on-shell tree and independent local on-shell structures. Tadpoles vanish only for this massless dimensional-regulator calculation.
- (7)–(8): Feynman parameter, Schwinger/Gaussian integral, constant 2, tensor moments from Lorentz symmetry and scaleless terms. Generic nonzero invariants, continuation and limiting boundary values are explicit.
- (9)–(13): flavour contractions and all three channel bubbles; retain d-dependence in coefficients through epsilon times pole, including finite polynomial. SymPy scripts ch65-pion-loop-terra-bubble.py and ch65-s01-check.py support arithmetic; they do not replace proof.
- (14)–(15): cancellation using bare couplings and fixed-bare scale derivative, including F_d power and common mu factor. Local renormalized constants remain inputs.
- (16)–(19): isospin projectors, physical cut, angular convolution and order-bounded two-pion unitarity; partial-wave optical theorem is an independent normalization/sign check, not a derivation of counterterms. Three solutions are printed in full.

## Source access and limits
- Weinberg, Physica A 96 (1979), 327–340, DOI 10.1016/0378-4371(79)90223-1. Main chapter source ledger records its actual original-page access. General context, not source for asserting the displayed loop.
- Gasser and Leutwyler, Annals Phys. 158 (1984), 142–210, DOI 10.1016/0003-4916(84)90242-2. Indexed transcription consulted, not original full page images; cite only as general framework. Transcription credits earlier massless results to Lehmann and related work by Ecker and Honerkamp.
- Igi and Hikasa, arXiv:hep-ph/9807326v1, PDF book/research/ch65-s01-igi-hikasa-v1.pdf SHA-256 142fead1cbcf93429a1d02a0040fcb04736d0297df9cd1d555e49551d903f59b. Visually inspected pp.8–10, particularly Eqs. (4.2), (4.4), (4.6); their exponential coordinates and finite subtraction are distinct conventions. This is a comparison, not the proof.
- Not covered: massive amplitude, external sources, general off-shell p4 operator classification, multi-loop terms, QCD derivation, uninspected original page images or full original historical corpus.

## Checks and handoff
Author SymPy checks pass. Chromium 1440 and 390: 183 MathJax containers, zero MathJax/page errors, no broken images/internal anchors or document overflow. A4 actual print has seven populated pages, all details opened for PDF and restored to mixed state. PDF word boxes x 28.5–567.13 pt in a 594.96 pt page; page 3 inspected after reflow and new projector block inspected on page 5. Independent Luna reviewer must audit every proof, source and output; figure not claimed or required by this narrowly defined supplement.

## Reviewed successor
Luna independent mathematics report covers 1d9f6178877ba88ca91e1f66343e09d66c16e4167fc33bf20b1a952a21e48b2b. Reader-facing status/title successor is 77ac0705a5a9d3c390aada4d068d0273759c996df38d64976736aa9e7b9a4416; preserved predecessor and exact diff ch65-s01-reviewed-successor.diff. Transfer is requested from the independent reviewer, not presumed. Author rerun at successor: 1440/390 fit, 183 MathJax, zero reported errors; seven-page PDF ce6619a48fb4f40f77f2500a0fbacc10f6c62d6033a98b9b55a8a2363b7800ce, all solutions and text bounds pass.
