# C11-S01 independent mathematical and scientific-figure review

Date: 2026-12-09. Reviewer: **gpt-6.1-sol**, explicitly a different model from the author. Scope: actual `book/chapters/ch11-s01.html`, all **43 numbered equations, seven complete solutions and two scientific figures**, the generator, saved numerical data, source/result ledger and four original 1924 page images. This is a separate review from C11.

**Verdict: bounded mathematical acceptance. No substantive mathematical blocker found.** Reviewed HTML SHA-256: `0e4f86279bdaab34a11e506a316f6c2ded67ffce2ae6adc9312cf5a285050297`. The verdict accepts the stated modern finite-model reconstructions and their exact mathematical limits. It does not close full original Kramers–Heisenberg, Thomas/Kuhn or Dirac derivation obligations, remove physical cutoffs, establish interacting QED, certify biography/rights, or complete the book.

## Located repairs and actual recheck

I requested four minor mathematical-notation repairs: the impulse increments printed `D_s,ds`, the outgoing measure printed `dω_b,dΩ`, and the angular integral printed `∫1,dΩ`. These intended products now use proper thin-space multiplication/differential notation in the actual saved HTML. I rechecked both impulse increments, the mode measure and Problem 5. No coefficient, sign or numerical change was required.

## Independent calculations and visual evidence

Executed `book/reviews/ch11s01_math_check.py`, which imports no author routines. Its final run passes **592 assertions**.

- The action-angle response is independently reconstructed from phase-averaged impulse derivatives and its damped time convolution, including the action dependence of the frequency. A complex multivariable polynomial test checks the exact derivative-to-difference remainder.
- Direct double-time quadrature checks the finite-time coefficient, divided-difference representation, single resonance and double resonance, including the integration-area bound.
- A separately ordered **24-state photon-first basis** and direct creation/annihilation edges rebuild the four-level/two-mode model. This differs from the author's tensor-product implementation and basis ordering. It verifies Hermiticity, photon parity, the four contributing intermediate states and exact independence of the second-order coefficient from increasing the photon cutoff to three.
- Direct quadrature gives the second-order coefficient `b^(2) = 0.21851185041036175 − 0.20659507866060944 i`. Independent Hermitian eigensystem evolution agrees with the author's matrix-exponential amplitude within `1.2854141967582242e-16`. Its actual amplitude error is `2.8278695958944153e-10`, below the independently computed parity remainder `3.1588491544781745e-9`. The on-shell transition matrix cancels while this finite-time coefficient remains nonzero, as stated.
- Every saved profile point, all 500 tail masses and every interference-grid quantity are checked. Profiles computed from integrated complex exponentials differ by at most `5.33e-15`; high-precision tail values differ by at most `4.54e-16`; the independently assembled interference sums agree throughout the grid.
- Separate quadratures test the regulated sinc normalization and a nontrivial Gaussian approximate-identity integral. A compact-window example using the actual two-time coefficient approaches the predicted coefficient rate π/2; these are numerical checks of the proved coefficient theorem, not a physical kinetic-limit proof.
- Symbolic cancellation verifies the cross-section prefactor. Positive recoil roots and their energy equations/Jacobian signs are checked across several admissible parameters and angles.
- **643 actual saved SVG vertices** are checked against independently verified arrays using the actual major-axis ticks and serialized coordinate mapping. The largest coordinate residual is `9.222192431934673e-7` SVG points, consistent with serialization rounding.

I actually viewed both saved desktop browser figure/caption images and all four original Kramers/Breit page images. The energy-profile normalization/window distinction, algebraic tails, interference cancellation, coherent versus separate squares, axes and captions agree with the mathematics. No clipping is visible in those inspected figure views. These browser screenshots were produced by the author; I did not independently capture another browser run or repeat mobile/print/MathJax validation. Author rendering records remain author-run evidence.

## Mathematical reconstruction by location

### §§S01.1–S01.3: signed response and the classical derivative

