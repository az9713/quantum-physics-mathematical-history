# Causal-factorization route to first-breaking locality (working derivation)

## Purpose and boundary

This is a conditional distributional proof route for the *first nonzero perturbative Ward/Slavnov breaking* in a causal time-ordered-product construction. It is separate from the B12 complete-boundary, inside-first proper-time forest prescription. It does not establish equivalence between those schemes, identify a particular C61 finite-regulator breaking, prove anomaly absence/removability, or prove a general QAP. The final inference to a local polynomial also needs a finite scaling-degree/power-counting bound.

## Causal-factorization locality proposition

Let Minkowski space be `M=R^(1,3)` with a fixed inertial time coordinate, and let `T_n(O_1(x_1),...,O_n(x_n))` be operator-valued distributions for local homogeneous insertions. Assume:

1. **Causal factorization.** If the supports of two nonempty insertion families are separated by a Cauchy surface and I is later than J, chronological factorization is T_n(I∪J)=T_|I|(I)T_|J|(J), with later block on the left. For spacelike-separated supports either orientation follows by graded symmetry.
2. **Graded symmetry and derivation.** The time-ordered products are graded symmetric under simultaneous permutation of entries and arguments. A homogeneous local Ward differential s, of parity |s| in {0,1}, acts by the graded Leibniz rule and on local insertions by their local jet variation.
3. **Lower-order identity.** After the chosen local normalizations, for every (k<n) the Ward defect (A_k=sT_k-\sum_i(-1)^{|s|\epsilon_i}T_k(O_1,\ldots,sO_i,\ldots,O_k)) vanishes as a distribution, including on all lower-order partial diagonals. Here \(\epsilon_i\) is the sum of preceding parities in the fixed ordering.

Then the order-n defect `A_n` has support only on the total diagonal
\[
\Delta_n=\{x_1=\cdots=x_n\}.
\]

### Proof of the off-diagonal cover

Take any configuration (x=(x_1,\ldots,x_n)\notin\Delta_n\). If the minimum time coordinate is strictly below the others, let (I) be the nonempty set of all points attaining that minimum and (J) the rest. Since the configuration is finite, the gap between the two time levels is positive. There are product neighborhoods of (x) and a Cauchy surface between them, so causal factorization applies on an open neighborhood. If all times are equal, the configuration is not on the total diagonal, so choose one spacetime point among the distinct spatial positions and let (I) be all insertion labels at that point, (J) the remaining labels. The two finite spatial point sets have positive separation. Choose a smooth bounded function f on three-space equal to +1 near the I positions and −1 near the J positions, with finite gradient bound G. For epsilon>0 with epsilon G<1, the graph t=t0+epsilon f(x) is a spacelike Cauchy graph; it lies above the I points and below the J points. Small product neighborhoods preserve the separation, so causal factorization applies. In either case (I,J) are nonempty and each has fewer than n labels.

On this neighborhood J is later than I (or the clusters are spacelike). Use graded symmetry to order the later J block first, with its Koszul sign, so chronological factorization is T_J T_I. Apply the graded derivation to this product. The terms in the Ward-defect sum split into those differentiating J and those differentiating I, with exactly the same graded product signs. Thus
\[
A_n(I\cup J)=A_{|J|}(J)T_{|I|}(I)+(-1)^{|s||J|_s}T_{|J|}(J)A_{|I|}(I),
\]
where `|J|_s` is the total parity of the first, later block. Both lower defects vanish by assumption, as full distributions, so (A_n) vanishes on the neighborhood. Such neighborhoods cover (M^n\setminus\Delta_n), hence \(\operatorname{supp} A_n\subseteq\Delta_n\). The use of *full* lower-order identities is essential: if a lower breaking remains on a partial diagonal, its product with a separated spectator need not be supported on the n-point total diagonal.

For a one-point insertion the total diagonal is the whole one-point configuration space, so the support statement is vacuous; its polynomial classification still follows from the scaling-degree lemma below. For n≥2 the cover proves the nontrivial locality assertion.

## From diagonal support to a local coefficient

