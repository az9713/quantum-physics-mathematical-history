# Translation covariance closes the numerical-kernel scaling induction

Root proof audit of the flat-space causal construction. This treats the selected finite massive scalar/vector/ghost multiplet coefficientwise. It is not a statement about arbitrary operator-valued distributions or arbitrary products.

## 1. The deliberately enlarged cone

Let t(x_1,...,x_k) be a translation-invariant numerical distribution. Choose linear coordinates y=x_1 and z_i=x_i-x_1. Then t=1_y tensor u(z). Use the closed cone

    G_k={ (x_1,...,x_k; ξ_1,...,ξ_k): sum_i ξ_i=0, (ξ_i)≠0 }.

This is much larger than the actual wavefront set, but is sufficient for a causal split. It is the annihilator of common translations; in (y,z) coordinates its common-coordinate covector η is zero. For k=1 the cone is empty and a translation-invariant coefficient is constant.

**Bounded-family lemma.** If u_a is bounded in D' on each fixed compact relative-coordinate set, then 1 tensor u_a is bounded in the NORMAL distribution topology with cone G_k.

Proof: uniform boundedness of distributions gives, for each fixed relative compact set, an order m and C such that |u_a(f)|≤C max_(|β|≤m)||∂^β f||∞. For a compact cutoff χ(y,z), its localized Fourier transform is

    Fourier[χ(1 tensor u_a)](η,ζ)
      =u_a(e^(-iζz) ∫ e^(-iηy)χ(y,z)dy).

Integrating by parts in y arbitrarily many times, including all z derivatives needed by the order-m estimate, bounds this by C_M(1+|ζ|)^m(1+|η|)^(-M), uniformly in a. On a closed Fourier cone missing η=0, compactness on the unit sphere gives |η|≥c|(η,ζ)|. Choose M>N+m to bound every order-N normal Fourier seminorm. The ordinary strong distribution seminorms are bounded by hypothesis. This proves the lemma.

The same argument works after a partial collision dilation. In those coordinates, common translations of the whole block still move one quotient center and fix its relative variables, so its annihilator is independent of the collision scale.

This lemma does NOT say ordinary distribution boundedness supplies arbitrary microlocal bounds. It uses exact common-translation invariance and the specified enlarged cone. The oscillating-family counterexample for the empty cone remains valid.

## 2. Causal products of block kernels

Fix a causal split chart with disjoint nonempty vertex blocks, each represented by one LOWER-ORDER numerical time-ordered coefficient. Keep the block kernels uncut; a smooth partition function is multiplied after their product. Choose a topological rank r(C) increasing along each cross-contraction edge. Such edges are positive-frequency contractions from the free star product, not Feynman edges. Their covectors have one fixed future causal orientation. Derivatives preserve that cone.

Take ANY subset of factors. For each chosen block coefficient use an arbitrary covector array ξ_C in G_C; allow zero for unused factors. Let κ_e be the cross-edge covectors, V=ξ+Bκ the resulting sum, and write κ_e^0>0 in the chosen orientation. Summing the energy components over a block kills ξ_C. Hence

    sum_C r(C) sum_(v in C) V_v^0
      =sum_(e:C->D)[r(D)-r(C)]κ_e^0
      ≥sum_e κ_e^0.

A future causal covector obeys |κ_e|_Euclidean≤sqrt(2)κ_e^0. Since the graph is finite, the left side is bounded by R sum_v|V_v| for a finite R (increase all ranks if necessary). Thus sum_e|κ_e|≤c_1 sum_v|V_v|. Triangle inequality then gives sum_v|ξ_v|≤sum_v|V_v|+2sum_e|κ_e|. Together,

    sum_v|V_v| ≥ c [sum_v|ξ_v|+sum_e|κ_e|]

with c>0 depending only on the finite chart graph. If there are no active edges the inequality follows from V=ξ directly. This works for each subset, which is necessary for iterated multiplication.

