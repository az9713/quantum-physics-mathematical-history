# C61 global external/source momentum bound for fixed graphs

## Claim and scope

Fix a finite connected 1PI graph in the fully massive broken-SU(2) model, using B12's complete-boundary, inside-first, fixed-original-α forest prescription. For the compact-ξ extension, expand every vector line into one of the two reviewed split-line terms and apply the forest operation to each resulting graph. Include any fixed finite collection of local polynomial source marks, including a dimension-five insertion, and keep their Fourier momenta among the independent boundary variables. Let z collect all independent Euclidean boundary/source-momentum components after total momentum conservation. Write S=Σ_e α_e for the sum over every denominator line of the expanded graph, and fix a compact interval K=[ξ_-,ξ_+] with 0<ξ_-≤ξ_+<∞.

For every fixed multi-index γ of derivatives in those independent momentum coordinates, the cutoff amplitude and its γ-th boundary/source-momentum derivative have a bound

\[
|\partial_z^\gamma\mathcal A_{G,\delta,\xi}(z)|\le C_{G,\gamma,K}(1+\|z\|)^{N_{G,\gamma}},\qquad 0<\delta\le1,
\]

with constants independent of δ and ξ in the compact interval. The same bound holds after δ→0. It is a fixed-graph statement conditional on B12's frozen forest theorem and on the already checked split-line interface. It is not a bound uniform over graph order, source degree, or arbitrary local operator families, and proves no QAP, counterterm closure, or scheme equivalence.

The important strengthening over B12's compact-momentum estimate is that the coefficient can be chosen globally polynomial in *all* independent external and source momenta. The proof keeps the positive Euclidean Gaussian and Taylor-remainder gains; it does not estimate a Taylor difference by its separate unsubtracted terms.

## 1. The actual-network electrical-flow lemma

Let G be connected, orient its non-loop edges, and let ∂ be the incidence map with the convention that ∂q is net flow out of vertices. Let j=(j_v) be four-vector vertex sources with total sum zero. For positive edge weights α, minimize

\[
E(q)=\sum_e\alpha_e\|q_e\|^2\quad\text{subject to}\quad\partial q=j.
\]

The constraint is nonempty because G is connected and j has zero total. Strict convexity on the cycle space gives a unique minimizer. For one Cartesian component, Lagrange multipliers give vertex potentials V_v, unique up to an additive constant, with

\[
q_e^*=\frac{V_{\mathrm{tail}(e)}-V_{\mathrm{head}(e)}}{\alpha_e}.
\]

For a non-loop edge with nonzero drop, orient it from larger to smaller potential. Choose a level a strictly between its endpoint potentials and set A_a={v:V_v>a}. The chosen edge leaves this cut. Every edge crossing the cut is directed from higher to lower potential, so every crossing flow is nonnegative. Summing the vertex balance over A_a cancels internal edges and gives the total outgoing cut flow as the sum of j_v over A_a. Hence

\[
|q_e^*|\le\left|\sum_{v\in A_a}j_v\right|\le\frac12\sum_v|j_v|.
\]

The last inequality follows from \(\sum_vj_v=0\): the positive and negative parts of the scalar list have equal sums, each equal to half its \(\ell^1\) norm. If the endpoint drop is zero, the flow is zero. A self-loop has zero potential drop and its minimizing flow is zero. To pass directly to the Euclidean vector norm, fix an edge with \(q_e^*\ne0\) and let \(u=q_e^*/\|q_e^*\|\). Project every source and every edge flow onto \(u\). Because the quadratic energy is a sum of independent Cartesian-component energies, \(u\cdot q^*\) is the scalar electrical minimizer for sources \(u\cdot j_v\). The scalar cut bound therefore gives

\[
\|q_e^*\|=u\cdot q_e^*\le\frac12\sum_v|u\cdot j_v|\le\frac12\sum_v\|j_v\|.
\tag{1}
\]
If \(q_e^*=0\), (1) is immediate. This proves the edgewise vector bound without a dimension-dependent loss.

Write j_v=J_v z, where J_v maps the finite-dimensional independent boundary/source coordinate space to the four-vector source at vertex v; ||J_v|| below denotes its Euclidean operator norm.

