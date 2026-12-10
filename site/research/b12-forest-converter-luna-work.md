# Finite forest-to-converter identity and non-aligned regrouping

**Scope.** This note establishes an exact finite-regulator operator identity for a forest family, a sector-aligned converter formula, and a disjoint regrouping of all non-aligned forest terms. It does not establish the contracted decorated-graph induction estimate or regulator removal required for the all-graph massive Euclidean φ⁴ theorem in `b12-phi4-universal-target.md`.

## 1. Graph and operator conventions

Fix one finite connected 1PI Euclidean graph `G`, a finite edge order `e_1 < ... < e_I`, and a common lower Schwinger cutoff `δ>0` on all `I` internal edges. All masses are positive. Let `A` be the finite family of proper loop-bearing 1PI subtraction parts used at this graph order. Compatibility means strict edge containment in one direction or vertex-disjointness; a forest is a compatible subset. This is the vertex-disjoint convention of the active target. A shared-vertex, edge-disjoint pair is therefore incompatible under this convention.

For `s in A`, write `q_s in R^(r_s)` for a fixed independent coordinate system of its external momenta and `z_s` for all spectator momentum coordinates held fixed by its Taylor operation. Its subtraction degree `d_s >= 0` is the degree actually assigned at the present induction stage, including any existing local insertions. Define

\[
t_s f(q_s,z_s)=\sum_{|a|\le d_s}\frac{q_s^a}{a!}\,\partial_{q_s}^a f(0,z_s).
\]

At the fixed cutoff, every graph integral and the finite number of momentum derivatives used below are finite: each α_e\geδ, positive masses control the large-α tail, and the Gaussian matrix is positive definite on the independent loop space. The identities below are first identities of regulated integrands/operators. The same identities pass through the fixed-cutoff loop and Schwinger integrations by finite linearity and Fubini; none asserts a δ\downarrow0 limit.

**Routing needed for forest operators.** For a fixed forest, choose a cycle-space basis adapted to its nested/disjoint subgraphs: cycle spaces of vertex-disjoint members are direct summands, each strict descendant's cycles are a subspace of its ancestor's cycles, and these are completed by a basis of the quotient graph. At fixed α, the corresponding loop integrations are iterated full-space integrals. For vertex-disjoint subgraphs, first give each factorized subgraph kernel its own formal boundary-line arguments. If one unselected line joins two such subgraphs, keep its common physical momentum in the exterior kernel and use two formal boundary arguments (opposite orientations) in the kernels until the final gluing map identifies them. Apply each Taylor map to its own kernel before gluing; this makes the two disjoint maps commute, even though the glued line momentum later appears in both kernels. For nested subgraphs, likewise keep independent formal arguments at the factorized stage, apply the inner Taylor map first, then glue its Taylor polynomial into the parent/quotient kernel and apply the outer map to the resulting expression. Any dependence of the inner boundary arguments on outer external momenta after gluing is differentiated by the outer map through the chain rule; those arguments are not held fixed after identification. This specifies the operator order, conditional on the stated factorization/routing, and does not imply that a simultaneous converter routing or loop-variable change is valid at χ=0.

For a forest `F`, `T_F` is the ordered operator word with strict subgraph Taylor maps applied inside-first. With operators composed right-to-left, if `s` is strictly contained in `t`, then the word contains `t_t t_s`. Taylor maps for vertex-disjoint subgraphs commute under the fixed routing. Set

\[
\mathcal R_{\mathcal A}(G)=\sum_{F\in\mathrm{For}(\mathcal A)}(-1)^{|F|}\,\mathcal T_F,
\qquad \mathcal T_\varnothing=I.
\]

If the whole graph has a prescribed outer operation `O_G`, the formulas apply as `O_G R_A`, keeping `O_G` outside every proper-subgraph word. For `ω(G)<0`, `O_G=I`; if the induction case is an overall Taylor coefficient or remainder, the corresponding `O_G` is kept exactly as defined there.

## 2. Exact identity for one compatible family

If every pair in a subfamily (B\subseteq\mathcal A) is compatible, then every subset of (B) is a forest. Expansion of the ordered product therefore gives

