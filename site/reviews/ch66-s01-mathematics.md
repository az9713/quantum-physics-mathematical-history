# Independent mathematics review: C66-S01 configuration spaces and braid statistics

**Reviewer:** Luna, independent model review  
**Reviewed artifact:** `book/chapters/ch66-s01.html`  
**Exact SHA-256:** `cf2642c3e1bdf2c404bfc16e55424753e20c4f205b2b1b0f6e1754c440266b13`  
**Verdict:** **Bounded mathematical PASS** for the displayed configuration-space, braid-presentation, scalar-character, flux-phase, and two-body endpoint claims. I found no remaining mathematical defect in the stated domains after checking the relative PL genericity argument and the fixed-edge cone-incidence calculation. The conclusions are limited to collision-free point configurations in Euclidean space and the explicitly stated two-body model.

## Independent proof audit

### Covering and the two-particle case

The action of the finite group `S_N` on ordered configurations `F_N(R^d)` is free. For a configuration with positive minimum separation, disjoint balls around the labelled points give evenly covered neighborhoods, so `F_N → C_N` is a covering. Path lifting gives the endpoint permutation and its kernel is the pure-braid subgroup. The endpoint permutation alone does not record planar winding, as the text says.

For `N=2,d=2`, center and relative coordinates give `R² × ((R²\{0})/{r~−r})`. In polar coordinates the relative quotient has `φ~φ+π`; `w=e^(2iφ)` identifies it with `S¹`. The center plane and positive radius are contractible, leaving `π₁(C₂)=Z`. A half-turn of `r` has winding one under `w`; a full turn has winding two. The exchange and inverse claims are correct.

### Planar braid presentation and genericity

The chamber of configurations with strictly ordered `x` coordinates is convex in the ordered cover. A generic loop crosses only single adjacent `x`-tie walls, and the vertical ordering resolves each crossing sign. A based homotopy lifts to the ordered cover; its compact image has a positive minimum separation. The finite PL approximation can therefore be taken sufficiently close to preserve collision avoidance.

I checked the fixed-boundary rank cases added in §4. For a `k=2` stratum, a fixed boundary edge whose projected difference has nonzero direction gets rank two from a generic free vertex. If its projected direction is zero, it is a constant nonzero point because the boundary avoids the codimension-two stratum; a generic segment from that point to the free projected vertex misses zero. For `k=1`, a fixed edge is already transverse at a single tie or can be kept off the wall. For `k>2`, a generic affine triangle misses the stratum. Triangles without fixed edges have free vertices and satisfy the usual finite affine rank/avoidance conditions. There are finitely many simplices and arrangement strata, so the simultaneous choice is available outside a finite union of proper exceptional sets. The displacement bound preserves the original positive separation. This justifies the stated PL general-position lemma without appealing to a smooth transversality theorem.

The movie of a generic homotopy has exactly the required local changes: a wall fold creates/cancels a crossing pair; a transverse double wall is either two disjoint ties or one triple tie; higher independent ties are avoided. At a triple tie the three pairwise equality walls form three lines in the transverse parameter plane. I checked all six vertical orders. Algebraically, if `a=σ_i` and `b=σ_(i+1)`, the six displayed word pairs follow from `aba=bab`: one is the inverse, one is the base relation, one is obtained by multiplying the base relation on the left by `b^−1` and on the right by `a^−1`, and the remaining cases follow by inversion or interchanging `a,b`. For disjoint pairs, the signed crossing variants follow from the positive commutation relation and its inverses. Thus the wall list gives all and only the Artin relations stated in (S66.4).

The exact finite check in `book/code/math-ch66-s01-luna-independent-check.py` enumerates the six height orders and verifies their matrix identities. This is a supporting check, not the proof; the proof comes from the explicit movie analysis and the algebra above.

### The `d≥3` comparison and the fixed-edge incidence calculation

Each collision diagonal `D_ij` has codimension `d`. A one-dimensional generic PL path avoids the finite union when `d≥3`. For a loop, the chapter first replaces it by a sufficiently close polygonal loop with the same basepoint; positive minimum separation gives a collision-free homotopy between them.

The annular collar is now explicit: corresponding vertices of the outer and inner homothetic polygons receive the same loop values. Each triangulated annular quadrilateral maps into the one boundary-loop segment between its endpoint configurations; it therefore avoids all collision diagonals. The inner polygon is triangulated as a cone to one free vertex.

For a fixed inner boundary edge and a particle pair, let `u,v∈R^d` be the endpoint relative vectors and `z` the free cone-vertex relative vector. The edge is collision-free, so `0∉[u,v]`. The affine triangle collides for that pair exactly when `0∈conv{u,v,z}`. The coefficient of `z` must then be positive, and solving for `z` gives `z=−t w` for some `t≥0` and `w∈[u,v]`. These bad vectors lie in `span(u,v)`, of dimension at most two. For `d≥3` that set has empty interior; the full-coordinate difference map onto `z=r_i−r_j` is surjective, so its bad preimage also has empty interior. A finite union over the boundary edges and particle pairs cannot fill the cone-vertex coordinate space. Choosing the cone vertex outside it makes every inner triangle collision-free. This closes the fixed-boundary case that the earlier candidate only asserted.

