# Decorated aligned-sector prefix estimate (working proof)

**Conditional setting.** Fix a connected finite four-dimensional graph with polynomial local vertex factors of homogeneous momentum degrees d_v. Let S_j be an ordered edge prefix and let its connected bridgeless blocks be B. At each vertex express each momentum factor as a linear combination of incident line momenta or external momenta. Assume the positive-χ converter model, linewise Gaussian measure and tree/two-tree/unicycle formulas proved in the companion B12 notes actually realize the aligned Taylor-forest operator. This operator identification remains a hypothesis. Each selected block B has a converter χ_B; for blocks not selected set a_B=0. Let a_B be the number of converter derivatives acting on the whole expression. Put `N_B=Σ_(v∈V(B)) d_v`.

**Claim.** For each fixed Wick term, compact external momenta, and any fixed external-momentum derivatives, the ratio powers after its a_B converter derivatives are bounded by the scalar determinant baseline times

`∏_(j<I) t_j^[Σ_(B block of S_j) (a_B−N_B)/2]`,

up to finite constants and an explicit polynomial in s and s^−1. If the same block B appears at several prefixes, its contribution occurs at each of them. This is a coarse upper bound: negative exponents are allowed. The proof counts all signs absolutely and does not assume cancellation among Wick terms.

**Incidence powers.** At a vertex v, the converted argument on incident line e is `(D_v/D_e)q_e`. In a mean constituent, the tree numerator contributes one D_e; in a covariance constituent the unicycle numerator contributes D_eD_f. Consequently, for any selected block B, these factors together contribute exactly one χ_B for each of the constituent's one or two vertex occurrences lying in V(B). Let that number be n_B∈{0,1,2}. Thus a mean-tree term has exponent `2d_B(T)+n_B`; a covariance-unicycle term has `2d_B(R)+n_B`. The same rule holds if a vertex momentum is an external momentum: it is linear in p, carries one D_v, and is treated as a mean-like factor. These assertions use the formal incidence convention `v∈V(B), e∉B`, including both-ended unselected edges.

**One mean.** If r_B derivatives land on a mean constituent, survival of its χ_B monomial implies `d_B(T)≥(r_B−n_B)/2`. Its tree monomial has prefix rank deficit at least the sum of its block defects. There is no negative inverse-edge scale. This gives the claimed contribution for that constituent. The case of an external momentum factor is identical with zero tree defect: its χ_B exponent is n_B and any nonzero derivative has r_B≤n_B.

**One covariance.** Remove its first line e from the unique cycle of a unicyclic term, yielding a spanning tree T and a factor α_e^−1. At a block B, `d_B(R)=d_B(T)−1_(e∈B)`. If r_B derivatives land on the constituent, survival gives

`d_B(T)−1_(e∈B) ≥ (r_B−n_B)/2`.

At prefix S_j, if e∉S_j the factor α_e^−1 has no negative t_j power. If e is a bridge of S_j, its omitted edge gives one extra prefix-rank deficit beyond the block defects, cancelling the negative t_j power. If e lies in a block B₀, α_e^−1 costs exactly one t_j power and the preceding inequality allocates that cost to B₀. For any other B it allocates none. A **nonselected** block has no χ_B variable and r_B=0; nevertheless the same inequality follows geometrically. When e∈B, its first vertex occurrence lies in V(B). If the second occurrence also lies there, n_B=2 and the inequality is immediate from d_B(T)≥0. Otherwise its line f cannot lie in B; if d_B(T)=0, T∩B spans B, so adding e creates a cycle entirely in B, contradicting that f lies outside B on R's unique cycle. Hence d_B(T)≥1 and the inequality holds. If e∉B it follows from d_B(T)≥0. This covers all blocks whether or not they have converter variables.

**Product and denominator.** In a Wick product, distribute each a_B among mean, covariance, explicit boundary factors, U^−2 and the residual exponential by the ordinary product/chain rules. The total n_B across numerator constituents is N_B. A derivative of U^−q or the Euclidean exponential has the previously proved aligned-tree gain at least half its derivative order for every selected block and has no negative t_j power. Summing the constituent inequalities therefore yields `(a_B−N_B)/2` at each block, while the omitted-bridge factors cancel all inverse-edge ratio powers not allocated to blocks. Any undifferentiated χ factors are bounded by one. This proves the claimed prefix bound; finite Wick and derivative sums only change constants.

Let `ω(B)=4L(B)−2|B|+N_B` and let Δ_v be nonnegative integer auxiliary labels. Suppose every block with `ω'(B)=ω(B)+Σ_(v∈V(B))Δ_v≥0` has its Taylor remainder and thus `a_B=ω'(B)+1`; all other blocks have a_B=0. Combining the bound with the scalar prefactor gives a ratio-integrability parameter

`η_j = b(S_j)+Σ_(B block of S_j)[−ω(B)/2+a_B/2]`.

For a selected block the bracket is `(1+Σ_BΔ_v)/2≥1/2`. For an unselected block, ω'(B)<0 and Δ≥0 imply integer ω(B)≤−1, so the bracket is at least 1/2. Each bridge contributes 1. A nonempty prefix contains a block or bridge, hence η_j>0. Therefore, under the stated operator/converter hypotheses, all proper-prefix ratio integrals have a uniform absolute bound, including polynomial local numerators and odd degrees. This is the aligned-prefix estimate only: the s→0 Taylor-coefficient/remainder cases, analytic realization of the converter and nested Taylor maps, non-aligned coefficient-branch induction, and any QAP/BRST claim remain to be proved.

The labels give a stronger explicit margin. For an unselected block, integer `ω'(B)≤−1` implies `−ω(B)/2≥(1+Σ_(v∈V(B))Δ_v)/2`; for a selected block this value is exact. Let C_j be the union of vertex sets of all loop-bearing blocks of S_j. The blocks are vertex-disjoint. If S_j has at least one block, summing their contributions and dropping all but one constant half gives

`η_j ≥ (1+Σ_(v∈C_j)Δ_v)/2`.

If S_j has no block, C_j is empty and its at least one bridge gives η_j≥1, so the same inequality holds. This label-sensitive aligned bound remains valid with nonnegative integer Δ_v and shows which surplus powers may be available to a later strong induction. It does not by itself prove the source's more refined cross-contraction exponent comparison or the coefficient branches.

For comparison with the strong induction stated on Volkov's visually inspected slide 149, define `cycl_S(S_j)` to contain those vertices v for which every member y of `S∪{Λ}` containing v has a cycle through v in `y∩S_j`. Because Λ itself is included, every such v lies on a cycle of S_j and hence lies in C_j. Since all Δ_v are nonnegative, the displayed aligned lower bound also implies `η_j≥(1+Σ_(v∈cycl_S(S_j))Δ_v)/2`. This proves the required **base-case label comparison** within the aligned estimate; it does not prove preservation of the more restrictive cycl set under the minimax coefficient-branch split.
