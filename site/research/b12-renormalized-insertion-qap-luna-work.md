# Renormalized scalar coupling insertion (working proof)

## Scope and hypotheses

This is an order-by-order Euclidean scalar parameter-insertion identity. It is not a proof of the general quantum action principle, a field-redefinition Ward identity, or a Slavnov–Taylor/BRST identity.

Work in massive four-dimensional scalar φ⁴ theory at a fixed finite graph order. Use the common proper-time cutoff α_e≥δ, the complete-boundary inside-first forest convention, fixed zero-momentum Taylor operators, and the graphwise forest convergence result for that same convention. Let a real coupling g multiply

`∫ d⁴x O(x)`, where `O(x)=φ(x)^4/4!`.

The Euclidean weight is `exp(−S_int)`, so each ordinary interaction vertex contributes `−g`. A graph G with V vertices has bare weight `(-g)^V A^0_(G,δ)(p)`, where A⁰ contains no interaction-vertex signs. The propagator, masses, subtraction degrees, edge routing, regulator, and subtraction points are independent of g. At each perturbative order there are finitely many graph types. No convergence of the perturbation series is assumed.

For a graph G, write the regulated forest operation as

`R_(G,δ)(g) = O_G Σ_(F∈For(G)) (−1)^|F| T_F A_(G,δ)(g)`,

where `O_G=I` for negative overall degree and otherwise is the prescribed outer Taylor remainder. `T_F` and `O_G` are linear momentum-space operations independent of g. A marked vertex is a distinguished φ⁴ vertex at which the positive operator O is inserted; it does not change the graph topology, valence, or power-counting degree.

## Finite-cutoff insertion identity

At fixed δ every forest sum and every momentum derivative used in the Taylor maps is finite and absolutely integrable. Differentiating under these finite integrals and sums gives

`∂_g R_(G,δ)(g) = O_G Σ_F (−1)^|F| T_F [∂_g A_(G,δ)(g)]`.

For a graph with labeled interaction vertices, `∂_g A_G` is minus the sum over choices of one marked vertex v with a positive O(x_v) insertion; the minus sign is the derivative of the Euclidean vertex factor `−g`. All other propagators and vertices are unchanged. Since the mark does not alter the graph, every proper subtraction part, forest compatibility relation, Taylor degree, and Taylor map is the same as before marking. Thus the derivative is minus the forest-renormalized positive marked-vertex amplitude, including marks inside every Taylor counterterm. In the unlabeled perturbative series, differentiating `(-g)^V/V!` gives `−(-g)^(V−1)/(V−1)!`, the negative positive-insertion sum with the usual symmetry factors.

Define the regulated renormalized positive insertion by applying the same forest operation to marked graphs and carrying the mark through local counterterm subgraphs. Then

`∂_g R_(G,δ) = −R_(G,[∫O],δ)`.

This includes the derivative of Taylor coefficients inside counterterms. Let `\bar R_(γ,δ)` denote the finite proper-forest operator, a linear combination of Taylor maps independent of g, and let

`C_(γ,δ)(g)=−t_γ \bar R_(γ,δ) A_(γ,δ)(g)`.

Then

`∂_g C_(γ,δ)=−t_γ \bar R_(γ,δ) ∂_g A_(γ,δ)=+t_γ \bar R_(γ,δ) A_(γ,[∫O],δ)`.

The positive-insertion counterterm is `C_(γ,[∫O],δ)=−t_γ \bar R_(γ,δ) A_(γ,[∫O],δ)`, so `∂_g C_(γ,δ)=−C_(γ,[∫O],δ)`. It remains a polynomial in the subgraph's external momenta through the same degree as C_γ. Its inverse Fourier transform is supported on the same partial diagonal, so parameter differentiation preserves counterterm locality. The derivative can select any one of several existing vertices; the resulting marked local terms represent operator mixing allowed by the subtraction degree, without classifying a preferred basis of mixed operators.

## Removal of the common cutoff

