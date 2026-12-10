# Routing independence of a massive polynomial graph kernel at fixed proper-time cutoff

Author: root. Independent review pending. This is a finite-cutoff lemma for B12's routing interface, not the overlapping-forest convergence theorem. In particular, it does not identify the simultaneous converter formula with the full forest operation, prove the decorated sector estimates, remove the cutoff, or establish a renormalized QAP.

## 1. Precisely defined kernel

Let γ be a finite connected oriented graph with I≥1 internal edges, V vertices and ℓ=I−V+1 independent cycles. Multiple edges and self-loops are permitted. Delete one row of its incidence matrix to obtain D, of size (V−1)×I. Each momentum has d real Euclidean components, with fixed positive integer d. Boundary half-edge momenta are restricted by their total conservation equation; choose independent real coordinates p on that linear space. Their net vertex source is Jp, including the deleted-row conservation equation. The internal momenta obey Dq=−J'p. The exceptional connected graph with no internal edges is one local vertex: its kernel is simply its prescribed polynomial in p and has no routing or integration issue.

Choose a spanning tree T. Its reduced incidence matrix D_T is square with determinant ±1: remove a leaf of T other than the deleted vertex; the row at that leaf has one entry ±1, so expansion of the determinant reduces to the smaller tree. Induction ends with the empty determinant 1. In particular D_T is invertible over the integers. A particular routing R p is obtained by putting all chord momenta zero and solving q_T=−D_T^{-1}J'p. The deleted-row equation follows because every incidence column and the full source sum to zero.

For each chord c, put its chord component equal to 1, all other chord components zero, and solve its tree components from D_T. This gives a column of an integral fundamental cycle matrix B. Every real solution of Dq=0 has exactly one expansion Bk: take k to be its chord coordinates, subtract Bk, and the remaining tree-supported cycle is zero by invertibility of D_T. The same argument shows that the columns of B are an integer basis of the integer cycle lattice. For V=1 these assertions use the empty tree, and B is the identity on the self-loops. Thus every internal solution is q(k,p)=Bk+Rp, with B acting identically on each Cartesian component.

Give each edge a mass m_e>0 and a common proper-time lower cutoff δ>0. Let P(q,p) be any fixed polynomial, possibly complex valued, in internal and boundary momentum components. Define

K_δ(p) = ∫_[δ,∞)^I dα exp(−Σ_e m_e² α_e)
           ∫_R^(dℓ) [dk/(2π)^(dℓ)] P(Bk+Rp,p) exp(−Σ_e α_e |(Bk+Rp)_e|²).

For ℓ=0 the inner integral is evaluation with no loop variables. All statements below are for this Euclidean positive-mass kernel. A polynomial numerator which refers separately to an arbitrarily chosen loop coordinate rather than to physical line/boundary momenta is outside the stated routing-invariance claim.

## 2. Absolute convergence and all boundary derivatives

Fix a compact boundary-momentum set C. Since B has full column rank, there is σ>0 with |Bk|≥σ|k|. Let M_C bound |Rp| on C. The elementary inequality |a+b|²≥|a|²/2−|b|² follows from 2|a||b|≤|a|²/2+2|b|². Therefore

Σ_e α_e |q_e|² ≥ δ|Bk+Rp|² ≥ δσ²|k|²/2−δM_C².

Every derivative ∂_p^a of P(q,p) exp(−Σα q²) is a finite sum of a polynomial in α,k,p times the same exponential. This follows inductively: q is affine in k,p; differentiating P preserves polynomial form, and differentiating the exponential multiplies it by −2Σ_e α_e q_e·∂_p q_e. Thus, for each fixed a, the absolute value of the differentiated integrand on C is bounded by

C_(a,C) (1+Σα_e)^A (1+|k|)^B
 exp(−m_*²Σα_e) exp(−δσ²|k|²/2),

where m_*=min_e m_e>0 and A,B are finite nonnegative integers. The factor exp(δM_C²) has been absorbed into C_(a,C). The bound is integrable: expand the finite α polynomial into monomials and use one-dimensional exponential integrals on [δ,∞), and use radial Gaussian integrability in R^(dℓ). For ℓ=0 omit the Gaussian factor. It follows by dominated differentiation that K_δ is C^∞ in all independent boundary coordinates, derivatives pass through both integrals, and fixed-cutoff Fubini holds for these derivatives. No constant here is asserted uniform as δ↓0.

## 3. Exact affine routing invariance, including derivatives

Let B' be another integer basis of the same cycle lattice. Each column of B' has integer B-coordinates, so B'=BU with integer U; reversing the argument gives an integer inverse. Taking determinants proves det U=±1. Let R'p be a second linear particular solution for the same vertex source. D(R'−R)p=0, so R'−R=BC for a linear map C on the boundary-coordinate space. Then

B'k'+R'p = B(Uk'+Cp)+Rp.

The affine substitution k=Uk'+Cp has Jacobian |det U|^d=1, preserves every physical line momentum q_e, and leaves all α_e unchanged. Hence the two integral definitions of K_δ(p) are exactly equal for every p. Since both are smooth by §2, their derivatives of every order are equal too. This argument includes the chain-rule contributions from the p-dependent shift: it does not equate differentiated integrands with k and k' held fixed before the appropriate change of variables.

