# Degree bookkeeping for a quartic counterterm contraction (working lemma)

Let s be a connected loop-bearing edge-subgraph of a connected four-dimensional φ⁴ graph. Let H be a connected edge-subgraph containing s, with all vertices incident to its selected edges. Write H/s for the multigraph obtained by contracting all edges of s to one vertex, keeping every edge of H outside s, including any resulting self-loops and parallel edges. Then

`L(H)=L(s)+L(H/s)` and `|E(H)|=|E(s)|+|E(H/s)|`.

For the first identity, contracting connected s removes `|V(s)|−1` vertices and `|E(s)|` selected edges; apply L=E−V+1 to all three connected graphs. This also covers tadpoles and multiedges. Consequently, for the scalar denominator degree `ω_0(K)=4L(K)−2|E(K)|`,

`ω_0(H)=ω_0(s)+ω_0(H/s)`.

A Taylor monomial of total momentum degree d inserted at the contracted vertex changes the latter graph's scaling degree to `ω_d(H/s)=ω_0(H/s)+d`. Therefore

`ω_d(H/s)=ω_0(H)−ω_0(s)+d ≤ ω_0(H)` whenever `0≤d≤ω_0(s)`.

The φ⁴ incidence count gives `ω_0(s)=4−E_s`, where E_s counts every external half-edge of s, including cut original internal lines. For the only nonvacuum superficially divergent types, E_s=4 or 2, the inserted local monomial has d≤4−E_s. Its canonical vertex deficit is `δ_s=4−E_s−d≥0`: it is at most marginal. For several nested contractions the same identity applies successively to the actual contracted decorated graph, **provided** each successive subtraction degree is computed with all existing numerator degrees. One cannot automatically reuse the uncontracted scalar value after oversubtractions or arbitrary composite insertions.

This comparison is a power-counting identity and does not itself establish the analytic Taylor-operator factorization, the consistency of subtraction degrees across all quotient subgraphs, or the uniform integrability of the forest sum. In particular it says nothing about quotient subgraphs whose edge lift does not contain all of s; those require their own compatibility/overlap analysis. It is therefore an ingredient, not an all-graph convergence proof.