Fix a perturbative order and compact external-momentum set K. The graphwise forest majorant applies to each marked graph: marking a φ⁴ vertex changes only a coupling factor, not the propagator Gaussian, edge count, superficial degree, forest family, or Taylor orders. The same integrable majorant therefore works uniformly for g in a compact interval. Thus the regulated amplitudes and their g derivatives converge locally uniformly in external momenta and uniformly on compact g intervals.

For g_0,g_1 in such an interval, the finite-cutoff fundamental theorem of calculus gives

`R_δ(g_1)−R_δ(g_0)=∫_(g_0)^(g_1) ∂_g R_δ(u) du`.

Uniform convergence permits passage to the cutoff-free limit. The limit is differentiable in g and its derivative is the limit of the marked, forest-renormalized amplitudes. The same argument after any fixed finite number of external-source derivatives yields connected Green-function insertion identities. This step relies on the uniform marked-graph majorant; finite-dimensional integration by parts alone does not imply it.

At the functional level, let `Z_R[J,g]` be the unnormalized formal generating functional assembled order by order from the renormalized amplitudes, and set `W_R[J,g]=log Z_R[J,g]`. The logarithm removes disconnected vacuum products, while connected vacuum diagrams remain; no division by `Z_R[0,g]` is made. Using Euclidean weight `exp(−S_int)`,

`∂_g W_R[J,g]=−⟨[∫d⁴x O(x)]_R⟩_(J,c)`.

The right side denotes the connected functional with one renormalized positive marked insertion, defined graphwise above; the minus sign follows from differentiating `exp(−S_int)`. If instead one chooses the vacuum-normalized convention `W_R^{norm}[J,g]=log Z_R[J,g]−log Z_R[0,g]`, its derivative is the connected insertion at J minus its J=0 value. The 1PI version follows by formal Legendre transform. For `Γ_R[φ,g]=J·φ−W_R[J,g]`, the terms involving `∂_g J` cancel at fixed φ, so `∂_g Γ_R|_φ=−∂_g W_R|_J`; the right side is the corresponding 1PI insertion functional. Local contact terms are derivatives of the local Taylor counterterms already included in the integrated insertion.

## Local-source distributional form

Let h be a Schwartz test profile. For a local source εh(x) multiplying O(x), h has canonical dimension zero and its Fourier momentum q has mass dimension one. This source insertion adds no propagating field line, so it leaves E_field and the superficial degree `4−E_field` unchanged. For a graph with at least one external field, choose independent boundary momentum coordinates after imposing momentum conservation, eliminate one field momentum, and include q among the remaining independent variables. For every subtraction part containing the mark, include the source momentum among its complete independent boundary momenta on which its Taylor jet acts, retaining the same degree determined by its field legs. A part not containing the mark gets no additional source slot; its usual boundary momenta retain whatever affine dependence on q follows from the chosen routing. At q=0, evaluating the marked jet agrees term by term with the ordinary Taylor jet of the zero-injection marked amplitude: all Taylor monomials containing q vanish, while pure field-boundary derivatives at the origin are unchanged. This remains true for nested parts by inside-first composition, and the source-free parts retain their original maps. Hence setting q=0 after the q-dependent forest subtraction recovers the constant-coupling differentiated forest, including its nested counterterms.

Write F only for the reduced amplitude after factoring out the overall momentum-conservation delta. The global-q estimate below applies to such amplitudes with at least one external field, for which q can be chosen independently as above. A connected vacuum graph with one source insertion instead carries an overall δ⁴(q); it has no pointwise reduced amplitude bound in an independent q variable. For the local-source functional, use the vacuum-normalized convention `W_R^{norm}[J,g]=log Z_R[J,g]−log Z_R[0,g]`; its insertion identity subtracts the J=0 insertion and cancels vacuum-only terms. If one retains unnormalized vacuum terms, handle them separately as the q=0 momentum-conservation distribution or per-volume term, not through the pointwise estimate.

To pass the local-source identity to the continuum as a distribution in the insertion point, establish the following global momentum-growth estimate in addition to the compact-set sector bound. For each fixed graph and Taylor order, there should be C,N and an integrable Schwinger majorant M(α) on the full positive Schwinger domain, all independent of q and cutoff δ, such that

Let `F^red_(G,δ)` denote the reduced parametric integrand after the complete finite forest sum, with the overall momentum-conservation delta factored out. The required bound is