The resulting disk proves `π₁(F_N)=0`; path connectivity follows from the analogous one-dimensional perturbation. The ordered cover is therefore universal, and the endpoint-permutation map `π₁(C_N)→S_N` is onto by path connectivity and one-to-one by simple connectivity. Thus `π₁(C_N(R^d))≅S_N` for `d≥3`, with the Euclidean collision-free scope stated in the text.

### Characters, phases, and the coincidence domain

For `N=2`, characters of `Z` are `n↦e^(inθ)`. For `N≥3`, a one-dimensional unitary representation sends adjacent generators to commuting phases; the adjacent braid relation forces `u_i=u_(i+1)`, and every common phase satisfies the relations. Factoring through `S_N` further imposes `u²=1`. The universal-cover condition `ψ(φ+π)=e^(iθ)ψ(φ)` gives `ℓ=2n+θ/π`; a full relative turn carries the squared exchange phase.

The ideal charge–flux example has `∮A·dr=Φ` and phase `e^(iqΦ/ℏ)`. In an exchange, the two half-circle contributions sum to `qΦ/ℏ`; the extra minus sign for fermionic constituents is explicitly separated. Its self-flux, short-distance, and coincidence-domain limits are appropriately stated.

For the relative radial operator, the zero-energy exponents are `ρ^(±ν)` for `ν=|ℓ|>0`; the singular branch is in `L²(ρ dρ)` exactly when `ν<1`. At `ν=0`, `1` and `ln ρ` are both locally square-integrable. The Green form for `0<ν<1` has the displayed `2ν(B₁* A₂−A₁* B₂)` coefficient, and real projective boundary data `B=λA` (plus `A=0`) give rotationally invariant self-adjoint choices. The text correctly avoids inferring microscopic core physics or claiming a unique Hamiltonian from the braid phase.

## Presentation note

The held 976… candidate had an outdated review-status line. The status-only successor below corrects it; the mathematical statements are unchanged.

## Reader and print verification

I checked the exact hash above in Chromium at 1440 px and 390 px. Document widths fit their viewports; MathJax rendered 178 containers with zero MathJax errors; there were no broken images or page errors. At 390 px, the three overwide equation containers are focusable and respond to right-arrow scrolling. The actual A4 PDF has 7 pages; all three problem headings and all three solutions appear. The native `beforeprint`/`afterprint` events expose every solution in print and restore the mixed `[open, closed, open]` state. I inspected the desktop/mobile screenshots and printed pages 3–5; no equation or section text collides or clips.

Independent artifacts:

- `book/code/math-ch66-s01-luna-independent-check.py` — SHA-256 `89fbd907a6f0eae36914f1516311d3a98e9ab2866f9858cb0ebb2446132f7906`.
- `book/reviews/math-ch66-s01-luna-independent-check.json` — SHA-256 `b673dd2d94b68b8c660d02594c0ad396d66c5692b0aa9bc507a513b26d638f00`.
- `book/code/math-ch66-s01-luna-reader-check.py` — SHA-256 `a027391ec25e875f76eecf5629ef601c0ca6da5d68ac6b5eeb2f76f1560f69fd`.
- `book/reviews/math-ch66-s01-luna-reader-results.json` — SHA-256 `cc151d2900bc518b992a23051425393f4c764a3513150433fa694580d05b57eb`.
- `book/reviews/math-ch66-s01-luna-reader-print.pdf` — SHA-256 `cfa7bdda7e416e3a03ea0381d3006787d1b883f38dee2fddc4e4d57724098891`.

The screenshot and page-render artifacts are retained as `book/reviews/math-ch66-s01-luna-reader-{1440,390}.png` and `book/reviews/math-ch66-s01-luna-print-page-{1..7}.png`.

## Scope limit

This verdict is for the stated topological and differential-operator model. It does not certify the uninspected Leinaas–Myrheim technical pages, the full history of anyon theory, the microscopic derivation of a quasihole phase, or the unrelated experimental claims listed as open obligations in the main C66 ledger.


## Successor transfer: status-only update

I verified the current artifact at SHA-256 cf2642c3e1bdf2c0… against the preserved 976… snapshot. Replacing exactly the old opening status paragraph with the current bounded-review/remaining-obligations paragraph reproduces the entire current HTML byte-for-byte; no other content differs. I reran the reader check on the current exact hash: 1440 px and 390 px document widths fit; 178 MathJax containers rendered with no errors or broken images; the three mobile overflow equations scrolled by keyboard; the seven-page A4 PDF contained all three problem headings and solutions; native print events restored the mixed details state. Reader results SHA-256 f9dc4e41c0bd3a2c15ced03dde257886adb80ced71e6c530d7f656aa7e780c72; PDF SHA-256 a3ebe63acc067d87c9ec38380cfa99b82a12aeaa74fea2e4f1f58994cadfc36d. The bounded mathematical verdict transfers to this successor.