For a partial dilation, choose coordinates for each collapsed cluster consisting of a quotient center a and relative coordinates u. A crossing edge has argument a+εu and covector (κ,εκ). Its norm is uniformly comparable to |κ| for 0≤ε≤1. Common BLOCK translations act on quotient centers, not on u, so the same rank identity holds. The inverse estimate on ξ now uses all its quotient and relative components and the same triangle inequality. Thus no scale-dependent zero-sum degeneration appears.

The normalized cones of partial products are closed: if their output covectors converge, the displayed lower bound bounds every constituent covector; a subsequence therefore converges in the closed constituent cones. A partial product cone cannot cancel the next factor cone, since that would contradict the same estimate for their union.

## 3. Bounded products: use hypocontinuity correctly

Multiplication in the normal topology is hypocontinuous, not generally jointly continuous. That is enough. For a hypocontinuous bilinear map f and bounded sets A,B, given an output neighborhood V there is an input neighborhood U with f(A×U)⊂V. Boundedness of B gives B⊂tU for some t, hence f(A×B)⊂tV. Thus the image is bounded.

Apply this successively with the admissible partial-product cones just proved. If ε^(σ_i+η_i)u_(i,ε) are bounded in their normal topologies, then ε^(sum_i σ_i+sum_i η_i) times their product is bounded. All η_i may be arbitrarily small positive numbers. No claim of joint continuity is used.

For the lower block kernels, the bounded-family lemma converts their scaled D' bounds to precisely the enlarged normal cones G_C needed here. For the free positive-frequency cross edges use the single-free-line normal bounds already established in the causal construction. A crossing edge with argument a+εu is a uniformly nondegenerate submersion pullback: the derivative in a is the identity. On compact sets and the common future cone this preserves its bounded family and contributes degree zero. A line whose endpoints both scale contributes degree 2 plus its derivative order.

Primary topology reference: C. Brouder, N. V. Dang and F. Hélein, arXiv:1409.7662, Theorem 6.1 (PDF p.21), gives normal-topology hypocontinuity; the argument above states the bounded-set consequence actually used. The theorem's hypotheses, rather than a general assertion of continuity, are enforced by section 2.

## 4. Induction on input number

Prove simultaneously the ordinary distribution scaling bounds for the full diagonal and each proper collision cluster. At input number one the numerical kernel is a constant and the claim is immediate.

Assume the claims for every lower number. At order n, causal factorization defines the distribution off the new total diagonal.

For a PROPER collapsing cluster I, work in a compact quotient chart where its center is distinct from the other quotient centers. A causal split can be chosen keeping coincident labels together. Thus all labels in I lie in one lower-order block; the other blocks have no collapsing labels. The lower coefficient has the induction bound for that same proper or full cluster. The preceding product estimate adds only degree-zero crossing edges to different quotient centers. The extension at the n-point total diagonal never changes this proper-cluster chart.

For the FULL cluster, dilate all relative coordinates by ε. On the compact unit annulus in rescaled coordinates choose a finite causal split cover and a smooth subordinate partition. One is allowed to use this cover for the estimate because the off-diagonal causal definitions agree on overlaps; it is not a new definition depending on ε. Each lower block now undergoes a full dilation. Its scaled distribution family is bounded by induction and is bounded in G_C by section 1. Each cross edge contributes its endpoint-jet dimensions. The product estimate therefore bounds every rescaled coefficient on the annulus.

Count dimensions: the block bound subtracts the dimensions of its uncontracted slots, including slots destined for cross contractions. Every cross edge restores exactly its two endpoint dimensions, including derivative orders. What remains subtracted is only the final residual Wick monomial H. Consequently

    sd(t_H)≤sum_i d_i-d(H).

At a proper cluster, half-edges leaving that cluster remain counted in its residual slots, since their crossing propagators have degree zero. This gives the corresponding cluster bound. Finite charts and partitions preserve it.