`|F^red_(G,δ)(p,q;α)| ≤ C(1+|p|+|q|)^N 1_{α_e≥δ}M(α)`.

Here p denotes the other independent external momenta, restricted to a compact set K. The same M must dominate every δ-cutoff integrand and remain integrable after δ↓0.

The Gaussian structure gives the momentum dependence. Write the line momenta as `k_e+L_e r` with `r=(p,q)`. The loop quadratic form is positive definite, and completing the square gives a mean linear in r, covariance independent of r, and residual `exp(−Q_α(r))` with `Q_α(r)≥0`. Since Q is the minimum of the nonnegative quadratic form over loop momenta, the zero loop vector gives `Q_α(r)≤Σ_e α_e|L_e r|²≤C(Σ_e α_e)|r|²`. Thus every fixed external-momentum derivative of `exp(−Q)` contributes a finite polynomial in r and the Schwinger scale; its modulus is bounded using `exp(−Q)≤1`. In the aligned base of the finite-graph induction, each Gaussian moment of a polynomial numerator is a finite sum of products of linear means and momentum-independent covariances. The mean/tree and covariance/unicycle estimates supply the same integrable α-sector powers uniformly in the converter variables, including their endpoints; all remaining factors have finite polynomial degree in r. This gives the displayed bound with finite C,N fixed by the graph and derivative order, rather than by a compact-set radius.

For the induction step, fix the original α variables and the parent ordered sector before splitting a pivot branch. The inner Taylor coefficient is evaluated at zero boundary momentum; the quotient has a local polynomial vertex of finite degree. The induction bounds give finite polynomial growth in q for each factor, with its own restricted α-scale powers. Multiply those fixed-α bounds and sum the finite Taylor monomials and forests. The coefficient/quotient scale-transfer identity and non-aligned prefix inequality then give the combined parent powers, which—not the factors separately—form an integrable majorant on the parent sector. This use of the full coupled sector indicator is necessary: an inner coefficient can be divergent in its own α variables, and separate integration of either factor is not justified. The resulting constants and polynomial degree are finite and uniform in δ and converter variables; after the sector and forest sum, the combined parent majorant is integrable over the full positive α domain. Induction over finite graph order therefore proves the global-q bound for this specified forest construction, provided the aligned-base and fixed-original-α pivot estimates apply to every marked graph and its differentiated Taylor remainder. This argument does not infer polynomial growth by enlarging compact sets or by assuming unspecified compact-set constants grow polynomially.

Under these explicit aligned-base and pivot hypotheses, the bound is uniform for the cutoff family. Since `\hat h(q)` is Schwartz, `(1+|q|)^N|\hat h(q)|` is integrable. Fubini and dominated convergence after pairing with h give the cutoff-free tested identity

`∂_ε W_R^{norm}[J;g+εh]|_(ε=0)=−⟨[∫d⁴x h(x)O(x)]_R⟩_(J,c) + ⟨[∫d⁴x h(x)O(x)]_R⟩_(J=0,c)`.

This proves the local-source statement only when the displayed global-q majorant is established for the graph class and all subtractions used. A compact-K estimate with unspecified C_K is insufficient. The polynomial-growth step is an explicit dependency of the local-source QAP, not a consequence of finite-dimensional integration by parts.

## Limits of the result

The integrated identity is the coupling-derivative QAP for the specified massive scalar, finite-order, fixed-subtraction construction, conditional on graphwise convergence and uniform derivative bounds. The distributional local-source identity additionally depends on the global-q estimate just stated. Neither statement proves the QAP for arbitrary composite operators, mass or field redefinitions, changes of regulator, or parameter-dependent normalization conditions; those require additional marked vertex types and chain-rule insertions to be separately power-counted. This work does not derive a continuum functional integration-by-parts identity, a Jacobian for nonlinear field transformations, a symmetry Ward identity, absence of anomalies in another scheme, or any gauge-theory Slavnov–Taylor/BRST statement. The latter is strictly stronger and requires independent control of ghost/source insertions, contact terms, regulator variation, nilpotency, and anomaly cohomology.
