# Independent mathematics review: C11-S02

## Scope and verdict

Reviewed the saved manuscript at SHA-256 `808c55e217820eec8008d4eb78648f9466fb8bcf18826cdda404b89f3a320627`. I independently derived the action-angle retarded kernel and signed-strength identities, checked the original Kramers–Heisenberg cases and Reiche–Thomas recurrences against page images, and ran separately written numerical and browser checks. The continuum strength theorem and finite-time Dyson/T-matrix relation are properly conditioned and normalized after targeted repairs.

**Bounded verdict: PASS for the mathematical claims in scope, at the exact hash above.** This is a bounded independent review, not formal certification or historical/source acceptance. The manuscript now labels (S02.18) as a transition-matrix element and gives the exact finite-time Dyson identity, its common −i/ħ prefactor, the on-shell secular term, transient terms, and the direct zero-gap treatment. The continuum strength statement retains the commutator/form hypotheses needed for its normalized value.

## Analytic review

- **Classical response and sidebands:** For (H=H_0(I)-F_j(t)d_j(I,\theta)), variation of constants gives the Poisson-bracket integral (S02.2). Differentiating the earlier-time Fourier phase contributes the (-u,a^TH_0''b) term. Retarded integration for ℑ(z>0) gives the single and double poles and signs in (S02.3); (a+b) labels the output sideband. Coefficient matching to the historical cycle-angle expression uses (J=2\pi I), (z=-2\pi\nu+i0^+), and the real-field half-amplitude; the stated factor (1/4) and denominator derivative are consistent.
- **Kramers–Heisenberg transition strengths:** The Einstein rate multiplied by the Gaussian-unit oscillator damping time gives (f=2\pi^2m\nu|\mathcal A|^2/(he^2)). The modern Cartesian strength is (8\pi^2m\nu|D|^2/(he^2)), hence the conditional magnitude calibration (|\mathcal A|=2|D|). The manuscript appropriately leaves absolute phase and full detector correspondence open. I inspected the original KH images for printed pp. 687–689, 692–694, and 695–708, including the source’s strict inequalities, three intermediate-energy groups, signed-frequency conjugation rule, and distinct versus identical degenerate states.
- **Modern transition calculations:** The two denominators in (S02.18) follow from the initial-minus-intermediate energy for the absorption-first and emission-first states. The elastic scalar reduction (S02.20) gives the signed oscillator strength. The positive- and negative-output triplet comparisons pass independent random complex-vector checks under the manuscript’s explicit phase maps. The negative branch is a distinct two-mode creation channel; its two orders both carry the √2 photon factor. The manuscript does not assert a historical photon-counting interpretation.
- **Strength sums and limits:** The discrete double-commutator sign and factor are correct under the stated common-domain CCR assumptions. The continuum paragraph now retains those hypotheses (or separately assumes the quadratic-form double-commutator value), states the spectral theorem’s first-moment identification before concluding the normalized value, and requires absolute first moment. The imaginary-axis limit follows by absolute summability/dominated control; it does not imply a real-axis limit through resonances. Finite-dimensional trace obstruction is correct.
- **Thomas, Kuhn, and Reiche–Thomas:** Thomas’s preliminary periodicity-(s) result, Kuhn’s separate ultraviolet extrapolation and continuous-spectrum qualification, and Reiche–Thomas’s weighted degeneracy and one-direction versus three-direction conventions are distinguished correctly. The (1/3) directional average, degeneracy factor (g_a/g), action identity, and shell recurrences match the inspected originals. The modern canonical-commutator theorem is not attributed to the historical authors. I inspected the relevant Thomas p. 627 image, Kuhn pp. 408–412, and Reiche–Thomas pp. 512–515, 519–521, and 524–525.
- **Finite lifetime:** The nonnegative lifetime expectation reduces to the stated Laplace integral by Tonelli/Fubini. The removed fast-frequency pieces in (S02.12) obey the given absolute bound; the positive-detuning reduction and replacement estimate leading to (S02.13) are algebraically consistent. This remains a phenomenological lifetime and phase model.
- **Finite-time Dyson normalization:** Direct integration of (S02.19) gives the stated (I_T(\Omega)-I_T(\Omega-\Delta_J)) identity and common −i/ħ T-matrix prefactor. At zero intermediate gap the direct inner integral is (t); the ordered integration domain is bounded by (T^2/2). Independent complex quadrature confirmed the nonzero-gap identity to (1.39\times10^{-16}).
- **Degeneracy:** For an initial density matrix ρ, each resolved final channel has weight (T_f\rho T_f^\dagger); coherent initial superpositions and statistical mixtures are handled distinctly. The trace-one normalization and unitary basis invariance were checked independently. Summing orthogonal unresolved final states means summing probabilities, not their amplitudes.
- **Worked solutions and recurrences:** The oscillator strengths (n+1,-n), sideband threshold, and finite-matrix trace argument are correct. The Reiche–Thomas 3D oscillator and free-axis rotator recurrences were checked exactly for ten steps.