\[
\mathcal R_B(G)=\prod_{s\in B}^{\mathrm{outside\ left}}(I-t_s).
\tag{1}
\]

The order in (1) puts a containing subgraph to the left of its strict descendants. For vertex-disjoint factors the order is immaterial. This is a literal finite operator identity, not an estimate.

For one subgraph (s), the converter formula follows from one-dimensional Taylor's integral remainder along the ray χ\mapsto χq_s. Let (g(\chi)=f(\chi q_s,z_s)). Taylor's theorem with integral remainder gives

\[
(I-t_s)f(q_s,z_s)=\frac1{d_s!}\int_0^1(1-\chi)^{d_s}
\left.\left(q_s\cdot\nabla_u\right)^{d_s+1}f(u,z_s)\right|_{u=\chi q_s}\,d\chi.
\tag{2}
\]

Indeed, with the ray direction q_s held fixed, (g^{(j)}(0)=\left.(q_s\cdot\nabla_u)^j f(u,z_s)\right|_{u=0}); thus the degree-(d_s) Taylor polynomial of g at zero is exactly t_s f(q_s,z_s). In (2), u is an independent argument during differentiation and is set to χq_s only afterward. Formula (2) needs (d_s+1) continuous derivatives on the segment; fixed Schwinger cutoff and positive masses provide them for the regulated graph integrand.

Consequently, for a pairwise compatible family (B), (1) can be replaced by the iterated composition of the remainders (2), one χ_s for each (s\in B), with the same inside-first operator order. This produces an integral over ([0,1]^B). It is safe to write this as Volkov's single simultaneous converter integrand only after checking the momentum coordinates: for nested subgraphs, derivatives act on the outputs of all inner converter maps, and all chain-rule terms must be retained. A bare product of radial derivative symbols is not a substitute for that ordered composition unless those maps act on independent coordinates or their commutation has been proved.

For the ordered sector, let (S_j=\{e_1,\ldots,e_j\}). Let (B\subseteq\mathcal A) be the distinct nonnegative-degree loop-bearing bridge blocks of all prefixes (S_j). The bridge-block note proves that these blocks are nested or vertex-disjoint across prefixes. Thus (1) applies to this entire sector family. It gives exactly the aligned remainder/converter part of the forest sum.

## 3. Non-aligned forest regrouping

Let (N=\mathcal A\setminus B). For a nonempty edge set (s), write (m(s)=\max\{i:e_i\in s\}). For a forest (F) with (F\cap N\ne\varnothing), define

\[
\tau(F)=e_j,\qquad j=\max_{s\in F\cap N}m(s).
\]

Among the members of (F\cap N) containing (\tau(F)), choose the unique inclusion-minimal member (s(F)). It is unique: every such member contains the same edge, so vertex-disjointness is impossible and forest compatibility forces a chain. Every other selected non-aligned member has maximum edge index less than (j), except a selected strict superset of (s(F)) in the same chain, whose maximum edge index is also (j). A same-priority incomparable selected member cannot occur because it would share τ with (s(F)) and violate forest compatibility.

For each edge `e_j` and `s in N` with `m(s)=j`, define two finite families. The containment/disjointness condition is imposed first; the class-and-priority condition is imposed in addition:

\[
\begin{aligned}
\mathcal A^{<j}_{\rm in}(s)&=\{a\in\mathcal A: a\subsetneq s\ \land\ [a\in B\ \lor\ (a\in N\ \land\ m(a)<j)]\},\\
\mathcal A^{\le j}_{\rm out}(s)&=\{a\in\mathcal A: [s\subsetneq a\ \lor\ V(a)\cap V(s)=\varnothing]\ \land\ [a\in B\ \lor\ (a\in N\ \land\ m(a)\le j)]\}.
\end{aligned}
\tag{3}
\]

The interior family excludes non-aligned members containing τ, because such a strict submember would contradict the choice of s as the inclusion-minimal selected member containing τ. The exterior family permits non-aligned strict supersets with maximum edge index j; they can be selected in the same forest and contain the pivot. No selected non-aligned exterior member can have maximum edge index >j, by the definition of τ(F). Sector-aligned exterior members may have larger edges.

