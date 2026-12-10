# Nested local Taylor kernels at one common finite proper-time cutoff

Author: root. Independent review pending. Dependency: the independently reviewed fixed-cutoff routing lemma `b12-fixed-cutoff-routing-root.md`, exact SHA-256 `06bd6bf48c9c0f269c88d211b4f843a2ab6cb38da498e4c9d402603858e4bcc0`.

This note constructs a routing-independent **integrated forest coefficient** for any one fixed nested/vertex-disjoint forest. It does not assert the pointwise simultaneous converter representation, its χ endpoints, any uniform ultraviolet estimate, or the renormalized forest/QAP theorem. The distinction is essential.

## 1. Category of kernels and the exact subtraction convention

Use a finite connected massive Euclidean scalar graph with polynomial local vertex factors, with proper times α_e≥δ>0 on every retained internal edge. Take a forest F of proper connected edge subgraphs, with any two nested by edge inclusion or vertex-disjoint. Each member has an assigned nonnegative integer Taylor degree r_γ. All its independent boundary half-edge momenta are formal arguments subject only to their total conservation; they are not identified with the surrounding graph's loop momenta until the insertion is made. If an unselected line joins two vertices of a subgraph, its two half-edges are among these formal boundary arguments and are identified with opposite momenta only at gluing.

The subtraction operation is defined on the subgraph's **kernel**, not on the exterior propagators. Its Taylor jet is taken at zero in a complete linear coordinate system for those boundary arguments. All parent derivatives subsequently differentiate the glued boundary values by the ordinary chain rule. These conventions are part of the statement: a rule differentiating exterior propagators with a subgraph Taylor operator, or holding inner numerical momenta fixed during a parent derivative, would be a different operation.

Vertex factors must admit consistent local factorization. A factor assigned to an internal subgraph is a polynomial of that subgraph's own incident line/boundary momenta; no vertex factor is duplicated in the quotient. This is automatic for scalar φ⁴ with constant vertices, and is a hypothesis for the polynomial extension. Gluing a local polynomial insertion at a contracted vertex again belongs to this class, even when the quotient has self-loops or vertices of other valence. Polynomial coefficients may depend on δ, masses and fixed couplings, but not on unlisted momentum spectators.

## 2. Recursive construction on a fixed finite forest

Write A_γ^∅,δ(p_γ) for the bare integrated subgraph kernel. For a nonempty proper forest F_γ inside γ, let γ_1,…,γ_s be its maximal members and F_i={η∈F_γ:η⊊γ_i}. They are vertex-disjoint. Recursively form the local polynomials

C_i(p_i)=t_(p_i)^(r_γi) A_(γ_i)^(F_i),δ(p_i).

Contract each γ_i to one vertex in γ, retain the proper-time cutoff on every surviving edge, insert C_i with its formal boundary arguments identified with the momenta incident to that vertex, and integrate all remaining loops/proper times. Call the result A_γ^(F_γ),δ(p_γ). If γ itself is to be subtracted in its own parent, its local insertion is t_(p_γ)^(r_γ) A_γ^(F_γ),δ. No sign is included in this definition: the forest formula supplies (−1)^|F| separately.

This recursion terminates because each child is a proper nonempty edge subset of its parent. Each branch therefore has strictly decreasing finite edge count. Its maximal-member decomposition is unique, so it gives one unambiguous expression. Degenerate quotient graphs with no internal edges are simply their prescribed polynomial local vertices.

## 3. Inductive proof of existence, locality and routing independence

Induct on the number of members of the forest, keeping the graph finite. At zero members, smoothness, all boundary derivatives and routing invariance are exactly the fixed-cutoff routing lemma. Suppose the assertion is proved for every strictly smaller forest. The kernels of all maximal children exist and are smooth; their Taylor jets are polynomials in complete boundary arguments, with finite coefficients at this δ. These coefficients are numbers depending only on the child's masses, δ and fixed couplings, by the inductive construction. No quotient momentum remains as a hidden argument.

After gluing, the product of child polynomials and quotient vertex factors is a polynomial in the quotient's physical line and boundary momenta. The quotient retains positive edge masses and α_e≥δ. Apply the fixed-cutoff routing lemma to that decorated quotient. Its integral and every derivative in p_γ exist, and every change of integral cycle basis or affine particular routing gives the same result. Any routing change in a child gives the same C_i by the induction hypothesis. Hence the complete A_γ^(F_γ),δ is routing-independent.