Equation S01.1 correctly rewrites the previously established finite-level polarizability. Upward and downward oscillator strengths have opposite signs, while mixture contributions depend on population differences. These signed response coefficients are not probabilities; neither an isolated negative term nor a causal switch-on parameter proves net gain or a microscopic linewidth.

The action-angle hypotheses are explicit: open action domain, sufficient differentiability, a finite symmetric Fourier set and an initially uniform angle ensemble on one torus. The linearized Hamilton equations have the correct signs for `H_F=H₀−FD`. An impulse changes both action and angle; subsequent motion supplies the additional Hessian/frequency-variation term. The resulting bracket is `{D₀,D_v}`, including the composed action derivative. Finite Fourier averaging gives equation S01.5 with the correct sign and no unjustified infinite-sum exchange.

On compact action neighborhoods the kernel and differentiated integrands have the stated polynomial-in-time majorant. Upper-half-plane damping therefore justifies the retarded integral and action differentiation. The ordinary/angular frequency and J=2πI conversions in S01.11 cancel exactly. Cosine versus complex Fourier amplitudes account for the factor of four in their squared amplitudes. The harmonic check and anharmonic Problem 1 retain the frequency derivative correctly.

The Taylor integral remainder and its Hessian bound are exact along the stated action segment. They do not prove that observed quantum transition quantities are samples of one classical function. That correspondence identification, and replacement of an orbital frequency by an energy difference, remain additional physical assumptions. The classical inertial sum follows from the canonical double bracket under its extra Cartesian-natural-Hamiltonian and finite-Fourier hypotheses; it is not presented as a proof of the quantum sum rule.

### §S01.4: mode normalization, cutoff and two photon time orders

Spatial integration of the single-mode Maxwell energy gives the stated coefficient of `aa†+a†a`. Equating it to the canonical oscillator energy yields the correct SI vector-potential and electric-field normalization. For opposite wavevectors, the anomalous electric/magnetic cross terms cancel; orthogonal polarizations and the other spatial phases remove the remaining cross terms. This finite-mode reasoning does not sum an infinite vacuum energy.

The electric-dipole Hamiltonian is Hermitian also for complex polarizations: the creation coefficient carries the adjoint polarization contraction. The long-wavelength error parameter, fixed atomic center and effective finite atomic spectrum are declared approximations. Exact gauge equivalence after spectrum truncation is not claimed.

The total-photon cutoff makes the finite-time evolution genuinely bounded. Both scattering endpoints have one photon; a second-order path visits only zero or two photons, so L≥2 retains every required intermediate state. The two possible routes and all occupation square roots are accounted for. Their dipole products have the correct order and polarization conjugation, and both denominators are initial total energy minus intermediate total energy. Thus S01.20 is the correct nonresonant second-order coefficient for this specified model.

### §S01.5: exact time integrals and parity-controlled errors

The interaction-picture equation, matrix-exponential unitarity and ordered-integral iteration are valid. The finite remainder is bounded by the simplex volume times the operator norm because its final factor is the actual unitary evolution; no unnecessary exponential factor is missing. All powers of ξ, ℏ and time have the correct dimensions.

Direct inner integration gives S01.26 with its printed sign. The separation into the on-shell transition matrix and transient term is correct. The time-independent transient estimate requires both sets of intermediate gaps bounded away from zero, as stated. At a vanishing initial/intermediate gap, the continuous divided difference gives the derivative of S_T; at double resonance it gives the finite `−V_FJ V_JI T²/(2ℏ²)`. No denominator division is used at resonance.

Photon parity survives the total-number compression, commutes with H₀ and anticommutes with V. Since both endpoints are odd, every odd interaction coefficient vanishes. Applying the finite theorem through cubic order gives the fourth-order amplitude remainder, and expanding a squared modulus gives the absolute probability bound. Problem 3 correctly avoids a uniform relative guarantee at a zero of the leading coefficient.