The complete forest operator has the exact finite decomposition

\[
\boxed{\displaystyle
\mathcal R_{\mathcal A}(G)
=\mathcal R_B(G)
-\sum_{j=1}^{I}\ \sum_{\substack{s\in N\\m(s)=j}}
\mathcal R_{\mathcal A^{\le j}_{\rm out}(s)}(G)\,t_s\,
\mathcal R_{\mathcal A^{<j}_{\rm in}(s)}(G).}
\tag{4}
\]

**Proof.** Forests with no member of N are exactly the subsets of B, and their signed sum is R_B. Every other forest F has the unique pair (τ(F),s(F)) above. Removing s(F) divides all the remaining members into strict interior and exterior sets. Forest compatibility with s(F) forces this: a compatible member is contained in s, contains s, or is vertex-disjoint from s. The two sides are mutually compatible: an interior member is contained in every exterior superset and vertex-disjoint from every exterior member disjoint from s. The forest's other aligned members are unrestricted. Every other non-aligned member has maximum edge index <j, except possibly a strict exterior superset of s with maximum edge index j; such a member belongs in the exterior chain and is permitted. No strict interior non-aligned member contains τ, by the minimality of s(F). Thus the choices are exactly forests F_in in For(A_in^{<j}(s)) and F_out in For(A_out^{≤j}(s)), independently. Conversely each such pair, together with s, gives one forest in the (j,s) class. The sign contributes one extra minus. In the ordered operator word the result is exactly R_out t_s R_in: all strict interior maps act first, t_s next, containing exterior maps afterward, and disjoint exterior maps commute. This is a bijection preserving each operator word, so summing proves (4). □

Equation (4) is the non-aligned regrouping at finite order. Its first term admits (1)–(2) and the bridge-block χ-gain analysis. Every other term has one distinguished non-aligned Taylor coefficient t_s, surrounded by compatible inner and outer forests; lower-priority non-aligned members may occur inside, and same-priority non-aligned strict supersets may occur outside. It is the exact algebraic reason an overlap proof must handle a coefficient/contraction case as well as an aligned Taylor-remainder case; it is not legitimate to replace all of R_A by a product of converters.

## 4. Fixed-cutoff contraction of the coefficient term

For a connected `s subset G`, choose a cycle-space basis of `G` whose first `L(s)` vectors span the cycle space of `s`, and complete it with lifts of a cycle basis of `G/s`. The rank identity `L(G)=L(s)+L(G/s)` makes this possible. With the same linewise Schwinger domain `α_e in [δ,infinity)`, fixed-cutoff Fubini separates the `s`-loop coordinates from the quotient loop coordinates. The coefficient interpretation below uses the usual subgraph factorization: keep the propagators of lines outside `s` in the quotient kernel, and give the subgraph and quotient kernels independent formal boundary-momentum arguments until their gluing. The Taylor operator `t_s` acts on the subgraph kernel's arguments only. Under that convention, the inner forest sum acts on the `s`-subintegrand; `t_s` replaces its dependence on the independent cut momenta `q_s` by

\[
\sum_{|a|\le d_s}\frac{q_s^a}{a!}\,
\left.\partial_{q_s}^a A_{s,\delta}^{\rm in}(q_s;k_{G/s},p)\right|_{q_s=0}.
\tag{5}
\]

The Taylor operation produces a polynomial of degree at most `d_s` in `q_s`. Its coefficients are finite fixed-cutoff integrals but may still depend non-polynomially on quotient momenta or spectator variables. They define a local counterterm at the contracted vertex only if `q_s` is a complete independent set of the subgraph's boundary momenta and the factorization removes every spectator dependence from the subgraph coefficient (including the inner forest maps). That locality condition is not proved here. Subject to it, a member of `A_out` containing `s` maps to its quotient by `s`, and a member vertex-disjoint from `s` is unchanged; the line cutoffs on all surviving lines remain `α_e >= δ`. Thus the polynomial coefficient insertion is exact at common cutoff under the stated factorized routing convention, but its locality and compatibility with the converter's simultaneous momentum rescaling remain separate obligations.

