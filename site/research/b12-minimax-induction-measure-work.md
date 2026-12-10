# Strict induction measure for the three abstract minimax branches

Let S be a finite family of proper 1PI edge-sets satisfying the hypotheses of the three B12 set-closure notes. Let τ be the maximal edge index appearing in a non-disk member, and let s∈S be a non-disk member containing τ. Use `|S|` as the induction measure; no assertion that edge indices decrease in every quotient branch is needed.

* **No pivot selected.** `S₀={u∈S:u is a disk or τ∉u}` is a strict subset of S because s is removed. Hence |S₀|<|S|.
* **Internal graph.** `S_in={u∈S:u⊊s, τ∉u}` is a strict subset of S because s itself is excluded. Hence |S_in|<|S|.
* **External quotient.** The family S' consists of proper quotient 1PI sets u with full/disjoint lift f(u)∈S, as defined in `b12-quotient-family-closure-work.md`. The lift is injective: deleting all s-edges from f(u) recovers u. Since each u is nonempty and has only edges outside s, f(u)≠s. Thus f maps S' injectively into `S\{s}` and |S'|≤|S|−1.

Each family is finite. The three strict bounds support well-founded induction on the family cardinality for any proposition whose hypotheses are actually preserved by the previously checked set-closure lemmas. They do not assert that the mathematical expression in a forest coefficient branch satisfies that proposition: the operator factorization, canonical routing, Taylor-degree changes and decorated analytic bounds must still be established. In particular, this measure alone is not a proof of BPHZ convergence.
