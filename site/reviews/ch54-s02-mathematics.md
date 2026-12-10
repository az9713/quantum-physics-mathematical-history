## Exact successor disposition: 0307a15d

I rechecked the stable successor `book/chapters/ch54-s02.html`, SHA-256 `0307a15d5702053aa0f009373c50912c09840b6b35a7e272fd1e0a2a5b5c847a`. It repairs the three findings recorded below and one defect introduced during the fdf7 repair. The DOS is now identified as the positive-energy electron spectral density; its two ξ roots carry weights `(1±ξ/E)/2`, removing the factor-of-two ambiguity. It defines Ω before use, restricts the formula to `0<E<Ω`, and specifies `Ω>3Δ` for the figure. The Nambu derivation fixes the full-shell sum convention and `C=Σξ`, displays normal and paired ground energies and their subtraction, and accounts for the spin DOS and Nambu half. The Pauli block square, DOS Jacobian, antiderivative, and digamma values are now shown.

**Current verdict: BOUNDED PASS for the exact 0307a15d bytes and stated finite-shell, fixed-shape mean-field model.** The predecessor's finite-shell defect and proof-presentation gaps are repaired. The added coherence-weight derivation is consistent: the two root weights sum to one; the two physical spin channels then normalize against `N_n(0)=2ν`. The displayed formula is the physical electron spectral density; the text separately explains the equivalent normalized unweighted quasiparticle count.

I reran the numerical script with Python 3.13.5, SciPy 1.16.0, NumPy 2.2.6, and Matplotlib 3.9.3. It gives angular moment `0.1250928025613883` versus analytic `0.12509280256138822`, and ratio `0.8824150084116716`; its quadrature/formula differences at x=0.1, 0.5, 0.9, 1.1, and 2 are below `2e-12`. These computations support, but do not replace, the displayed analytic derivations.

Exact-hash reader checks in `ch54-s02-helium3-luna-browser.json`: 1440 and 390 viewport widths, 127 MathJax containers, zero MathJax errors, page-width overflow, missing images, same-page anchor failures, console errors, failed requests, or bad responses. The fresh A4 PDF has seven pages and no text-empty page; all seven pages were rendered and inspected. The three local resources (stylesheet, C54 link, and SVG) and all local fragments resolve; there are no duplicate IDs. Reader/print and figure presentation pass for this hash.

The source and historical paragraphs are unchanged from the previously checked candidate. The full 1961 and 1973 original articles and the microscopic spin-fluctuation calculation remain open, as stated. Nothing here establishes the actual stable phase of liquid helium-3, a result outside this specified model, or a full reconstruction of either historical paper.
# Independent mathematics review: C54-S02 helium-3 companion

## Exact candidate and verdict

Reviewed `book/chapters/ch54-s02.html`, SHA-256 `511023913253a96dcfe2bcfd80c9cdd12912440296dbedc0729ac973f6c888e1` (the 5110 Hamiltonian-normalization successor). I read the actual section and the author’s proof/source ledger; independently reconstructed the spin spectrum, density-of-states integral, regulated variational functional, stationary equation, energy cancellation, weak-coupling ratio, examples, and figure data. I did not treat the author’s numerical assertions as a substitute for derivation.

**Verdict: NOT PASS for this exact hash; a finite-shell domain omission changes the stated scope of the DOS result.** Two additional short derivation steps are needed for the stated graduate-level proof contract. Terra48 accepted these findings and is preparing a successor. This disposition binds only the 5110 bytes; recheck the successor before carrying any verdict forward.

## Findings requiring repair

1. **The DOS formula is stated outside its finite-shell validity.** S54.2.4–S54.2.5 say `E>0`; the section’s model pairs only in a finite shell `|ξ|≤Ω` (defined in S54.2.4). The formula integrates over roots at `|ξ|=sqrt(E²−Δ² f²)` as if the gap applies there. For `E≥Ω`, some roots lie outside the paired shell, where that model has normal, unpaired states. The figure extends through `E/Δ=3` without stating a cutoff ratio. Restrict the formulas to `0<E<Ω` and state `Ω>3Δ` (or the chosen figure endpoint) for the plotted interval, or derive the outside-shell contribution. Do not call the displayed expression exact for all `E>0` under the finite-cutoff model.