### §S01.6: resolution kernel, coefficient rate and cross section

The damped sinc-square integral is evaluated correctly. The separate `min(1,u⁻²)` tail bound justifies regulator removal; no divergent integral is exchanged with a limit. Unit normalization, tail mass and bounded-test-function approximate identity have the right factors of π, T and ℏ.

The coefficient-rate theorem correctly controls all terms. Its leading square uses the approximate identity; its transient square is O(1/T), and its cross term is O(T⁻¹/²) by integral Cauchy–Schwarz. Compact detector support, continuity and uniformly nonzero gaps are adequate hypotheses. Crucially, this theorem concerns the **second-order amplitude coefficient**, not exact irreversible scattering of a finite atom-plus-mode matrix at fixed nonzero coupling. The finite-time error estimate grows with time, and the manuscript explicitly refuses an unsupported interchange of weak-coupling, continuum, long-time and cutoff-removal limits.

The outgoing state density is per solid angle and per polarization and includes `dω_b=dE/ℏ`. The incoming single-photon flux is c/𝒱 after the specified vacuum subtraction. Substitution of the field normalization and cancellation of the box volume, ℏ and 2π factors gives `ω_a ω_b³/(16π²ε₀²c⁴)`, precisely S01.39–S01.40. Summing outgoing polarizations and averaging incoming polarizations are distinct operations. The matrix sum and resulting differential cross section have the stated SI dimensions.

### §S01.7 and all seven complete solutions

The elastic sum is `−α_i` with the chosen transition-matrix convention; its squared cross section agrees with the classical dipole far-field intensity normalization. Both photon time orders are needed. Stokes/anti-Stokes signs and the positive-outgoing-frequency threshold follow from the fixed-center energy equation. These claims do not equate all inelastic channels with deterministic classical scattering.

The three-level dipole products, denominator signs, numerical −0.875 example and transverse polarization projection are correct. The four-level phase-invariant amplitude products give exact cancellation at u=2 and the nonzero separate-square value 25/8. The plotted reduced cross-section unit has the correct powers of d*, E* and ℏ. Finite-pulse transient terms need not cancel, which is confirmed by the independent matrix calculation.

All seven complete solutions are correct: anharmonic frequency differentiation; exact detector-window mass; absolute remainder budget; double resonance; transverse angular integral and total cross section; the two-level zero-diagonal selection obstruction; and translational recoil. The recoil problem states sufficient conditions for one positive root, rationalizes it correctly and uses the derivative of the **total** final energy in the mode-density Jacobian. It explicitly notes that intermediate recoil denominators and center-coordinate matrix elements must also change. Its nonrelativistic center-motion limitation is retained. No needed core proof is left to the reader.

## Original-source inspection and scope boundary

I actually inspected the complete original images of **Nature 113, pp. 673–674**, and **Nature 114, pp. 310–311**. The first note supports the positive/negative virtual-response discussion and its connection to Einstein's negative absorption. The August material distinguishes Breit's preceding proposal from Kramers's reply. Formula (2*) on p. 311 contains the cosine-amplitude action derivative; the subsequent text explicitly proposes the derivative-to-difference and orbital-frequency-to-transition-frequency replacements while reserving the physical assumptions. These support the bounded source mappings used here. Unrelated neighboring letters are not attributed to Kramers.

I did **not** inspect/collate the complete 1925 joint Kramers–Heisenberg paper, original Thomas/Kuhn arguments or either full 1927 Dirac derivation. A modern quantized finite-mode model cannot be treated as a line-by-line reconstruction of a pre-matrix-mechanics original argument. The chapter and ledger state those source and reconstruction obligations openly, and this verdict does not close them.

Under the science-editor five-part standard, claims, definitions, mechanisms, hypotheses/boundaries and concrete evidence are supplied for this reconstruction. Cross-model verification adds independent scrutiny; it does not guarantee absolute correctness, replace formal proof checking or certify material absent from the manuscript.