## Independent evidence

Separate files under this reviewer prefix contain the runnable checks and their outputs:

- `book/code/math-s02-luna-check.py`
- `book/research/math-s02-luna-results.json`
- `book/code/math-s02-luna-render.py`
- `book/research/math-s02-luna-render-results.json`
- Screenshots: `book/research/math-s02-luna-screen-1440.png`, `book/research/math-s02-luna-screen-390.png`
- Print PDF and inspected pages: `book/research/math-s02-luna-print.pdf`, `book/research/math-s02-luna-print-page-12.png`, `book/research/math-s02-luna-print-page-13.png`

The independent complex Fourier-integral discrepancy was (6.84\times10^{-13}); positive- and negative-branch source crosswalk discrepancies were (4.44\times10^{-16}) and (2.78\times10^{-16}). The finite-time Dyson identity discrepancy was (1.39\times10^{-16}). The lifetime example had exact-minus-slow magnitude (0.0033831), below the analytic bound (0.0267989). The calibrated strength ratio was (1.0000000000000002). Browser checks at 1440 and 390 CSS pixels found no page overflow, MathJax errors, page errors, missing images, or missing local paths/fragments. The 15-page print PDF opened all solutions and restored their prior disclosure state; printed solution pages were visually inspected.

## Explicit limits

The original Dirac 1927 dispersion paper (A 114, 710–728) remains unavailable in the source set and is correctly disclosed as an open source obligation. Historical complex-phase and degenerate-detector equivalence also remains conditional. These limits do not invalidate the modern derivations reviewed here.

## Limits of the verdict

The independent numerical and browser checks support but do not replace the analytic derivations above. No claim is made that the unavailable Dirac dispersion original was inspected or that the historical phase assignments imply a modern detector model.

## Source-only delta recheck: Dirac access update

The final applicable manuscript is `book/chapters/ch11-s02.html`, SHA-256 `f10d102aeff2f3fc530b4bbcd62ce623259555bfae1c9cf053260dcdc7e437de`. I compared it with the prior reviewed artifact `ch11-s02-before-root-dirac-access-update.html`, SHA-256 `808c55e217820eec8008d4eb78648f9466fb8bcf18826cdda404b89f3a320627`. The delta is confined to the review notice, the Dirac-source-access paragraph and citation/list entry [5], including the PDF link label. Equation tags, mathematical prose, worked solutions and figure bytes are unchanged; the prior proof review transfers to this exact final hash.

The new local link resolves to `book/research/history-ch44-luna-sources/history-ch44-luna-dirac-dispersion-original-pp710-728.pdf` (19-page PDF; SHA-256 `9d4aedbdc9078449cbebd3392311ca19c3826c19a2085d8b8ee2f85844912739`). Every local `href` in the final S02 HTML resolves. The source recovery/access update adds no mathematical claim in S02, so the bounded mathematical PASS above remains applicable at the final hash. Chapter 44's technical reconstruction and the historical phase/detector correspondence remain open, as already stated.
