# Finite converter conservation and diagonal momentum change

Let F be a finite vertex-disjoint/nested family of connected edge-subgraphs of a connected graph G. Fix positive χ_s≤1. For every edge e and vertex v put

`D_e=∏_(s∈F:e∈s)χ_s`, `D_v=∏_(s∈F:v∈V(s))χ_s`.

An edge in s has both endpoints in V(s), so D_v/D_e at an incident pair v,e is exactly the product of the χ_s for those s with `v∈V(s)` and `e∉s`. We call these boundary incidences even when both endpoints of e happen to lie in V(s). With an orientation, consider the formal converted vertex constraints

`Σ_e ∂_(ve) (D_v/D_e) q_e = D_v p_v`.

After the invertible diagonal change `q_e=D_e q'_e`, division by D_v gives the **ordinary** graph conservation equations `Σ_e ∂_(ve) q'_e=p_v`. Conversely every ordinarily conserved primed flow gives a unique converted flow. Thus each incidence boundary factor is accounted for, including an edge not selected in s whose two endpoints both lie in V(s), and nested boundary factors multiply. External momenta attached at a vertex acquire precisely the χ factors of the family members containing that vertex.

Choose a simultaneous zero-defect spanning tree T for F. With the chord components q_e, e∉T, as the independent variables, the positive-χ change to q'_e is diagonal and has d-dimensional Jacobian `∏_sχ_s^(dL(s))`; this is the chord-count proof in `b12-converter-defect-identity-work.md`. For fixed original α_e>0, the converted Gaussian has `β_e=α_eD_e²` on the primed edge momenta. Consequently in d=4 the normalized tree/two-tree polynomial exponents and determinant cancellation derived in the other notes apply, provided the amplitude uses exactly the above constraints and chord measure.

This lemma is an exact algebraic description of a specified converted flow model for χ_s>0. It does **not** yet prove that this model is the result of applying the forest's nested zero-momentum Taylor remainders to the original graph integrand, that the canonical Taylor maps are routing-independent across overlapping forests, or that all χ=0 and δ↓0 operations can be interchanged. The χ=0 endpoint requires the separate normalized determinant and derivative bounds. Those operator and limit statements remain indispensable for the BPHZ theorem.
