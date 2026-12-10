# C03 independent mathematical and scientific-figure review

Date: 2026-12-08. Reviewer/model: gpt-6.1-sol, independently assigned from the drafting model. Scope: the actual full `book/chapters/ch03.html`, `book/research/ch03-plan.json`, figure generator, two actual SVG figures, saved outputs and the selected original-source passages identified below. This is not a review of a summary or of unwritten chapters.

## Verdict

**Accepted within the recorded mathematical and scientific-figure scope after two small corrections. No unresolved material defect was found.** The reviewed final chapter has SHA-256 `77853E0049492BBF88EB5CDED118A1E108492DA5114C3832EAD5FE066A544C56`. The chapter develops the physical premises separately from its deductions, proves the claimed Gaussian and entropy/statistical statements, and qualifies the hydrodynamic, local-generator and continuum acoustic approximations. The advanced reader can reconstruct its calculations without supplying a missing specialized proof.

This verdict applies the science-editor standard: exact statement, defined terms, explicit mechanism, hypothesis/limit checks and concrete connection. It does not certify experimental datasets, the full history of priority and influence, browser/MathJax layout, arbitrary PDE uniqueness, Wiener-process construction, nonlinear fluid existence or the rest of the book.

## Located findings and repair recheck

Two initially identified precision issues were sent to the author and corrected in the actual saved file:

1. `chapters/ch03.html:95` originally allowed “any bounded function continuous at zero.” The test-function integral also needs measurability. The saved text now reads **“any bounded measurable function continuous at zero.”** This closes the domain issue without changing the point-source convergence proof.
2. `chapters/ch03.html:249` initially blurred total heat capacity for one mole with molar heat capacity by changing the displayed units. The saved replacement introduces an amount `n_mol`, states `N=n_mol N_A`, defines `C_(V,m)=C_V/n_mol`, and distinguishes its limit `3R_gas` in J mol⁻¹ K⁻¹ from the sample limit `3n_mol R_gas` in J K⁻¹. The dimensions and limiting claim are now correct.

No incorrect principal formula was found. Both corrections were rechecked from the actual file; no acceptance relies solely on the author's repair description.

## Independent derivation checks