## 5. Extension at the new total diagonal

Only the FULL n-point diagonal is newly extended. Translation invariance reduces its coefficient to a distribution in N=4(n-1) relative variables. It has the finite scaling bound σ just proved. For σ<N the punctured distribution has its unique extension of the same bound. Otherwise subtract the Taylor jet through R=floor(σ-N) using a fixed smooth compact cutoff.

The Taylor remainder has order R+1. On dyadic shells of radius ρ its pairing is bounded by C ρ^(N+R+1-σ-η), for 0<η<N+R+1-σ. The shell series converges.

Here is the dilation estimate explicitly. Pair the extension with f_λ(x)=λ^(-N)f(x/λ). The annular estimate is |t(g on a shell ρ)|≤C ρ^(N-σ-η) times a fixed rescaled test seminorm.

* On shells ρ≤λ, the Taylor-subtracted test and all derivatives in that rescaled seminorm are bounded by C λ^(-N-R-1)ρ^(R+1). For derivatives beyond order R+1 the additional factor (ρ/λ)^(k-R-1) is ≤1. Summing these shells gives C λ^(-N-R-1)λ^(N+R+1-σ-η)=C λ^(-σ-η).
* On the finitely many shells with ρ comparable to λ, the unsubtracted f_λ is bounded by C λ^(-N) in the rescaled seminorm. Their sum is again C λ^(-σ-η).
* On shells ρ much larger than λ, f_λ vanishes and only its subtracted Taylor jet remains. A monomial of degree |α| contributes at most C λ^(-N-|α|)ρ^(N+|α|-σ-η). Since |α|≤R≤σ-N, the exponent of ρ is negative. The shell sum from λ to a fixed radius is bounded by its small-radius term, giving C λ^(-σ-η).
* Outside a fixed small ball the distribution is already defined. Its pairing with each fixed cutoff polynomial costs C λ^(-N-|α|), which is bounded by C λ^(-σ-η) because N+|α|≤σ. An added fixed local jet of the allowed order has the same bound.

If σ<N there is no Taylor polynomial: choose η<N-σ, use the ordinary C λ^(-N) bound for ρ≤λ, and sum ρ^(N-σ-η); the result is again C λ^(-σ-η).

Because η may be arbitrarily small positive, these estimates prove scaling degree ≤σ, including the logarithmic endpoints. The only ambiguity is a fixed sum of delta derivatives of orders |α|≤floor(σ-N). This is a point extension in relative coordinates; no extension across a surface with a singular quotient coefficient is required at this new step.

The extended coefficient is still translation-invariant. Its scaled relative-coordinate distributions are bounded by the preserved scaling degree (with positive η slack). Section 1 again converts this to a bounded family in G_n. This is exactly the induction input needed for the next causal split. Proper-cluster bounds away from the full diagonal are unchanged. The induction is closed.

Arbitrary ε-dependent added local jets would destroy the estimate, as the zero-off-diagonal example ε^(-M)δ shows. They are excluded. Subsequent normalization changes must have their local coefficients bounded in the same scaled grading.

## 6. Additional normalization and limits

The point-extension ambiguity is finite-dimensional at fixed graph and input degree. The Lorentz-extension proof in ch61-lorentz-extension-root.md supplies covariant corrections. A correction map on a fixed finite-dimensional ambiguity space preserves bounded coefficient families; Lorentz generators x∂ preserve engineering degree. To preserve ordinary-source leaves and matched antighost/current vertices, solve in their common allowed ambiguity subspace. It is Lorentz-stable: the linear insertion identities are covariant and the current pairings share contracted-slot kernels. Leaf kernels already defined globally need no new correction.

This closes the numerical-kernel scaling induction for the declared flat-space causal prescription. It does not identify it with the B12 proper-time forest convention. It also does not prove a statement for arbitrary operator-valued distributions, arbitrary independently normalized local jets, or a nonperturbative continuum limit.
