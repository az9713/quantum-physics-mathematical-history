# Adjusted divergence degree is preserved by a full quotient lift

Let s⊂H be connected edge-subgraphs, let s be contracted to one vertex v_s, and let ω be the ordinary graph degree computed including any original polynomial momentum numerator degrees. Let Δ_v≥0 be auxiliary integer oversubtraction labels attached to original vertices, and put `ω'(H)=ω(H)+Σ_(v∈V(H))Δ_v`. Suppose the Taylor coefficient replacing s has degree d with `0≤d≤ω'(s)`. Define a quotient label by

`Δ'_(v_s)=ω(s)−d+Σ_(v∈V(s))Δ_v = ω'(s)−d ≥ 0`,

and leave every other label unchanged. For any connected quotient subgraph u incident to v_s, let H=s∪u denote its full lift. The contraction identity of `b12-contraction-degree-work.md` gives the ordinary decorated quotient degree `ω_ext(u)=ω(H)−ω(s)+d`. Its adjusted degree is therefore

`ω'_ext(u)=ω_ext(u)+Σ_(v∈V(u))Δ'_v = ω(H)+Σ_(v∈V(H))Δ_v = ω'(H)`.

For a quotient subgraph u not incident to v_s, neither its ordinary degree nor its labels change, so the adjusted degree is also preserved. Thus, for *full lifts*, the predicate `ω'≥0` is exactly the same before and after contraction, even though the physical quotient degree alone can decrease. Together with `b12-quotient-1pi-lift-work.md`, this establishes preservation of the 1PI and adjusted-degree predicates for nontrivial full quotient lifts. The Taylor coefficient degree bound is essential to keep Δ' nonnegative; the auxiliary label is a bookkeeping oversubtraction parameter, not a physical vertex degree.

This calculation independently spells out the adjusted-degree relation displayed on visually inspected Volkov 2023 slide 153. It does not establish that a chosen family of parts is closed under prefix union/intersection after contraction, that all overlapping partial lifts are represented, that forest Taylor maps factor with consistent routing, or that decorated numerator estimates meet the sector bounds. It is one algebraic step toward that induction, not the general theorem.
