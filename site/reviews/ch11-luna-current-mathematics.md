# C11 current mathematics review

**Reviewer:** Luna, independent mathematical review  
**Reviewed artifact:** `book/chapters/ch11.html`  
**HTML SHA-256:** `65d220c8f131ea00fca8a160ffdd3065d02c80fb5f0186eca5b6cb3b9d710379`  
**Disposition:** Bounded mathematical PASS for the claims and proofs below. This is a review of the current main C11 artifact only; C11-S01/S02, full original-source collation, and broader historical completeness are outside this verdict.

## Proof coverage

I read the current chapter sections 11.1–11.9, all 44 displayed equation tags, all seven exercise solutions, and the three current figures. The review covers the finite-band transition-array model, its classical and quantum identities, perturbative oscillator calculations, the rotor normalization comparison, and the explicitly conditional response result.

* In §§11.1–11.2, the chapter defines the finite-band array on finite-support sequences, fixes the signed transition frequency, and checks products, adjoints, associativity, and time differentiation. The matrix-element sign in the action identity agrees with the stated convention. The closed-loop phase argument is correctly limited to the specified finite transition cycle.
* In §11.3, the classical action sum and diagonal commutator are derived from the stated equations of motion and Fourier convention. The sign of the commutator follows from the displayed (P_{nk}=i momega_{nk}X_{nk}) convention and is consistent with the harmonic normalization used later.
* In §11.4, the harmonic-ladder recursion, lower-boundary condition, commutator, and energy spectrum follow on the stated algebraic domain. The chapter does not mistake a finite transition-band model for a representation closed under the canonical commutator.
* In §11.5, the cubic-force recursion is correctly treated as a formal perturbation expansion. The factorial majorant is sufficient for the stated fixed-harmonic coefficient control; it is not used to claim convergence of the full perturbation series.
* In §11.6, I checked the quartic (Q^4) matrix-element table, first- and second-order energy shifts, transition-frequency expansion, normalization of the first-order state correction, and the third-harmonic contribution. The signs and denominators in the displayed paths are consistent with nondegenerate perturbation theory under the chapter’s (g) convention.
* In §11.7, the rotor comparison correctly preserves the source’s literal index substitution and exposes the residual (1/[2(n+1)]) rather than forcing equality. The figure and text treat it as an algebraic mismatch whose historical cause is undetermined.
* In §11.8, the polynomial-energy claim is conditional on the stated central CCR on a common invariant algebraic domain and the finite-degree hypothesis. The degree-lowering argument gives the asserted polynomial form; it is not presented as a theorem for arbitrary unbounded-operator domains. The response calculation linearizes the density-matrix equation with the stated Fourier convention, obtains the retarded denominators with the correct signs, and keeps the high-frequency statement within its specified remainder bound.
* The seven solutions in §11.9 were read against the chapter’s definitions and exercise statements. I found no missing condition that changes their conclusions.

## Independent checks and figures

I ran `book/reviews/ch11_math_check.py` against the reviewed bytes. It passed 519 assertions, independently reconstructed the energy calculations with maximum difference (1.37\times10^{-13}), compared the (N=60) and (N=100) truncations with maximum difference (1.03\times10^{-13}), and checked 605 SVG vertices with maximum affine-coordinate residual (8.99\times10^{-7}) SVG points. The checker itself reported the exact HTML hash above.

I visually inspected the current 390-pixel figures: Fig. 11.1’s transition-array layout, Fig. 11.2’s finite-matrix versus second-order quartic energy comparison, and Fig. 11.3’s literal rotor residual. Captions correctly state their numerical/model limits; Fig. 11.3 explicitly avoids inferring the historical cause of the mismatch.

## Source and scope limits

This mathematical verdict does not certify that the original Heisenberg, Born–Jordan, or rotor papers have been fully collated. The chapter’s selected-source and transcription boundaries remain controlling. In particular, the rotor comparison is a check of the literal stated expression and substitution, not an erratum or a claim about authorial intent. No source-history result should be inferred from the numerical checks.

