# C61 SU(2) cubic invariant — Luna independent check

## Exact work note

Reviewed `book/research/ch61-su2-cubic-invariant-terra-work.md`, SHA-256 `380b02b2827dc48832efafa8b49aa298663b6db547a0b91749ecc911dfa2e342`.

## Check

The proof is valid. For an invariant symmetric rank-three tensor d_abc on the real adjoint, the associated homogeneous cubic p(x)=d_abc x^a x^b x^c is rotation-invariant. Given nonzero x in R^3, a pi rotation about an axis orthogonal to x sends x to -x; invariance and odd homogeneity imply p(x)=0. A polynomial vanishing on all real x has all coefficients zero; symmetry identifies those coefficients with the tensor components up to nonzero permutation multiplicities. Applying this to the symmetrized trace is justified: cyclicity makes tr_R[T_a{T_b,T_c}] symmetric in all indices, and conjugation invariance makes it an invariant tensor.

For a Lie-algebra-valued 2-form, component 2-forms commute under wedge product, so the cubic trace contracts only the fully symmetric trace tensor and vanishes. The defining-doublet anticommutator check is also correct for T_a=sigma_a/2.

## Bounded verdict

PASS for this finite-dimensional invariant-tensor lemma and its stated implication for tr_R(F wedge F wedge F). This does not establish local BRST cohomology, Slavnov/QAP identities, anomaly coefficients, or global-anomaly absence; the note states those limits accurately. No original-source claim is assessed here.