The same equality holds at every fixed α with α_e≥δ, since the Gaussian domination is then sufficient on its own. A cutoff on a chosen loop-coordinate ball would not be invariant under this substitution; the linewise proper-time regulator in the statement is essential to this proof. The factors (2π)^(−dℓ) are also unchanged. A non-unimodular choice of cycle coordinates requires its explicit measure Jacobian and is not covered by the simplified unit-Jacobian formula.

## 4. Finite-cutoff polynomial locality without spectator variables

Choose all independent boundary momenta as p, and hold masses, δ and fixed model couplings as parameters. The degree-r Taylor operator is

t_γ^r K_δ(p)=Σ_(|a|≤r) p^a/a! (∂_p^a K_δ)(0).

Each coefficient exists by §2 and is a number depending on the fixed graph/model parameters. It has no further momentum argument: by definition the kernel was integrated over every internal cycle and has exactly the complete boundary argument p. The result is a polynomial of degree ≤r in the independent boundary momenta. Thus it represents a local polynomial vertex in momentum space at this fixed cutoff. Changing the complete independent boundary coordinates by an invertible linear map changes the coordinate expression of the same Taylor jet; the chain rule identifies the jets and preserves total polynomial degree.

This does not prove that these coefficients have finite δ↓0 limits. Counterterm coefficients may diverge. It does not establish that a partially integrated kernel with additional spectator arguments is local; that object must first be shown to reduce to K_δ(p) in the sense just defined.

## 5. Subgraph factorization inside a larger graph

Let connected γ be an internal edge subgraph of a connected larger graph G. Extend a spanning tree of γ to a spanning tree of G; this is possible by repeatedly connecting distinct components with graph edges. In the resulting fundamental cycle basis, every chord of γ generates a cycle supported entirely inside γ. Thus those ℓ(γ) cycle columns vanish on every edge outside γ. All exterior propagator momenta are independent of these internal loop variables.

At fixed values κ of the remaining loop variables and fixed external momenta P_ext, the momenta carried by the boundary half-edges of γ determine a complete conserved boundary vector p_γ(κ,P_ext). The internal line momenta satisfy the same incidence equation as §1. Subtract the chosen particular routing R_γ p_γ. Their difference is a cycle, so it equals B_γ[k_γ+c(κ,P_ext)]. The shift of k_γ has unit Jacobian. It converts the subgraph's kernel to the intrinsic K_(γ,δ)(p_γ), with no remaining κ dependence except through p_γ, provided its numerator is a polynomial in its own line and boundary momenta and its own fixed couplings.

If the full integrand factors as the subgraph numerator/propagators times an exterior numerator/propagators, Fubini from §2 then integrates those internal loops and proper times to this kernel. For scalar φ⁴ integrands the numerator factorization is immediate because it is 1. For a specified polynomial local-vertex model the factorization must allocate each vertex factor consistently and retain all incident boundary arguments; arbitrary nonfactorizing numerators are not silently included.

Replace this subgraph kernel by its Taylor polynomial before identifying its formal boundary arguments with p_γ(κ,P_ext). This gives the fixed-cutoff local insertion described in §4. Derivatives with respect to P_ext after this identification differentiate the inserted boundary polynomial by the chain rule; they do not keep its numerical boundary momentum artificially fixed.

For a vertex-disjoint finite family of connected subgraphs, the union of their spanning trees is a forest and extends to a spanning tree of G. The preceding argument gives all internal cycle subspaces simultaneously, with disjoint supports. Their kernels have separate formal boundary arguments, so Taylor maps acting on those separate arguments commute. If a single exterior line joins two subgraphs, its physical momentum enters both boundary vectors only at the final identification, with the appropriate opposite orientations; it is not counted as two independent exterior propagators. The shared physical boundary value does not invalidate the pre-identification factorization or commutation.

## 6. What remains before a forest-to-converter theorem

The preceding statements remove an affine-routing ambiguity for each explicitly factorized finite-cutoff kernel and each vertex-disjoint family. They do not yet establish the full nested forest construction. For nested subgraphs, one must inductively prove that every inner Taylor insertion is allocated as the same local polynomial in the parent and quotient kernels, that the parent Taylor operation differentiates all glued boundary dependences, and that the resulting operation is identical to the subtraction operation used in the target forest formula. The finite graph coefficients and derivatives exist, but existence is not that operator identity.

In particular, independence of an integrated forest amplitude would permit different adapted cycle bases for different compatible forest classes; it would not imply a single pointwise converter integrand for incompatible classes. The claimed χ-polynomial determinant/mean/covariance representations, their simultaneous routing identification, endpoint estimates, decorated quotient induction and δ-uniform convergence must still be supplied. This lemma must not be cited as closing them.

No original paper is transcribed in this proof. It is a modern direct graph/Gaussian calculation at a specified regulator. Its independence and locality claims are limited to the exact hypotheses above.