Write y_i=x_i−x_n for i=1,…,n−1 and z=x_n. The relative-coordinate dimension is N=4(n−1). Pair the operator-valued distribution with arbitrary vectors in its common dense domain. Apply the point-support argument in the y variables with z as a spectator: on each compact z set, finite order and Taylor-flat tests give

`A_n(z,y)=Σ_{|α|≤M} C_α(z) ∂_y^α δ^(N)(y)`,

where the C_α are operator-valued distributions in z. To see the parameterized step, on compact z/y supports use the finite-order bound for the distribution in (z,y), subtract a cutoff times the degree-M Taylor polynomial in y, and apply the Taylor-flat cutoff estimate in the relative variables uniformly over the compact z set. The remainder is annihilated; the coefficients are the distributions C_α(ψ)=(-1)^|α| A_n(ψ(z)χ(y)y^α/α!) on z-tests ψ, with χ=1 near y=0. A uniform scaling-degree bound s in the relative variables makes M≤floor(s−N), with the sum empty when s<N. Translation covariance makes these coefficients transform covariantly; it does not make arbitrary matrix elements constant. For a translation-invariant numerical coefficient (for example a vacuum coefficient), simultaneous translation invariance does reduce C_α(z) to constants. In operator-valued perturbative QFT, identifying C_α(z) as a finite local Wick-polynomial density requires the usual local-composite/Wick-algebra hypothesis; support alone proves distributions on the total diagonal, not their field-polynomial nature.

Under that local-composite hypothesis, Fourier transformation in the relative variables gives a polynomial in the n−1 independent relative momenta of degree at most floor(s−N). Thus causal factorization plus restored lower-order identities gives total-diagonal support; finite scaling degree and local-composite closure turn it into finite local polynomial freedom.

For the selected C61 symmetric grading, if an independent power-counting argument bounds one ghost-number-one breaking insertion by dimension five, and the n ordinary interaction densities have dimension at most four, the usual Euclidean loop count gives at most
\[
\omega_{\rm loop}\le 5-\sum_{\rm ext}w_i,
\]
where external field/source weights (w_i\) are subtracted and source legs are nonpropagating. If the causal extension is normalized to preserve the corresponding scaling-degree bound, this is the allowed local relative-momentum polynomial degree. The (cFF\) term is dimension five and is not excluded. This line is conditional: the graph-dependent C61 power count and scaling-degree normalization must be established for the causal construction being used.

## What this route does and does not close

The proposition is a practical induction step: if all lower-order Slavnov identities have been restored in one causal scheme, then the first nonzero defect is local by causal factorization and finite scaling degree. It does not prove the lower-order restorations, classify the cohomology, or show the first local breaking is zero or removable. It does not transfer the statement to the B12 proper-time forest prescription; that requires a separate proof that its graph-changing contact operations have the same factorization and compatible local normalizations, or an explicit scheme-equivalence theorem.

For C61 application one must also verify: causal factorization for the relevant ghost/source time-ordered products; graded BRST derivation signs; local action and Jacobian insertions; translation invariance; the dimension-five symmetric grading; scaling-degree bounds for marked/contact graphs; and that the lower identities include their already-chosen local counterterms. A nonlocal regulator remainder is not covered unless its causal-limit contribution is separately shown local. No anomaly-vanishing conclusion follows.

## Primary-source inspection and limits

I inspected original printed pages from the local Numdam issue scan of H. Epstein and V. Glaser, “The role of locality in perturbation theory,” *Annales de l’Institut Henri Poincaré A* 19(3) (1973), 211–295 (local PDF SHA-256 `802fed39964067ebc04e950ab4edde9b557757811156ee57fcb61a2939507908`). Printed p.225 writes the difference of two retarded/advanced splittings and shows its support lies in the intersection, the total diagonal, then gives a finite delta-derivative expression. Printed pp.229–230 state an inductive construction with a lower-order Ward-type formula and require an extension supported in the forward cone and agreeing with the causal distribution outside the backward cone. Printed p.232 constructs a smooth homogeneous separator of the forward/backward cones. Printed p.211 abstract states the authors' locality construction and claims equivalence to BPH prescriptions; I record that as the article's claim, not as an independently verified equivalence. I did not review the whole article's causal-splitting proof, and do not attribute the present derivation or its application to gauge/ghost BRST to the source.
