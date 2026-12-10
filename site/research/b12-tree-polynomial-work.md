# Gaussian tree and two-tree polynomials (working proof)

Let G be a finite connected oriented multigraph with V vertices, I edges and L=I−V+1. Choose an integer fundamental cycle matrix B (I×L) from an oriented spanning tree and independent chord flows, so its columns form a basis of ker ∂. For positive edge weights β let A=diag(β_e) and H=BᵀAB. Let r_μ be a fixed real edge flow whose incidence divergence is the external momentum component p_μ, with total external momentum zero. Completing the square in four Euclidean components gives the Gaussian determinant H and the residual quadratic form

`Q(p,β)=Σ_(μ=1)^4 [r_μᵀAr_μ−r_μᵀAB H^(−1) BᵀAr_μ]`.

The identities are

`det H = U(β)=Σ_(T spanning tree) ∏_(e∉T)β_e`,

`U(β) Q(p,β) = V(p,β)=Σ_(R spanning two-forest) |p(R)|² ∏_(e∉R)β_e`.

Here p(R) is the total external momentum entering either component of R; its square is independent of the choice because the total momentum is zero. Self-loops and parallel edges are included, with loops excluded from trees.

**First identity.** Cauchy–Binet expands `det(BᵀAB)` as `Σ_(|C|=L) det(B_C)² ∏_(e∈C)β_e`. Put R=E\C, so |R|=V−1. If R contains a cycle, a nonzero cycle flow supported in R is in ker B_C, so det(B_C)=0. If R is acyclic, it is a spanning tree. The map from integer cycle flows to their chord entries on C is then an integer isomorphism: arbitrary integer chord entries uniquely determine integer tree flows by repeatedly solving conservation at a leaf, and conversely. The original fundamental cycle coordinates are also an integer coordinate system. Hence B_C is an integer matrix with an integer inverse, so det(B_C)=±1. This proves the first formula, including L=0 by the empty determinant convention.

**Second identity.** By the Schur complement and Cauchy–Binet,

`det H·Q = Σ_μ det([B,r_μ]ᵀ A [B,r_μ]) = Σ_μ Σ_(|C|=L+1) det([B,r_μ]_C)² ∏_(e∈C)β_e`.

Put R=E\C, so |R|=V−2. If R contains a cycle, a nonzero cycle flow supported in R lies in ker B_C, making the augmented determinant zero. Otherwise R is a spanning forest with exactly two components. Since G is connected, choose one edge e joining them; T=R∪{e} is a spanning tree. The remaining C\{e} are its chords. Row operations on the augmented C-matrix first use the unimodular chord block `B_(C\{e})` to eliminate the cycle-coordinate entries of row e. The remaining entry is the net externally supplied flow into one component of R, up to orientation: summing the vertex conservation equations over that component cancels its internal edges and expresses e's flow in terms of external flow and the other crossing chord flows. Therefore `det([B,r_μ]_C)=±p_μ(R)`; summing μ gives the asserted Euclidean square. The resulting Q≥0 also follows directly as a minimum of a positive weighted sum of squared edge momenta. The formula is independent of the chosen routing r, since changing r by a cycle flow does not change the augmented minors.

These identities establish the ordinary positive-weight U,V formulas and their graph combinatorics. They do not establish that the Taylor converter transformation preserves the required measure and constraint form, which remains a separate finite-regulator/operator problem in the sibling work. The coefficients here are real Euclidean, not a statement about Minkowski contour prescriptions.
