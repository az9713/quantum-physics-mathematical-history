# C50 author checkpoint

Updated 2026-12-09. Ownership is limited to `book/chapters/ch50.html` and `ch50-*` artifacts. The author candidate is **82ea283f6de5d49417cd0c6181ebfab53b0f3835c3c98f3ca0caf5bec778d871** (45,540 bytes). Hold these HTML bytes during independent review. Do not modify C39 or shared metadata/CSS.

## Candidate contents

`ch50.html` now contains the finite-spin Gibbs trace and exact orientation/alignment moments; parity-odd beta-decay angular law and source-response count inference; the Wu–Shaknov modern polarization-state reconstruction with declared channel assumptions, Compton Klein–Nishina response and POVM derivation; explicit distinction between observed correlation and Bell tests; original-page-based apparatus, controls, authorship and dates; and eight complete solutions. It separates Wu’s team-reported polarization from a new calibration reconstruction. The three figures are generated from `ch50_compute.py`; outputs, tables, inputs and numerical checks are in `ch50-figure-manifest.json`.

## Verified primary-page scope

- Wu & Shaknov, *Phys. Rev.* 77 (1950), p.136, DOI 10.1103/PhysRev.77.136; received 21 Nov 1949. The full single page was inspected. It reports 2.04 ± 0.08 as a probable mean error and 2.00 for the source-specific finite-geometry calculation.
- Wu et al., *Phys. Rev.* 105 (1957), starts p.1413, DOI 10.1103/PhysRev.105.1413; received 15 Jan 1957. Original pp.1413–1414 contain the main text. Footnote 4 continues at the top of p.1415 before the adjacent Garwin–Lederman–Weinrich letter. All three pages were inspected. APS metadata gives the start page only, with no ending page.
- Ambler et al. 1953 cobalt-polarization article is a metadata/source-trail citation only; its original pages remain unread. The two Ambler 1957 follow-ups are metadata-only after APS 401/403 access failures. Lee–Yang original pages and the full neighboring letter are outside this chapter’s inspected source set.

## Author verification

The single-arm Compton POVM now has the minus sign required by Klein–Nishina for the declared H/V basis and plane-angle convention; two such signs preserve the joint result. A local C50-only print override forces white paper backgrounds and black text while leaving the shared stylesheet untouched; the updated PDF page corners on pages 1, 9 and 16 sample pure white. Latest `ch50-browser-check.json` records Chrome/MathJax checks at 1440 and 390 px: zero page errors, math errors, raw delimiters, broken images, missing local files, or document overflow; all 253 formulas render. Each narrow-screen plot is keyboard-focusable, a labeled scroll region, and has a scroll instruction. Print test produced a 16-page PDF with all eight solutions present, no blank pages or replacement characters, and mixed disclosure states restored exactly. The check also includes three figure-manifest numerical validations; at 82 degrees it computes analyzing power 0.6917583897 and ideal point-scatter ratio 2.8353092860, distinct from the original apparatus-specific 2.00 and measured 2.04 ± 0.08. Static HTML checks found balanced delimiters, no raw `<` inside TeX, no corrupted control bytes, and unique ordered equation tags.

## Assigned limitations / next steps

- Terra independent math/source/presentation review is pending for this exact hash. Resolve actionable findings and then recompute the hash and all checks.
- The inspected Wu pages do not supply cascade coefficients and detector-response inputs to independently invert gamma anisotropy into the reported |P| ≈ 0.6. Gamma moments are even in the spin-temperature parameter; the sign needs independent field/hyperfine calibration. Keep the reported value attributed to Wu et al.
- The Wu–Shaknov 2.00 finite source/scatterer/attenuation integral is not independently recomputed; retain as source-reported and keep distinct from the point-scatter model.
- Obtain the full 1953 and Ambler 1957 original pages if an accessible publisher-independent scan is found; do not make technical claims from metadata-only entries. The graph in Wu et al. is viewed but not digitized because scan resolution does not support defensible coordinates.

Source/proof inventory: `ch50-source-ledger.json` and `ch50-plan.json`. Latest browser/PDF evidence: `ch50-browser-check.json` and `ch50-author-print.pdf`.

## Independent review

Terra bounded mathematics/history review passed this exact candidate hash. Reports: `book/reviews/ch50-mathematics.md` and `book/reviews/ch50-history.md`. Explicit source limitations above remain open and are not claimed as independently reconstructed.
