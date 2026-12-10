# Massive overlapping sunset: candidate explicit finite forest proof

Let m>0, p∈R⁴, D(v)=v²+m², and introduce a Schwinger lower cutoff δ>0 on every edge, with the full momentum integrals over R⁴. The regulated sunset integral is

`G_δ(p)=integral d⁴k d⁴q/(2π)^8 product_{v=k,q,p−k−q} [integral_δ^∞ dα exp(−αD(v))]`.

For fixed δ>0 this and derivatives through order two in p converge absolutely. The three proper logarithmic bubble subgraphs overlap pairwise, so the forest algebra is `(1−t_p²)(1−sum_γ t_γ^0)`. Under the same edge cutoff, `t_γ^0` replaces its two-propagator bubble by its value at zero external momentum. The resulting counterterm integral factorizes as a p-independent bubble constant times a one-propagator tadpole, after translating the remaining full Euclidean momentum integral. Thus `(1−t_p²)` annihilates each integrated proper-subgraph term exactly at fixed δ; the forest integral equals `(1−t_p²)G_δ(p)`. The finite cutoff is essential: do not remove it from individual factors.

Set α,β,γ for k,q,p−k−q and `U=αβ+βγ+γα`, `P=αβγ`. Completing the 8D Gaussian yields the exact identity

`G_δ(p)=(4π)^−4 integral_[δ,∞)^3 dα dβ dγ U^−2 exp[−m²(α+β+γ)−p²P/U]`.

Indeed `A=[[α+γ,γ],[γ,β+γ]]`, det A=U, and completing the square gives residual `p²[γ−γ²(α+β)/U]=p² P/U`. Since a function of p² has quadratic Taylor polynomial `1−p²P/U` at p=0, the forest-integrated result equals

`(4π)^−4 integral_[δ,∞)^3 dα dβ dγ U^−2 exp[−m² sum α] [exp(−z)−1+z]`, `z=p²P/U ≥0`.

For z≥0, `0≤exp(−z)−1+z≤z²/2` by Taylor's integral remainder. To bound the δ-independent full parameter integral, split into six orderings; for α≤β≤γ, `U≥βγ` and `P²/U⁴≤α²/(β²γ²)`. Integrating the ordered α,β region gives

`integral_0^γ dβ integral_0^β dα α²/(β²γ²) = 1/6`.

The exponential is bounded by exp(−m²γ), whose γ-integral is m^−2. All six sectors therefore give the bound `|R G(p)|≤p⁴/[2(4π)^4 m²]`. Dominated convergence sends δ→0 and yields an absolutely convergent parametric integral. This would establish an explicit *overlapping* two-loop forest calculation for this positive-mass scalar model; it would not prove a general forest theorem or QAP.

The overall scale can also be integrated out. Write `(α,β,γ)=s(x,y,1−x−y)` with x,y≥0, x+y≤1, s>0. The Jacobian is s²; put `u=xy+y(1−x−y)+x(1−x−y)`, `v=xy(1−x−y)`, `a=p²v/u`. The scale integral is

`integral_0^∞ ds s^−2 e^(−m²s)[e^(−as)−1+as] = (m²+a) log(1+a/m²)−a`.

To prove it, differentiate with respect to a: the derivative is `integral_0^∞ ds e^(−m²s)(1−e^(−as))/s = log(1+a/m²)`, the last equality following by writing `(1−e^(−as))/s=integral_0^a e^(−ts)dt` and using Tonelli. Both sides vanish at a=0. Thus the forest result is the finite simplex integral of `u^−2 [(m²+a)log(1+a/m²)−a]` times `(4π)^−4`. The previously proved positive majorant justifies changing variables and integration order. This alternative is useful for numerical checks and does not alter the source/graph boundaries.

Working proof only: independent review must verify graph contraction, regulator compatibility, interchange of t_p and the cutoff integrations, exact Gaussian normalization, all sector bounds and the scalar subtraction convention before inclusion. In particular no claim is made yet that an arbitrary gauge-invariant regulator or arbitrary graph has this simplification.

Executed `book/code/b12-sunset-symbolic-check.py` verifies `det A=αβ+αγ+βγ` and residual `αβγ/U` in exact algebra. Executed `b12-sunset-overlap-check.py` uses scipy dblquad with m²=p²=1 to evaluate the simplex form as approximately `5.8837184539734e-7` (reported quadrature error estimate `3.95e-16`) versus analytic bound `2.005074659118e-5`. These computation checks supplement rather than replace the derivation or independent review.