\[
Q(z;\alpha):=\min_{\partial q=j}\sum_e\alpha_e\|q_e\|^2
\le\frac14\Bigl(\sum_e\alpha_e\Bigr)\Bigl(\sum_v\|J_v\|\Bigr)^2\|z\|^2.
\tag{2}
\]

Indeed the minimizer obeys (1), and summing \(\alpha_e\|q_e^*\|^2\) proves (2). The coefficient is independent of every positive α, including arbitrarily small weights. This proves the proposed network-center estimate for an *unmodified conserved-flow graph*; it also handles self-loops, parallel lines, arbitrary positive edge weights, and vector-valued four-momenta.

In B12's exact positive-χ converter graph, D_e is a product of converter parameters and therefore lies in (0,1]. The change of variables `q_e=D_e q'_{e}` maps transformed flows to an ordinarily conserved primed flow with the same vertex source j_v(z). Its quadratic weights are β_e=α_eD_e²>0. Applying (1) with these weights and multiplying back by D_e gives the same center bound for each physical q_e. Therefore its minimum energy is bounded by S times one quarter the square of the fixed source norm, with S=Σ_e α_e and D_e≤1. The projection estimate for primed Gaussian lines gives covariance at most [2√(β_eβ_f)]⁻¹; multiplication by D_eD_f gives [2√(α_eα_f)]⁻¹ for physical lines. These are exact interior-χ network statements; converter endpoints use B12's polynomial-continuation argument.

## 2. Why the network-center argument is not enough for Taylor transformers

The inside-first Taylor remainder introduces linear interpolation parameters and can change the quadratic form before the remaining loop variables are integrated. The center of that *transformed* Gaussian need not obey (1). For example,

\[
\alpha(t\ell+p)^2+\beta\ell^2
\]

has minimizing center \(\ell_*=-\alpha t p/(\alpha t^2+\beta)\). It is unbounded in the joint limit \(t\to0\), \(\beta=\alpha t^2\), where \(\ell_*=-p/(2t)\); it is not unbounded when only beta tends to zero at fixed nonzero t. Its minimum exponent coefficient is nevertheless \(\alpha\beta/(\alpha t^2+\beta)\le\alpha\), so testing at ell=0 controls the exponent even though the center route fails uniformly. It would be incorrect to apply the electrical-flow lemma to this transformed center or to infer a global estimate from a compact-set constant alone.

What survives, and is all the interpolation argument needs, is positivity and a bound on the *minimum energy*. For any transformed finite-dimensional Euclidean Gaussian of the form

\[
Q(z)=\inf_\ell\left\{\sum_e\alpha_e\|L_e\ell+R_ez\|^2+
\sum_r\beta_r\|L'_r\ell+R'_rz\|^2\right\},\qquad \alpha_e,\beta_r\ge0,
\tag{3}
\]

the infimum is nonnegative, and by testing ℓ=0,

\[
Q(z)\le\left(\sum_e\alpha_e\|R_e\|^2+\sum_r\beta_r\|R'_r\|^2\right)\|z\|^2.
\tag{4}
\]

In B12's boundary-scaling/quotient construction, the R maps are fixed incidence routings composed with finitely many scalar boundary scalings in [0,1]; the split-line choice and graph are finite. Their operator norms therefore have a finite graph-dependent bound. The weights in (3) are original proper-time variables or their nonnegative interpolation multiples; their sum is at most a fixed graph-dependent multiple of S. Consequently every transformed Gaussian exponent in the finite forest remainder has

\[
0\le Q_\nu(z;\alpha,\theta,\chi,\xi)\le C_G S\|z\|^2,
\tag{5}
\]


uniformly in interpolation parameters θ, converter parameters χ, and compact positive ξ. Equation (4), rather than a bound on the transformed center, proves (5). If a proposed transformer does not admit representation (3) with uniformly bounded source maps and total weight bounded by a graph constant times S, it is outside this claim and must be checked separately.

## 3. A polynomial interpolation lemma

Let z be a vector of n independent real boundary/source-momentum coordinates. For fixed graph/Schwinger/interpolation parameters, suppose one term of the already-subtracted integrand is

\[
F(z)=P(z)e^{-Q(z)},
\]

where P has coordinatewise degree at most N and the real quadratic form Q obeys 0≤Q(z)≤C S||z||². Fix a reference momentum μ>0 (for C61 choose μ=m_*). B12 supplies a pointwise sector envelope M for |F| on the fixed compact ball ||z||≤μ√n. Set s=(1+μ²S)⁻¹/². In each coordinate choose N+1 distinct nodes in [-1,1]; their tensor grid has (N+1)^n points. At each grid point μsu,

\[
Q(μsu)\le C S μ²s²n\le Cn,\qquad
|P(μsu)|=e^{Q(μsu)}|F(μsu)|\le e^{Cn}M.
\]

The tensor Lagrange formula is an identity for every such polynomial, not an asymptotic approximation:

\[
P(z)=\sum_{u\in\mathcal G}P(μsu)\prod_{j=1}^n\ell_{u_j}(z_j/(μs)).
\]

Each fixed one-dimensional Lagrange basis polynomial has degree N, so its absolute value is bounded by C_N(1+|x|)^N. The finite tensor sum therefore gives

\[
|F(z)|\le|P(z)|\le C_{n,N,C}(1+μ²S)^{nN/2}(1+\|z\|/μ)^{nN}M.
\tag{6}
\]

Here we used exp(-Q(z))≤1 and 1+||z||/(μs)≤√(1+μ²S)(1+||z||/μ). This converts a compact-ball estimate into a global polynomial bound without estimating the transformed Gaussian center. A sharper multivariate interpolation set could reduce nN, but is unnecessary.

For any fixed z-derivative, differentiating P exp(-Q) gives a finite sum of the same form. The polynomial degree increases by at most one per derivative because Q is quadratic: its first derivatives are linear, its second derivatives are constant, and higher derivatives vanish. Thus (6) applies with a finite enlarged degree Nγ. The exact radial Taylor remainder of order r can be written as (1/r!)∫₀¹(1-u)^r[(z·∇)^(r+1)F](uz)du. It is also polynomial times a positive Gaussian: its exponential is exp(-Q(uz)), and the directional derivatives only raise the polynomial degree by a finite amount. Nested remainders give finitely many such terms/integrals, with finite degree determined by the graph and Taylor orders.

## 4. Recursive transfer without breaking Taylor cancellations

The interpolation lemma is not applied to arbitrary forest summands. Raw terms in a Taylor difference, and internal Taylor coefficients considered by themselves, can have divergent Schwinger-parameter integrals. The induction object is the assembled forest remainder in B12's exact fixed-original-alpha convention, together with its pointwise sector envelope; it is never replaced by a sum of separately integrated forest terms.

For each fixed graph, derivative order, and finite local-mark family, prove inductively a sector estimate of the form

\[
|\partial_z^\gamma\mathcal R_{G,\mathcal S}(z;\alpha)|
\le C_{G,\gamma}(1+\|z\|/\mu)^{N_{G,\gamma}}M_{G,\mathcal S}(\alpha),
\tag{7}
\]

where M is B12's joint fixed-alpha sector majorant, including the common positive-mass exponential, alpha-line factors, overall-scale power, and all prefix-ratio gains. Constants and the finite exponent may depend on the graph, family, derivative order and source marks, never on z or the cutoff. The precise B12 sector exponents and fixed-alpha convention are retained unchanged.

**Aligned base.** When every eligible forest part is an ordered-prefix disk, use B12's exact converter/integral-remainder representation, not a raw Taylor difference. At this base, B12 §§14–17 prove the prefix and overall-scale powers for each fixed Wick term after the Taylor remainders have been written as converter-derivative/integral-remainder terms. The Gaussian mean of each line is linear in z; the electrical-flow estimate (1) bounds its coefficient uniformly in positive alpha. Covariances and determinant factors are independent of z. Each local numerator and converter derivative contributes a polynomial of finite degree. The real Gaussian is exp(-Q_nu(z)) with Q_nu nonnegative; its z derivatives only insert factors built from first derivatives of Q_nu, linear in z, and second derivatives, independent of z. By (3)–(5), these coefficients carry at most finite graph-dependent powers of S, never inverse source scales. Thus each already-subtracted base Wick/remainder term has a global polynomial factor in z while retaining its B12 prefix gains. Alternatively, apply the compact-ball interpolation lemma only to these already-subtracted terms with their own B12 pointwise sector envelopes; its extra S-polynomial is bounded near S=0 and absorbed by the positive-mass exponential at infinity. A derivative of fixed order raises only the finite polynomial degree.

**No-pivot branch.** B12's exact forest-word partition restricts the family to S_0, a strictly smaller finite family on the same graph. Do not split its forest sum into raw terms. Apply the inductive sector estimate to the assembled R_{G,S_0}. The B12 closure and cycl-set comparison show that its joint sector majorant is no worse than the parent M; 0<t_j<=1 permits dropping surplus positive ratio powers. This proves (7) for the no-pivot branch.

**Pivot branch.** For each minimal selected non-disk pivot s containing the maximal non-disk edge tau, use B12 §26's fixed-alpha factorization. Keep each term as the product of (i) its inside-forest Taylor coefficient c_beta(alpha_s), evaluated at the complete boundary momentum zero, and (ii) the assembled quotient forest remainder with its degree-|beta| local insertion. The coefficient has no z dependence after the Taylor projection; the quotient insertion has finite polynomial degree and is within the decorated-vertex induction. Apply the established global sector bound to the assembled quotient remainder, not to individual quotient forests. The coefficient and quotient alpha integrations are kept joint under the original Hepp-sector indicator. B12 §§27–28 compare the restricted internal and quotient scale powers exactly with the parent's powers, and §29 proves the joint product is integrable. The induction decreases the finite family measure for both internal and quotient factors. Hence multiplying by the quotient's global polynomial weight changes only its finite exponent and leaves the same small-scale gains and large-scale exponential. A coefficient alone is never integrated or claimed to be bounded by an integrable sector majorant.

Finite sums over pivot labels, Taylor multi-indices, split-line choices, tensor components and external derivatives are finite at fixed graph/source degree; take the largest polynomial exponent and sum constants. In the compact-xi scheme these constants are uniform on K: only finitely many split-line terms occur, their coefficients are bounded, the b-contact factors are bounded by 1/xi_-, and every mass has a common positive lower bound. The linewise cutoff is a common indicator bounded by one and independent of z; dominated convergence gives the same estimate after delta tends to zero. This completes the induction for (7), including fixed dimension-five marks, under B12's stated complete-boundary, inside-first scheme. It does not cover graph-order/source-degree uniformity or another subtraction prescription.

## 5. Schwartz smearing and precise endpoint

After removing the overall momentum-conservation delta function, the fixed-graph amplitude is polynomially bounded in its independent Fourier variables and hence defines a tempered distribution. Pairing it with an arbitrary Schwartz test function g on the full independent boundary-momentum space is absolutely convergent: every fixed polynomial weight times g is integrable. This is the unconditional smearing statement proved here.

If only local source profiles are specified as Schwartz while some external momenta remain unsmeared, those Fourier transforms need not decay in the uncovered directions. In that case hold the external momenta fixed and integrate only the covered source variables, provided their pullback under the conservation constraints is Schwartz in those integration variables. Alternatively, smear the external legs too, so that the induced test function on the full independent momentum space is Schwartz. Parameterize conservation-linked momenta first and include the corresponding linear-coordinate Jacobian. Under either sufficient condition the cutoff limit passes through the smearing integral by the uniform polynomial majorant. Compactly supported smooth sources are a special case. This proves fixed-graph smearing, not convergence after summing perturbative orders.

## Exact interface and exclusions

The B12 input is the frozen `book/bridges/b12-forest-proof.html`, SHA-256 `cdeca89533685a833c6390754c8a4e9cd6f00c1af2a1e2c67b09e5ea1ff3acb6`, especially its exact kernel and compact-boundary definition (§§1–5), converter identity (§§7–10), Gaussian moments and sector bounds (§§11–17), and fixed connected-1PI forest induction (§§18–29). The C61 compact-ξ interface is `ch61-compact-xi-b12-extension.md`, SHA-256 `643bc723d849898fd0701510ec992492364f80647a72bdb9a0ffac718e9f5f21`; it has bounded Terra36/Terra44 interface review. The held C61 HTML is deliberately unchanged by this note.

The conclusion does not apply to an unproved transformer with unbounded source maps, non-Euclidean/indefinite Gaussian exponent, non-polynomial vertex, an infinite source-derivative order, arbitrary disconnected/reducible graphs beyond B12's exact assembly claims, or a graph family with unbounded number/degree of source marks. It proves neither an interacting continuum theory nor a conventional-BPHZ equivalence, QAP, Slavnov identity, anomaly/cohomology/stability theorem, or nonperturbative source functional.