# Proper-time inverse propagator and contact terms

This note isolates one concrete finite-regulator step needed for common-forest field-variation identities. It does not establish the full Slavnov QAP. In four Euclidean dimensions take

`D_δ(k)=exp[−δ(k²+m²)]/(k²+m²)`, with m>0 and δ>0.

Then the exact momentum-space equation is

`(k²+m²)D_δ(k)=exp[−δ(k²+m²)]`.

With Fourier convention `∫d⁴k/(2π)⁴ exp(ik·x)`, the right side is the smooth heat kernel

`K_δ(x)=exp(−δm²)(4πδ)^−2 exp[−|x|²/(4δ)]`.

For any fixed Schwartz test function f, `K_δ*f→f` in the Schwartz topology. A direct quantitative bound follows from the heat-semigroup identity: `K_δ*f=e^(-δm²)e^(δΔ)f`, and

`||K_δ*f−f||_∞ ≤ δ[m²||f||_∞+||Δf||_∞]`.

Indeed `1−e^(-δm²)≤δm²`, `e^(uΔ)` is convolution with a positive normalized Gaussian, and `e^(δΔ)f−f=∫_0^δe^(uΔ)Δf du`. Applying the same argument to derivatives and commuting polynomial weights through the heat kernel proves the Schwartz statement. Therefore a free regulated equation-of-motion contraction produces K_δ, not an exact delta at finite δ. The tree-level contact emerges distributionally in the cutoff limit under a uniform test-function bound.

The interchange with a UV loop integral is not automatic. Even though `1−exp(−δk²)→0` for each fixed k, consider

`I_δ=∫d⁴k/(2π)⁴ [exp(−δk²)−exp(−2δk²)]/(k²+m²)²`.

Writing u=δk² gives

`I_δ=(16π²)^−1 ∫_0^∞ u[exp(−u)−exp(−2u)]/(u+δm²)² du`.

The integrand is bounded by `[exp(−u)−exp(−2u)]/u`, which is integrable and has integral log 2 (write the numerator divided by u as `∫_1^2 exp(−tu)dt`). Dominated convergence gives

`lim_(δ↓0) I_δ = log(2)/(16π²) ≠ 0`.

Thus a pointwise-vanishing cutoff mismatch can leave a finite local contact coefficient after integration. A field-variation proof must keep these regulated contacts, establish common forest/degree and quotient-gluing cancellations, and prove uniform bounds for the **combined** expression before passing to δ=0. The scalar forest theorem and this heat-kernel limit alone do not establish that cancellation, a general QAP, or BRST identities.