If it is itself Taylor-subtracted, all its Taylor coefficients are finite and its jet is a polynomial in p_γ alone. This proves closure and locality for each node of the forest, completing the induction. The proof does not claim any bound uniform in δ; a child's coefficients can diverge as δ↓0 without invalidating this finite-cutoff assertion.

## 4. Identification with the explicitly factorized inner-first Taylor word

For each maximal child, choose a spanning tree of that child. The union is acyclic because the children are vertex-disjoint; extend it to a spanning tree of the parent. The resulting fundamental cycles split into internal child cycles, supported only in their child's edges, and quotient cycles. At fixed quotient momenta, the internal child routing differs from its intrinsic boundary-only routing by an affine internal cycle shift. The fixed-cutoff lemma removes that shift without changing measure or any physical line propagator. Thus every exterior factor is independent of the internal child cycles and child proper times.

All loop/proper-time integrals, and every finite derivative needed in any of the finitely many Taylor jets, are absolutely convergent at this δ. This follows by repeated application of the explicit Gaussian-times-polynomial domination in the fixed-cutoff lemma, after each already-integrated child jet has become a finite polynomial coefficient. Consequently a child's Taylor operator may be commuted with its own internal integrations, and distinct child integrations may be performed by Fubini in either order. Their formal Taylor maps commute because they act on separate boundary-argument slots **before** those slots are glued.

Apply this argument recursively to each child's own maximal descendants. It identifies the recursive coefficient with the following factorized inner-first procedure: separate independent formal boundary arguments at every node; perform the descendant Taylor operations on their own kernels; glue each resulting local polynomial into its parent; then perform the parent's Taylor operation and integrations. This is the same procedure at every depth, proved by induction rather than assumed from a simultaneous pointwise momentum routing.

Parent differentiation includes all chain-rule terms. More explicitly, after a child polynomial is glued its factor is Σ_a c_a[p_i(k_parent,p_parent)]^a, with p_i affine in the parent line/boundary momenta. Each ∂_(p_parent) acts on those affine expressions and on the other parent factors by the ordinary product and chain rules. Differentiating under the parent integrations is justified by the same fixed-δ domination. Terms obtained by differentiating the inserted polynomial cannot be discarded. When a child's unintegrated representation is used instead, its extra parent-momentum dependence from an internal affine loop shift is accounted for by the routing equality and its already-proved derivative equality; it does not create an additional momentum spectator in c_a.

The argument explicitly includes a line joining two disjoint children: its single propagator and proper time stay in the exterior kernel; its two endpoint momenta enter the two children only through the final gluing map. It also includes an exterior line with both endpoints inside one child, which becomes a self-loop after contraction. That line is never integrated twice and is never included in the child's α domain merely because its endpoints lie there.

## 5. Finite multilinearity, and its limited consequence for regrouping

At each quotient vertex, the amplitude is multilinear in the inserted polynomial: the integrand is a product of the vertex factors, and integration is linear. Each Taylor jet is linear in its kernel. Hence finite sums of child kernels or polynomial insertions may be distributed through the recursive expression. All forest sums at fixed finite graph order are finite, so there is no exchange of an infinite series with an integral in this statement.

In particular a signed finite sum of forest coefficients can be regrouped using an exact bijection of its forests, provided each coefficient is interpreted by the same factorized inner-first convention of §§1–4. A bijection preserving all nodes, Taylor degrees, parent-child order and final graph gluing preserves each integrated coefficient. This supplies a routing-independent meaning for the finite operator-word partition in the earlier forest-combinatorics notes, **if** that partition uses precisely this convention. It does not establish an identity for an alternative source prescription whose Taylor maps, regulator or renormalization-part definition have not been matched to it.

Neither linearity nor a forest bijection equates the whole forest sum with a product over overlapping parts: incompatible parts still cannot occur together in one forest. Nor does regrouping by itself bound the absolute value of any group uniformly as δ↓0.

## 6. Remaining boundary

This proof closes only the nested finite-cutoff kernel construction, finite-cutoff local polynomiality and routing independence under the stated subtraction/vertex-factorization convention. To use it in the universal B12 theorem, independently verify that the target's exact forest operation has this convention, derive the simultaneous χ-converter representation of each compatible remainder branch with all Jacobians/chain rules, prove decorated-sector and coefficient-branch estimates uniform through χ=0 and δ↓0, and justify regulator removal. Renormalized locality/QAP, vector/ghost/source extensions and BRST remain separate obligations. No original Hepp or Zimmermann source is transcribed or claimed newly inspected here.