| Actual passage | What was reconstructed and checked |
|---|---|
| §§3.1–3.2, equations (3.1)–(3.8) | The factorized volume weight gives `F=A−Mk_BT ln(V/V0)` and osmotic pressure `n k_BT` at fixed M,T. Semipermeable confinement and free-energy prescription are explicit premises. Slab force balance gives `k_BT n'=nF`, with the correct sedimentation sign. Matching zero flux in a weak nonzero test force gives `D=μk_BT`. Conservation supplies the force-free diffusion PDE. Neither Fick's law nor mobility is pretended to follow from the equilibrium law alone. |
| §3.2, equations (3.9)–(3.11) | The independent homogeneous increment convolution, symmetric zero first moment and Taylor third-absolute-moment remainder are correct. The error coefficient is `||f'''||∞ E|δ|³/(6τ)`. The ±√(2Dτ) example has the required moment scaling. The text correctly proves local generator consistency only, not iterated-process convergence, and distinguishes the formal limit from physical inertia-time coarse graining. |
| §3.3, equations (3.12)–(3.16) | The nonnegative double-integral/polar proof of the Gaussian integral, integration-by-parts moment recurrence, explicit PDE derivatives, normalization and second/fourth moments are correct. The compact/tail proof of convergence to a point mass works for the corrected measurable test class. It does not treat a point mass as an ordinary function. |
| §3.3, equations (3.17)–(3.20) | Gaussian convolution for smooth rapidly decreasing initial densities is well-defined; the stated derivative bounds justify differentiating away from time zero. The first absolute moment is `2√(Dt/π)`, giving the displayed uniform initial limit. The L² energy uniqueness argument is valid in its explicitly assumed decay/regularity/initial-norm class. Independent Cartesian copies give the 3D density and `E|X|²=6Dt`; the radial density correctly includes `4πr²`. |
| §3.4, equations (3.21)–(3.25) | Independently substituted the explicit Stokes velocity into the divergence and both vector-Laplacian components. The pressure derivatives match. At r=a, `A'(a)=0`, `B'(a)=3/(2a)`; the surface normal/shear stresses and their z traction give drag `6πηav` with the correct physical sign. No-slip, continuum, unbounded fluid and small-Reynolds assumptions are local. The explicit solution is not promoted into an unrestricted nonlinear existence theorem. |
| §3.4, equations (3.26)–(3.28) | The displacement inversion and Avogadro conversion factors are correct. Gaussian fourth moments yield `Var(Dhat)=2D²/K` for known zero drift and independent increments. Localization-error variance, drift term and first-order logarithmic sensitivities are correct. The exact reciprocal identity correctly warns about bias and possible divergent reciprocal expectation. These are model statements, not a reanalysis of a historical experiment. |
| §3.5, equations (3.29)–(3.34) | Gaussian quadratic means give the two classical `k_BT/2` terms. The discrete 3N-mode model explicitly postulates its ladder and canonical weights and inherits the proved C01 single-mode sum. Fixed-volume/frequency conditions are stated. Differentiation gives `3Nk_B x²e^x/(e^x−1)²`; compact-temperature geometric domination justifies the series derivatives. The variance/heat-capacity identity is correct. |
| §3.6, equations (3.35)–(3.39) | Hyperbolic-sine positivity gives `0<c_E<1`; the high-temperature coefficients `−1/12` and `1/240` and O(x⁶) remainder follow from the explicit Taylor/reciprocal expansion. The low-temperature ratio and its explicit error are correct. Finite positive gaps give exponential suppression, not a nonzero cubic coefficient. |
| §3.6, equations (3.40)–(3.44) | The acoustic branch count gives `4πV(v_L⁻³+2v_T⁻³)ν²`. The shared frequency cutoff and extension of linear dispersion are explicitly approximate model choices. Normalization gives `ν_D³=9N/A_ac`. Differentiation under the integral is dominated by `k_B g_D`; the variable change and T³ prefactor are correct. The small-z bound and polynomial exponential tail bound prove convergence. The compact-uniform plus controlled-tail argument justifies integrating the positive series, yielding `J4=24Σm⁻⁴`. No unexplained zeta evaluation is required. Bulk/low-temperature limit order is stated. |
| §3.8, all five worked solutions | Finite-height sedimentation normalization, mean and limits; unbiased drift-subtracted K−1 denominator; radial Gaussian mean `4√(Dt/π)`; strict monotonic one-frequency identifiability; and the smaller-gap asymptote for two frequencies all check. The solutions identify their hypotheses and do not replace missing main-text proofs. |

For the acoustic high-temperature limit, uniform convergence on the fixed frequency band and `∫g_D=3N` suffice. The low-temperature theorem concerns the stated bulk vibrational model, and the chapter explicitly excludes universal claims about electronic, magnetic or finite-size contributions. This is a correct distinction between the statistics of a mode and the physical frequency spectrum.

## Executed independent checks

Script: `book/reviews/ch03_math_check.py`. It reads the saved JSON and does not rerun or mutate the author's generator. SymPy verifies Stokes divergence, both vector-Laplacian components and surface derivatives, the heat-kernel PDE and the Einstein-capacity Taylor coefficients. At 60 decimal digits, mpmath independently computes the seven sphere outputs and twelve heat-capacity values. For the acoustic values, it differentiates the original energy integral over a fixed mode band rather than reusing the author's heat-capacity integrand. For J4 it uses the independent integration-by-parts form `4∫z³/(e^z−1) dz`, not the author's integrand/zeta comparison. Saved Gaussian moments agree with the analytic moment formulas.

Actual output:

