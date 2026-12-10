# Overall scale of an aligned decorated Gaussian term (working proof)

Assume the aligned converted-graph hypotheses and the prefix/Wick bookkeeping of `b12-aligned-decorated-prefix-work.md`, including nonnegative integer auxiliary labels Δ_v, and use its notation. Let `N=Σ_v d_v` be the total degree of a monomial of local vertex momenta. In one Wick term there are m linear factors (Gaussian means or external momentum factors) and c covariance factors, with `N=m+2c`. The normalized determinant supplies the scalar `s^(I−1−2L)` factor after the Schwinger-sector Jacobian. For fixed compact external p, fixed converter and external derivatives, the checked mean bound has no negative s power; each covariance contributes at worst s^−1; and each Q=V/U or p derivative of Q contributes at most a factor s, up to a polynomial in s for s≥1. The corresponding prefix-ratio powers are those of the preceding note.

Apply an overall momentum derivative of total order d. If r of these d derivatives hit the m linear factors, then r≤m; all remaining derivatives hit `exp(−Q)` because U and the covariances do not depend on external p. A nonzero derivative of the exponential is a sum of products of p derivatives of Q, and Q is quadratic. Thus at least `ceil((d−r)/2)` Q factors occur. For 0<s≤1 each such factor gives s, so every term has an s power at least

`ceil((d−r)/2)−c ≥ (d−m)/2−c = (d−N)/2`.

The bound is valid also when d−r=0. Converter derivatives commute with p derivatives in the positive-χ smooth expression; their distribution among mean, covariance, U and Q does not worsen these s powers. Evaluating an overall coefficient at p=0 cannot worsen the bound. For s≥1, exponential positive-mass decay dominates all fixed polynomial factors; a factor `(1+s)^P` absorbs the difference between the integer Wick powers and the uniform fractional exponent.

Therefore an overall Taylor coefficient of degree d carries the s exponent

`s^(−1−ω(G)/2+d/2) (1+s)^P`, where `ω(G)=4L−2I+N`.

For an overall remainder through adjusted degree `ω'(G)=ω(G)+Σ_vΔ_v≥0`, the radial integral remainder differentiates d=ω'(G)+1 times and carries the same bound. Its exponent becomes `−1+(1+Σ_vΔ_v)/2`, strictly greater than −1. If ω'(G)<0, no overall remainder is applied and the undifferentiated exponent is `−1−ω(G)/2>−1`, since Δ_v≥0 implies ω(G)<0. Together with the conditional prefix estimate and e^(−m_min²s), this would make an **aligned** decorated remainder integrable. For a Taylor coefficient with d≤ω'(G), the displayed coefficient power is instead an induction bound; it need not be integrable at s=0 by itself.

This is a finite-term estimate conditional on the converter representation and aligned prefix bound. It does not show that the nested forest maps produce that representation, does not compare α scales across contracted/non-aligned coefficient branches, and does not prove the general BPHZ theorem or QAP.
