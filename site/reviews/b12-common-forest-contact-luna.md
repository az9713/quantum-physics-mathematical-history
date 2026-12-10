# B12 common-forest/contact work: bounded algebra review

## Exact scope

Reviewed `book/research/b12-common-forest-contact-work.md`, SHA-256 `5c021bea7545640a6524356196503603dca78ebe75d651f5ace45a0a6e80bc35`, plus the associated proper-time example `book/research/b12-contact-cutoff-work.md`, SHA-256 `a698d20fce48c5ab84994aa5430dd21714dc1ba610247ac3a0d016c4c9e6cd48`. This is a partial algebra review, not a C61 QAP or BRST verdict.

## Checked claims

The finite total-degree identities

`∂^a t^D f=t^(D−|a|)∂^a f`, `t^D(p^a f)=p^a t^(D−|a|)f`,

hold in a fixed common coordinate system, with `t^d=0` for negative d. For independent split variables, the five-forest identity

`1−a−b−h+ha+hb=(1−a)(1−b)`

is exactly equivalent to `D∈{r+s,r+s+1}`. The monomial proof and the two necessity witnesses are correct. The edge-set classification of a quotient 1PI subgraph whose preimage has no endpoint-to-endpoint path also checks: the preimage has at most two connected pieces, and the quotient part is their vertex join, so it need not have one full 1PI lift containing the contracted edge.

The heat-kernel identity for the proper-time inverse propagator and the nonzero limit `I_δ→log(2)/(16π²)` check. This correctly rules out discarding a pointwise-vanishing cutoff mismatch under loop integration without a combined bound.

## Material limitation

The independent-variable vertex-join identity cannot be applied after the component momenta have already been restricted by the shared-vertex conservation equation. For the linear restriction `p_A=p`, `p_B=−p`, with `r=s=1`, `D=2`, and `f=p²`, both child first-order jets annihilate f while the parent second-order jet retains it. The five-forest word then gives zero while the split product retains `p²`. This is a counterexample to that unrestricted transfer, not to the scalar B12 theorem: its exact proof convention keeps formal boundary arguments independent until gluing and differentiates the entire glued descendant.

The common-forest/contact note explicitly leaves the actual C61 embedding, derivative-vertex degree matching, quotient-gluing compatibility, overlapping forests and cutoff-limit locality open. Those are necessary before concluding that a renormalized Slavnov breaking is a finite local insertion. The C61 degree estimate is only superficial power counting under its stated propagator/source assumptions; it is not a gauge/ghost forest convergence proof.

## Successor check: c1f7a138

I checked the latest `book/research/b12-common-forest-contact-work.md`, raw SHA-256 `c1f7a1387af66affd1bcfd0cf1be12d192d2f34673f4437d566fe476bb44303c`. The two additions under review are correct as stated.

- **Bridgeless join valence.** In a nonempty connected bridgeless component incident at the shared vertex, one non-loop internal incidence would make that edge a bridge; a self-loop contributes two incidences. Each component therefore contributes at least two half-edge incidences at the shared vertex, so the joined vertex has n_v≥4. A source-free C61 polynomial vertex of symmetric dimension at most four must then have n_v=4 and d_v=0. A single dimension-five marked vertex with n_v=4,d_v=1 is allowed and preserves the degree-mismatch issue. This is an incidence result for the stated join, not a classification of all C61 contact graphs.
- **Formal-before-restriction example.** For F(x,y)=xy with independent first-order child jets and a second-order parent jet, both the five-term forest word and `(1−a)(1−b)` give zero before restriction. Under y=−x, this remains zero. If one instead first restricts F to −p² and redefines both child operators as first-order jets in the same p, the split product gives −p². The difference correctly demonstrates a change of operators/order of operations; it does not contradict the scalar B12 convention or establish a physical graph mismatch.

This narrow successor check does not close the actual constrained-boundary correspondence, the common forest cancellation for C61 contact-contracted graphs, overlapping forests, regulator removal, QAP, or BRST restoration. The previous bounded scope and limitations remain.
