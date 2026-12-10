# C49 author checkpoint — 2026-12-09

## Ownership and candidate

Assigned chapter: C49, “Lee and Yang: turning parity into an experimental question.” Owned files are `book/chapters/ch49.html` and C49-prefixed source, research, code and figure artifacts only. Current author candidate SHA-256: `f33d383e52f05372dbd7a35afb5bd99263b511a40930ca7e06cdabec849e5e5b`. Independent bounded mathematics and history/source reviews passed on these exact bytes; see `book/reviews/ch49-mathematics.md` and `book/reviews/ch49-history.md`. LY57 page-image collation remains open; this is not whole-corpus or book-level acceptance.

C45 repair duties were handled during this turn. The successor hash `e4c2906828f81bbb4d1a8a815b316831142967b857625486555da02d99fb7fe6` has Terra's bounded mathematics/source and presentation pass. Root has that confirmation. No C45 edits are pending from this author unless a new review item arrives.

## Manuscript coverage

The chapter now derives discrete-parity actions on orbital/intrinsic angular momentum, polar and axial correlations, Dirac vector/axial currents, density-operator probabilities and an even/odd amplitude-interference cancellation. It distinguishes high-precision strong/electromagnetic constraints from the untested weak sector, reconstructs the Lee–Yang oriented-beta angular model and hemisphere asymmetry, states acceptance/response controls, and derives a matched-bin double ratio, Poisson likelihood and large-count variance. It bounds the theta–tau inference by the spin/parity/orbital assumptions and the source's own data caveat.

A source-bounded bridge to the 1957 two-component proposal derives the Pauli helicity projectors, positive-energy helicity sign, massless chiral-block convention and parity sign flip. It explicitly distinguishes Lee and Yang's right-handed-screw neutrino convention from the alternative assignment considered in their paper; it does not claim the 1956 proposal or preliminary beta asymmetry measured neutrino helicity. The full V–A development is left as the C51 interface; Wu's measurement reconstruction remains with C50.

The corrected beta–gamma–gamma paragraph reports Lee and Yang's p. 256 result without a false general claim that three momenta cannot form a pseudoscalar. The hyperon discussion separates production symmetry (a), its single-definite-parity Lambda assumption and footnote caveat from decay reflection symmetry (b), whose violation the authors say implies weak-decay parity violation even for a parity doublet. No unsupported later Lee–Yang personal-history narrative remains.

All six problems have complete worked solutions. Figure 49.1 uses a desktop side-by-side SVG and a dedicated vertically stacked mobile SVG; both were visually checked. It is generated from the exact transformation: `J=(0,0,1)`, `p=(3,0,2)`, dot products `+2` and `-2`; normalized cosines are `±0.5547001962252291`. Its pixel projection now preserves the `3:2` direction ratio exactly.

## Original-source access and limits

- LY56, Physical Review 104, 254–258 (1956), DOI 10.1103/PhysRev.104.254: all five original journal pages visually inspected as page images. Local PDF and five page images retained. The 1957 erratum page text was inspected; the local scan was inaccessible.
- LY57, “Parity Nonconservation and a Two-Component Theory of the Neutrino,” Physical Review 105, 1671–1675 (1957), DOI 10.1103/PhysRev.105.1671: official APS metadata and a web-indexed transcription of the original text inspected. Direct retrieval and page-image rendering timed out; no visual page inspection or local copy is claimed. This remains a required source-review/access task in `ch49-source-ledger.json` and `ch49-later-obligations.json`.
- Bernstein's 12 May 1962 New Yorker account and the AIP 1956 manuscript catalog were inspected within their documentary limits. Dalitz (1953) and Fabri (1954) originals were not obtained and supply no technical claims in the chapter.
- Wu et al. is only an interface citation for C50. Wu et al. footnote 4 continues at the top of p. 1415 before the separate Garwin–Lederman–Weinrich letter starts.

## Executed checks and artifacts

- `python book/code/ch49-author-check.py`: 12 section headings, 328 TeX spans, 6 solution blocks, 26 unique IDs, zero duplicate IDs/broken local links/parser errors/raw `<` in math.
- `python book/code/ch49-parity-figure.py`: executed and passed exact integer-dot and 1e-15 cosine assertions. Figure SHA-256: `c81a68e9d3f9637e3b68b6f0a23c5e149b8a708ee96176225f561530c71c3f47`.
- `python book/code/ch49-browser-check.py`: MathJax awaited. At 1440 and 390 px: document width equals viewport, 326 MathJax containers, 0 MathJax errors, 0 MathJax error nodes, 0 broken images, 0 document overflow, 12 headings and 6 solutions. The 390 px figure now loads the stacked mobile SVG; both parity panels and labels were visually inspected. Actual 18-page A4 PDF `book/research/ch49-print-check.pdf` includes text markers from all six solutions (942,680 bytes). A mixed state `[open, closed, open, closed, open, closed]` opened all six for print and restored exactly afterward. The A4 print used 12 mm vertical and 10 mm horizontal margins after restoring a print-width viewport; it contains no trailing blank page and rendered page corners are white. Screenshots are `ch49-opening-1440.png`, `ch49-opening-390.png`, `ch49-neutrino-1440.png`, `ch49-neutrino-390.png`, and `ch49-figure-preview.png`.
- Current outputs/ledgers: `ch49-browser-validation.json`, `ch49-equation-ledger.json`, `ch49-proof-ledger.json`, `ch49-source-ledger.json`, `ch49-figure-results.json`, `ch49-figure-manifest.json`, and `ch49-later-obligations.json`.

## Current disposition

Independent different-model bounded mathematics and documentary/history review passed at SHA-256 `f33d383e52f05372dbd7a35afb5bd99263b511a40930ca7e06cdabec849e5e5b`. Independent browser and A4 print checks passed on the same bytes. Preserve the original-page-image limitation for LY57 and the uninspected Dalitz/Fabri originals; neither is represented as having been inspected. Root owns book-level integration and any remaining source-access decision.