```text
PASS: Stokes divergence, both vector Laplacian components, surface derivatives, heat equation and heat-capacity Taylor coefficients (symbolic).
PASS: all 7 sphere outputs, all 12 heat-capacity values via independent energy derivatives, J4 via integration by parts and all Gaussian saved moments.
Independent J4 = 25.9757576090673165963840887169880296665940228
```

Printed values in the chapter agree with their saved computations at their printed precision. The scripts are supplementary checks; the analytic arguments, rather than sampled values or symbolic simplification alone, discharge the proofs.

## Actual scientific figures

Read `book/figures/ch03_figures.py` and `book/code/ch03-results.json`; rendered and visually inspected the actual `ch03-diffusion.svg` and `ch03-capacity.svg` using CairoSVG.

- Figure 3.1 uses D=1 μm²/s and the stated times. Heights, broadening and the probability-preserving rescaling agree with the formula. The right plot changes both the coordinate and density through the Jacobian, giving the normalized standard Gaussian. The caption openly identifies finite plotted windows without renormalization. The curves are model marginals, not invented particle tracks or experimental histograms.
- Figure 3.2 plots the full one-frequency and acoustic-cutoff integrals under the stated comparison-only equality of characteristic temperatures. The high-temperature limits, low-temperature exponential/cubic distinction, logarithmic axes and divergence of the asymptote outside its low-T regime are correctly displayed and captioned. No historical data or independent material fit is implied.

No misleading normalization, missing parameter or material scientific rendering defect was found. Browser-specific responsive/print layout and MathJax rendering were not examined by this reviewer.

## Original-source access and technical comparison

This review distinguishes its own inspection from source-access assertions in the author's plan:

- Read selected extracted text in `einstein_brownian1905_en.pdf`; visually inspected PDF page 8 (printed pp. 12–13) and PDF page 10 (printed pp. 16–17). These passages show the force/diffusion relation, the independence-timescale qualification, the Gaussian displacement solution and one-coordinate root mean square. The modern notation translation and mathematical coefficients in the chapter agree. This is a translation inspection, not a full collation with every German original page.
- Visually inspected `einstein1907_specific_de.pdf`, printed pp. 184–186 (PDF pages 5–7). The original discrete energy ladder, transfer to material vibrations and specific-heat expression agree with the modern reconstruction. The original graph's reciprocal temperature variable is correctly distinguished in the chapter. The modern normalized plot is not presented as a reproduction of that data graph.
- Visually inspected the full one-page `einstein1907_specific_correction_de.pdf`, printed p. 800. The correction concerns which thermal carriers must be electrically/optically detectable and the positive-ion restriction; it does not replace the derived heat-capacity formula. The chapter's technical distinction is supported. Priority and interpersonal history remain the separate historical reviewer's task.
- Read extracted original text of `research/ch03-debye1912.pdf`, printed pp. 789 and 795: the opening explicitly motivates multiple frequencies, and the later passage relates an elastic spectrum, 3N coordinates and a cutoff. I did not collate every equation glyph or audit Debye's full 51-page elastic-boundary derivation. The chapter makes the periodic bulk model its own scoped reconstruction, so the complete proof of that selected model is evaluated independently above.

The calorimetry and Brownian examples are not certified reanalyses of Weber or Perrin raw data. The discussion of present SI constants is used to delimit the direction of inference; no newly computed evidence for molecular reality is claimed.

## Structure, strengths and final boundary

The two scientific strands remain distinct: a classical fluctuation/response test of a molecular model and a quantum excitation model for thermal vibrations. The exposition defines the experimental unknown before deriving it, shows every consequential mathematical mechanism, supplies informative failures and limits, and connects abstract results to checked examples. The heat-kernel uniqueness statement and acoustic approximation are notably well scoped.

The source and result plan properly labels unproved dynamical spectrum construction, general stochastic convergence and experimental reanalysis as outside this chapter's claims. No new result in an unseen chapter is accepted here. Passing this review means no unresolved material defect found in the identified chapter scope, not a guarantee of infallibility or completion of the book.