This factorization alone does **not** identify the image family with the complete subtraction family of the decorated quotient. The (s)-insertion changes the canonical degree at the contracted vertex; additional 1PI components may be created by intersection with a sector prefix or by maximal-component extraction. The simple contraction-degree identity in `b12-contraction-degree-work.md` proves

\[
\omega_d(H/s)=\omega_0(H)-\omega_0(s)+d\le\omega_0(H)
\quad(0\le d\le\omega_0(s)),
\tag{6}
\]

for a **full lift** (H\supseteq s). It does not prove that every divergent decorated quotient component has a unique full 1PI lift in the original family, nor that every lifted Taylor map has the same routing/order after contraction. Those are precisely the interface conditions needed before invoking the quotient induction.

## 5. Counterexample to the tempting full-product identity

For two overlapping parts (s_1,s_2), the admissible forests are ∅, {s₁}, {s₂}. The exact forest operator is

\[
I-t_{s_1}-t_{s_2},
\]

whereas the product of both converter remainders expands as

\[
(I-t_{s_1})(I-t_{s_2})=I-t_{s_1}-t_{s_2}+t_{s_1}t_{s_2}.
\]

The last term is forbidden by forest compatibility and is not generally zero. Even for simple degree-zero evaluation projections on independent variables, take (f(x,y)=1+x+y), (t_1f=f(0,y)), and (t_2f=f(x,0)). Then (t_1t_2f=1\ne0). Thus replacing an overlapping forest sum by the product over every divergent subgraph is false as a finite operator identity. Equation (4), with its coefficient/contraction terms, avoids this error.

## 6. The remaining exact lemma for convergence

To turn (4) into the target theorem, the following **decorated quotient closure and induction lemma** is still required. Fix an ordered sector and common cutoff δ. For every non-aligned (s) in (4), every inner-forest Taylor coefficient (5), and every external quotient subgraph generated by the outer forest, prove that:

1. The maximal 1PI components obtained from the quotient subgraph's intersection with a sector prefix and from its union with that prefix have a finite, explicitly defined lift/contraction correspondence; every nontrivial component is assigned exactly once, including graphs with shared vertices but no shared edges under the target convention.
2. After contraction, the quotient Taylor degrees are computed with the insertion momentum degree (d\le d_s); the lifted and quotient subtraction maps obey the same routing and inside-first order as (4), and the common δ cutoff is preserved on each original surviving line.
3. The resulting decorated graph family is closed under those maximal-component, prefix-intersection and prefix-union operations, with strictly smaller induction measure for every coefficient branch. No omitted quotient divergence or double-counted forest is introduced.
4. For both the converter remainder branch (2) and the coefficient branch (5), the Gaussian/tree and two-tree polynomials have nonnegative exponents (2\,\mathrm{defect}_s(R)), including the contracted decorated vertex; their differentiated sector powers dominate every Taylor degree and yield a δ-uniform integrable bound after the finite regrouping.

Items 1–3 are a precise finite graph/operator requirement; item 4 is its analytic estimate. The current notes prove bridge-block laminarity, the simultaneous zero-defect spanning tree and conditional tree/two-tree converter bounds for the aligned family. They do not prove these four statements for (4)'s coefficient branches. Volkov's 2023 KIT lecture, leaves 148–149 and 161–165, presents a route with vertex oversubtraction labels Δ_v, closure under maximal 1PI components after prefix unions/intersections, a separate Taylor-coefficient induction case, and a finite-ε converter change of loop basis. The visual source map and exact limits are recorded in `b12-volkov-proof-source-map.md`. I independently inspected local page images 161, 163, 164 and 165; the lecture is a modern route, not an original proof, and I have not reconstructed its minimax closure or base-case bounds.

In particular, a bound on χ derivatives of (U^{-2}\exp(-V/U)) for aligned blocks cannot be applied to the (t_s) coefficient terms in (4) without the decorated quotient lemma. Nor does (6) alone give the required quotient closure. No δ\downarrow0 limit, full BPHZ convergence theorem, local QAP, or BRST result is claimed here.
