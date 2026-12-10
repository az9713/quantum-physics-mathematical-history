# Chapter 40 author checkpoint

Status: complete author draft through §§40.1–40.14; all six problems include worked solutions. Awaiting Terra's fresh independent review on the exact hash below. Do not describe as frozen or accepted until that review passes and all findings are repaired.

- Manuscript: `book/chapters/ch40.html`
- SHA-256: `0934f29f86c4ee982f275bb6345abb9b29738742dd09a2b07f97899991cb8477`
- Bytes: `93148`
- Equations: (40.1)–(40.49); source, result, equation, notation and figure ledgers are in `book/research/ch40-*.json`.

## Historical source repairs

The pion letter's 1952 values 21±8, 31±9, 52±6, 66±6 and 60±6 mb are identified as transmission-derived total negative-pion hydrogen cross sections, not elastic-only values and not the Rochester excerpt's data. APS titles/DOIs were corrected for Phys. Rev. 81.683, 92.452, the 93.1434.9 erratum, and the three Phys. Rev. 85 pion letters. The Rochester proceedings excerpt is not assigned an individual author or speaker: its header names none; the retrospective introduction's Anderson–Nagle–Fermi attribution is contextual. Tuck's initials are J. L. May 1955 is identified only as LA-1940's report-written field; OSTI's accessed copy has no distribution date. The 1965 Fermi volume is treated as an edited collected edition, not an unaltered facsimile.

## Math and numerical status

The chapter retains the exact pion threshold, CM boost and angular Jacobian, phase-space recursion, finite-channel partial-wave and isospin derivations, and complete finite-volume mode coupling. It proves a bounded low-strain component only under the explicit strict energy barrier and initial-bond conditions; the cubic potential is explicitly unbounded below globally. Poincaré recurrence is stated only almost everywhere, without a practical return-time claim. Equation (40.48) now has a fixed-N, fixed-T compact-ball Duhamel remainder estimate O_T(alpha²); the HTML-escaped strict small-parameter condition is checked in browser rendering. The RK4 cross-check, Verlet step-halving ratios (~4), reverse-map check, and all 31³ mode-coupling comparisons are saved in the code/output JSON. Numerical trajectories are diagnostics, not certified enclosures.

## Render checks

Local Chrome rendered 662 MathJax containers, with zero formula errors, zero JavaScript errors, and zero failed requests. At 1440 px and 390 px, document widths were exactly the viewport widths. The 354 px mobile figure wrapper internally scrolls its 680 px image without widening the document. The 354 px mobile figure wrapper internally scrolls its 680 px image without widening the document. In a deliberately mixed initial state, beforeprint opened all six solutions and afterprint restored each original state; the generated 25-page A4 PDF contains all six solution texts. Desktop/mobile viewport screenshots were saved. The print/PDF and screenshots are author checks, not a substitute for the required independent review. Mode plot palette was raised for contrast.

## Next action

Send this exact SHA-256 to `/root/math_ch39_ch40_terra` for a full fresh review, and send the corrected source passages / exact math findings to root. Fix any findings, rerun Chrome checks if changed, refresh this checkpoint and manifest, then request a final verdict. Do not edit shared stylesheet or shared chapter metadata.
