# C50 multipole-mixing error bound (conditional)

## Hypotheses

This is a mathematical bound for the selected radiative transition only. Assume the evaluated mixing parameter uses the amplitude convention δ = A(M3)/A(E2); if the source convention differs, convert it before using the result. Let V₂ and V₃ be the normalized transition isometries from the same initial nuclear-state space into the daughter-nucleus plus photon-mode space for the E2 and M3 multipoles. Orthogonality of distinct multipole radiation modes requires V₂†V₃ = V₃†V₂ = 0, while normalization gives V₂†V₂ = V₃†V₃ = I. These follow by the Clebsch–Gordan normalization and orthogonality of Wigner D-matrices over solid angle and helicity.

The normalized mixed transition is

    Vδ = (V₂ + δV₃) / sqrt(1 + |δ|²).

Indeed Vδ†Vδ = (I + |δ|²I)/(1+|δ|²) = I.

## Trace-distance derivation

For any normalized pure input, including a reference purification, define |Ψ₂⟩=(V₂⊗I)|ψ⟩ and |Ψδ⟩=(Vδ⊗I)|ψ⟩. Orthogonality gives

    |⟨Ψ₂|Ψδ⟩|² = 1/(1+|δ|²).

For normalized pure states, the trace distance D(ρ,σ)=½||ρ−σ||₁ equals sqrt(1−|⟨Ψ|Φ⟩|²); therefore

    D(|Ψ₂⟩,|Ψδ⟩) = |δ|/sqrt(1+|δ|²).

For a mixed input, purify it and trace out the reference. Contractivity of trace distance under partial trace proves the same upper bound for the resulting photon/daughter states. For any POVM event E, |Prδ(E)−Pr₂(E)|≤D, since the variational characterization of trace distance is the supremum of this difference over effects 0≤E≤I. Hence the difference in any unconditioned finite-solid-angle event probability is no larger than this value, for any input spin state and any entanglement with an inaccessible reference.

For the quoted central δ=−0.0025, the bound is 0.0024999921875. This is an absolute bound on normalized radiative event probabilities, not a relative error claim. It does not include the uncertainty in δ or establish a confidence interval.

## Ratios require a lower bound

Let aδ,bδ be two angular-event probabilities under the mixed transition and a₂,b₂ their pure-E2 values. If each denominator is at least b>0, then |aδ−a₂|≤D, |bδ−b₂|≤D, and 0≤a₂≤1 imply

    |aδ/bδ − a₂/b₂| ≤ D/b + D/b².

Proof: add and subtract a₂/bδ, then bound |aδ−a₂|/bδ + a₂|b₂−bδ|/(bδ b₂). Without the positive denominator bound, a ratio can change substantially even when both event probabilities change by a small absolute amount. This is why the chapter's ideal polar/equatorial point-direction ratio is not assigned this error bar; actual finite detector apertures, efficiencies and backgrounds still need their own response model.

## Limitations

This theorem compares coherent E2/M3 radiative multipole channels under orthogonal-mode and common-isometry hypotheses. It does not correct for the weak 347.14-keV competing gamma, nonzero internal conversion, the omitted 0.12% beta branch, detector conditioning, attenuation, energy response, or the 1957 apparatus. It supplies a controlled small-mixing statement, not the missing calibration or a replacement for Terra36's independent exact sum checks.
