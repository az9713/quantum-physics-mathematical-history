# Scale transfer for an inner Taylor coefficient and its quotient

Let s be a nonempty proper connected 1PI edge-subgraph of a connected graph G, and write the internal and complementary edge sets as I and O. Fix one global ordered sector `α_1≤⋯≤α_M=S`, ratios `t_j=α_j/α_(j+1)`, and retain all original α variables at fixed values. For any nonempty edge subset E'={i₁<⋯<i_n}, its restricted α order is inherited. Set `n_j(E')=|E'∩{1,…,j}|` and `m(E')=max E'`. Given arbitrary real exponents w_k and z,

`α_(m(E'))^z ∏_(k=1)^(n−1)(α_(i_k)/α_(i_(k+1)))^w_k = S^z ∏_(j<M) t_j^[ z·1_(j≥m(E')) + 1_(0<n_j(E')<n) w_(n_j(E')) ]`.

This is an exact monomial identity. Each restricted ratio is a telescoping product of the full t_j between its two consecutive edge indices; at a given cut j exactly one restricted ratio crosses the cut when both sides contain E'-edges. The largest restricted α is `S∏_(j≥m(E'))t_j`. The identity applies to I and O separately and retains every α; it does not factor or integrate an inner α domain through a sector indicator.

Now suppose an internal Taylor coefficient has boundary degree d' and ordinary internal graph degree ω(s). Contracting s produces a quotient vertex of degree d', so the full quotient degree is `ω_ext=ω(G)−ω(s)+d'`. If the quotient is evaluated at overall coefficient degree d, the two scale exponents add exactly:

`(d'−ω(s))/2 + (d−ω_ext)/2 = (d−ω(G))/2`.

If instead the quotient has an overall adjusted Taylor remainder, let original vertex labels be Δ_v≥0 and let the contracted label be `Δ'_(v_s)=ω(s)−d'+Σ_(v∈V(s))Δ_v`, with other labels unchanged. Then `Σ_quotient Δ'=Σ_G Δ+ω(s)−d'`, and

`(d'−ω(s))/2 + [1+Σ_quotient Δ']/2 = [1+Σ_G Δ]/2`.

If the parent adjusted degree is negative, the full quotient adjusted degree is the same by the checked adjusted-degree identity and its overall operation is also the identity. The coefficient and quotient scale exponents again sum exactly: `(d'−ω(s))/2−ω_ext/2=−ω(G)/2`. Since the negative adjusted degree is an integer, `−ω_ext/2 ≥ [1+Σ_quotientΔ']/2`; this lower bound is sufficient whenever the proof of a ratio inequality uses the quotient's overall scale power. No overall Taylor remainder is introduced in this case.

Thus the **overall S power** of a product of an internal coefficient estimate and its quotient estimate is exactly the parent strong-induction power in either case. The first formula also displays every additional t_j power generated when the internal or quotient maximum is smaller than S. This is a finite algebraic transfer of *assumed* subgraph estimates; it does not prove their availability, compare the resulting t_j exponents with the parent cycl-label bound, justify forest operator factorization/routing, or establish integrability. In particular, that missing per-prefix comparison is the substantive remaining analytic minimax step, not something implied by the equality of overall powers.

More explicitly, let w^in_k and w^out_k be the inner and quotient strong-induction ratio exponents, each of the form `(1+Σ_(v∈cycl)Δ_v)/2` with the appropriate family and quotient labels, and let z_in,z_out be the corresponding maximum-scale powers above. For each full cut j the exponent obtained by multiplying the two assumed estimates is

`ν_j = 1_(0<n_j(I)<|I|) w^in_(n_j(I)) + 1_(0<n_j(O)<|O|) w^out_(n_j(O)) + 1_(j≥m(I)) z_in + 1_(j≥m(O)) z_out`.

The precise missing graph inequality is `ν_j≥(1+Σ_(v∈cycl_S(P_j))Δ_v)/2` for every proper full prefix, under the minimax pivot/family hypotheses and the appropriate overall coefficient or remainder branch. Its proof must show how cycle vertices and the contracted Δ' label transfer in each arrangement of I and O across the cut, including negative z_in. This displayed inequality is a target, not an assumption silently counted as proved. A different proved majorant sufficient for integrability would also be acceptable.