2. **The Nambu vacuum normalization still relies on an implicit constant.** S54.2.6a defines `C` by the desired normal-state reference, then asserts the paired vacuum shift and per-spin density-of-states replacement. The resulting expression is consistent, but a reader cannot reproduce the claimed subtraction and factor without an explicit sum convention and value of `C`. State that `Σ_k` runs over the full momentum set, give the normal-ordering constant (with the chosen convention), and show the normal and paired ground-state energies before subtracting. Then show how `−Σ_k(E_k−|ξ_k|)` becomes the symmetric-shell integral with `ν=N_n(0)/2`. The mean-field ansatz itself is properly marked as an assumption, not a theorem.

3. **Several central derivation steps are compressed to an assertion.** S54.2.2 gives the correct nonunitary BdG spectrum but does not show the block-square calculation that produces `|d|² I ± i(d×d*)·σ`. S54.2.4 says the DOS follows by integration without showing the delta-function Jacobian. S54.2.8 cites a “standard antiderivative” without writing or verifying it. S54.2.11 differentiates a beta integral but omits the evaluation of the resulting digamma difference. These are short steps, not wrong results; supply them so the reader can reproduce the derivation and check the degeneracy, normalization, endpoint, and coefficient.

## Mathematics independently checked

- From `(a·σ)(b·σ)=a·b+i(a×b)·σ`, the 4×4 BdG block squares to particle/hole diagonal blocks with eigenvalues `ξ²+|d|²±|i d×d*|`; the two positive branches coincide for unitary `d×d*=0`. The triplet matrices `σ_i iσ_y` are symmetric, so odd momentum parity of `d` is required.
- The stated BW and ABM shapes both satisfy `⟨f²⟩=1`; ABM has `f²=(3/2)(1−u²)` and two point nodes. With `x=E/(sqrt(3/2)Δ)`, the angular integral is `x artanh(x)` for `0<x<1` and `x artanh(1/x)` for `x>1`, provided the finite-shell condition above is met. Its expansion is `x²+x⁴/3+O(x⁶)`.
- Differentiating the displayed functional gives S54.2.7. The right side is continuous and strictly decreasing from infinity to zero for the stated bounded normalized shapes, so the positive stationary point is unique; the derivative changes from negative to positive there. The integral identity and stationarity cancellation in S54.2.8–9 are algebraically correct.
- Evaluating the ABM angular moment gives `⟨f² ln f²⟩=ln(3/2)+2ln2−5/3=0.125092802561...`; hence `Δ²_ABM/Δ²_BW→e^(5/3)/6=0.882415008412...`, `Δ_ABM/Δ_BW→0.939369473856...`, and `(F_A−F_B)/(νΔ²_BW)→(1−e^(5/3)/6)/2=0.058792495794...`. Thus the restricted weak-coupling BW ordering and both worked correction thresholds are consistent. These are same-cutoff, same-coupling trial-model results, not a phase diagram.
- I reran `ch54-s02-helium3-terra-check.py`. Its quadrature agrees with the analytic moment and angular forms at `x=0.1,0.5,0.9,1.1,2` to the stated tolerances. The SVG uses the stated RMS normalization, plots `E/Δ` and total-normal-DOS ratio, and labels the clipped ideal singularities. The plotted domain still needs its shell condition disclosed.
- The conditional feedback inequality has the correct sign: a negative correction to `F_A−F_B` must exceed the positive weak-coupling baseline in magnitude before reversing the trial ordering. No microscopic correction is derived or claimed.

## Reader, figure, and print checks

I independently rendered the exact SHA in headless Chromium after awaiting MathJax. `book/reviews/ch54-s02-helium3-luna-browser.json` records HTTP 200 at 1440 and 390 widths, 88 MathJax containers, zero `mjx-merror`, no document-width overflow, no failed/bad requests, no missing images, and all same-page fragments resolving. I also rendered and inspected the complete A4 print PDF: six pages, no text-empty page, with the equation block, figure, energy derivation, examples, and sources all legible. Captures are under `book/reviews/ch54-s02-helium3-luna-*`. Presentation passes; it does not cure the finite-shell domain issue.

## Scope boundary

This review accepts the algebra only within the explicitly specified fixed-shape, constant-DOS, separable, mean-field model. It does not establish a physical helium-3 phase, compare all order parameters, or independently reconstruct Anderson–Morel 1961 or Anderson–Brinkman 1973. The full 1961/1973 source pages and microscopic spin-fluctuation feedback remain explicitly open. The model’s stated boundaries are appropriate and must remain visible.

