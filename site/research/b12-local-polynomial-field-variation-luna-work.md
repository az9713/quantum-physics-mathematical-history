# Local polynomial insertions and field variations in massive scalar theory

## Scope

This note extends the scalar coupling-insertion identity to finite families of local polynomial sources and derives the associated field-variation contact identity. It separates three claims that are often conflated:

1. finite-cutoff source differentiation and change of variables are exact algebraic identities;
2. Taylor subtraction counterterms and the resulting contact terms are local by direct Fourier analysis;
3. passing those identities to the cutoff-free limit requires uniform bounds for the marked graphs and any regulator-breaking insertion.

The third claim is conditional below. This note does not prove a general forest convergence theorem for every irrelevant composite operator, nor a gauge-theory quantum action principle, nilpotent BRST identity, or Slavnov–Taylor theorem. It applies the complete-boundary, inside-first scalar forest convention in B12 whenever the stated graph majorants are available.

## Polynomial insertion power counting

Let an insertion monomial be

`P_i(x)=c_i(m) ∂^{a_{i1}}φ(x) ... ∂^{a_{in_i}}φ(x)`,

where each multi-index is finite and `c_i(m)` is a fixed polynomial in the mass parameters. Put `r_i=Σ_j |a_{ij}|` and `d_i^mom=n_i+r_i`. The superscript emphasizes that powers of a fixed mass in `c_i(m)` do not add loop-momentum powers. A finite polynomial operator is a finite linear combination of these monomials and can be treated term by term. Its local source `j_i(x)` has canonical dimension `4−(n_i+r_i+dim c_i)`; a Fourier source momentum `q_i` has mass dimension one and is not a field leg.

Consider a connected subgraph γ with `V_4` ordinary quartic vertices, `N` marked insertion vertices, `I` internal lines, `E` external field half-edges, and `L=I−V_4−N+1` loops. Let insertion i contribute `r_i` derivatives to its numerator. Counting half-edges gives

`4V_4 + Σ_i n_i = 2I + E`.

If all r_i derivative factors are assigned their worst-case loop-momentum scaling, the superficial degree is bounded above by

`ω_naive(γ)=4L−2I+Σ_i r_i = 4−E+Σ_i(d_i^mom−4)`.

This bound includes any number of marked vertices in γ. For one insertion it gives the upper degree `n_i+r_i−E`; for no insertion it reduces to the ordinary φ⁴ degree `4−E`. It need not be the exact degree: some derivatives can land on external legs or combine into an external source momentum. For example, `∂_μ(φ⁴)` contributes only the injected momentum `q_μ` after Fourier transformation, not a loop numerator. If the operator carries fixed powers of m, those factors multiply the amplitude but do not change this loop-momentum upper bound. For a finite polynomial with monomials of different derivative degree, apply the bound separately and use the maximum for a common subtraction map. Taking the complete-boundary Taylor jet through `ω_naive` is a permitted oversubtraction in the massive theory; a sharper graph-specific degree may be used when established. A negative upper degree needs no Taylor subtraction, while a subtraction at a larger degree is an explicit oversubtraction convention.

The formula is a degree count, not a convergence theorem. In particular, for `d_i^mom>4` it predicts higher subtraction degrees. Cutoff removal for all such decorated graphs still requires the corresponding sector majorants; it does not follow merely from the renormalizability of the ordinary φ⁴ interaction.

## Finite-cutoff source identities

Introduce finitely many smooth compactly supported source profiles `j_i(x)` coupled linearly to local monomials `P_i(x)`. At a fixed proper-time cutoff δ, every graph with finitely many such marked vertices has a polynomial numerator and a Gaussian factor with `α_e≥δ`; its loop integrals and all fixed momentum derivatives are absolutely convergent. Choose the complete-boundary Taylor degrees from `ω_naive(γ)` above, independently of the source values. The resulting finite forest operator `R_δ` is linear and source-independent.

For one source, let

`Z_δ[J,j]=∫D_δφ exp[−S_δ[φ]+J·φ+∫j(x)P(x)d⁴x]`,

understood either as the finite graph-generating series at fixed order or as a finite-dimensional regulator integral. Set `W_δ=log Z_δ`, without subtracting `log Z_δ[0,0]`. Direct differentiation gives

`δW_δ/δj(x) = ⟨P(x)⟩_(J,c,δ)`.

For a source entering the action with the convention `S_int=+∫g_i P_i`, the exponent contains `−∫g_iP_i`, so

`δW_δ/δg_i(x) = −⟨P_i(x)⟩_(J,c,δ)`.

The connected expectation is the derivative of `log Z`; it includes the connected vacuum term at `J=0`. If instead `W_δ^norm[J,g]=log Z_δ[J,g]−log Z_δ[0,g]`, the right side is the J-dependent insertion minus its J=0 value. Since the forest maps are fixed linear maps, differentiating the finite-cutoff forest sum marks each eligible vertex and differentiates every Taylor coefficient in its counterterms. This is the same sign and coefficient identity established for the φ⁴ coupling in `b12-renormalized-insertion-qap-luna-work.md`, with `P_i` replacing `φ⁴/4!`.

Repeated differentiation at distinct source points yields the corresponding connected cumulants with several marked vertices. The forest subtraction acts on every subgraph containing any subset of marks, with the degree formula above. Coincident-source singularities are not omitted: their subtractions are the contact terms described next.

## Why the Taylor counterterms are local

Let γ be a divergent subgraph and let `p=(p_1,...,p_s)` be a complete independent set of its boundary field and source momenta after momentum conservation. Its Taylor counterterm is

`t_γ^{ω} A_γ(p) = Σ_{|β|≤ω} p^β (∂^β A_γ)(0)/β!`.

Each monomial `p^β` Fourier transforms into a finite derivative of a delta distribution in the relative coordinates of the boundary fields and marked-source points. Thus the counterterm kernel is supported where all vertices of γ collapse to one point, with finitely many derivatives normal to that partial diagonal. Its coefficient is a Taylor coefficient of the subgraph at zero complete-boundary momentum; it can depend on masses, the cutoff and internal insertion parameters, but is independent of the quotient's external momenta. The quotient amplitude retains its own momentum dependence after the local vertex is glued in. This is a direct consequence of the finite Taylor polynomial, not an appeal to a general locality theorem.

For two or more source insertions, a divergent subgraph containing both marks collapses their relative coordinate as well. Its Taylor term is a distribution supported on `x_i=x_j` (or on the larger partial diagonal determined by γ). Differentiating with respect to the sources therefore produces local contact terms. Their polynomial degree is bounded by `ω_naive(γ)` and is finite at each fixed graph order. If the finite family of operator monomials is closed under all such allowed Taylor terms, the insertions mix within that finite local space; otherwise the space must be enlarged by the finitely many counterterm monomials actually generated at that order.

## Finite-regulator field-variation identity

First use a finite-dimensional field regulator with coordinates `z_a`, a differentiable action `S_Λ(z)`, and a polynomial vector field `F_a(z)`. Assume the integral and boundary terms exist, for example because the regulated action is confining. For continuum contact statements, take `F(x)=η(x)P(φ,∂φ,...,∂^rφ)` with a smooth compactly supported profile η. Integrating the total derivative gives, for any differentiable polynomial observable `X(z)`,

`0 = ⟨∂_aF_a · X + F_a ∂_aX − F_a X ∂_aS_Λ + J_aF_aX⟩_(J,Λ)`.

Summing over a and rearranging yields the exact identity

`⟨(F·∂S_Λ − div_Λ F) X⟩_(J,Λ) = ⟨J·F X + δ_F X⟩_(J,Λ)`,

where `div_Λ F=Σ_a∂_aF_a` and `δ_F X=Σ_aF_a∂_aX`. No continuum measure or formal infinite-dimensional Jacobian has been assumed. This equation is an identity in the finite regulator's coordinates; locality of the coordinate vector field in spacetime is an additional property, not a consequence of finite dimensionality.

If the exponent also contains finitely many composite sources `+Σ_i∫λ_i(x)P_i(x)d⁴x`, apply the same identity coefficientwise as a formal power series in the finitely many source parameters (or, alternatively, assume a domination condition that justifies differentiating under the integral) and divide by its finite-dimensional partition function. The result is

`⟨F·δS_Λ/δφ − div_ΛF⟩_(J,λ) = ⟨J·F + Σ_i∫d⁴x λ_i(x)δ_F P_i(x)⟩_(J,λ)`.

The sign of the last term reverses when the source is written in the action rather than with a plus sign in the exponent. Differentiating this identity with respect to J and λ gives the contact terms for arbitrary finite products of external fields and polynomial insertions.

A finite Fourier-mode regulator generally projects a local polynomial vector field. For a local differential polynomial `P`, the induced variation has the form

`δ_F φ_Λ(y)=∫d⁴x K_Λ(y−x)P(φ_Λ(x),∂φ_Λ(x),...,∂^rφ_Λ(x))`,

where `K_Λ` is the mode-projection kernel. This is generally a nonlocal smearing at finite Λ. The finite-mode divergence and contact terms are well-defined finite polynomials in the mode coordinates, but are not thereby local distributions in continuum coordinates. Locality requires a separate proof that the projection smearing disappears or has a local limit.

By contrast, on a finite local lattice with site fields `φ_a` and a site-local polynomial vector field `F_a`, the exact variation of `X=∏_k O_k(a_k)` is

`δ_F X = Σ_k O_1(a_1)...[Σ_(b∈stencil(a_k))F_b∂_(φ_b)O_k(a_k)]...O_n(a_n)`.

Here `stencil(a_k)` contains the sites on which `O_k(a_k)` actually depends; it reduces to `{a_k}` for an ultralocal observable. Each term is supported on this finite stencil together with the support of the site-local vector field. Finite differences in F or O enlarge support only by the corresponding finite stencils specified by the lattice action and observable. This is exact lattice locality, but the lattice regulator is not the proper-time forest regulator and this identity does not prove equivalence of their limits.

In the continuum formal notation, a local differential polynomial has functional derivative

`δP(x)/δφ(y)=Σ_α [∂P/∂(∂^αφ(x))] ∂_x^α δ(x−y)`.

These distributions have support at x=y. At an external operator insertion, the corresponding variation is concentrated at that insertion point; derivatives can be moved onto adjacent local factors or test functions by integration by parts. This identifies the contact support that a local regulator must reproduce. For a finite-mode regulator, the projection-kernel qualification above remains in force.

For the scalar action

`S[φ]=∫d⁴x [ (∂φ)²/2 + m²φ²/2 + gφ⁴/4! ]`,

the classical Euler derivative is `E(x)=−∂²φ(x)+m²φ(x)+gφ(x)³/3!`. The field-variation insertion `∫F(x)E(x)d⁴x` is a finite local polynomial after integration by parts. As a simple contact check in an unprojected finite-dimensional discretization or formal continuum notation, for `F=ηφ` the regulated divergence is the regulated value of `δ_Λ(0)∫η(x)d⁴x`; the identity relates `∫η(x)[φE−δ_Λ(0)]d⁴x` to `∫η(x)J(x)φ(x)d⁴x`. In a finite-mode regulator the vector field is projected, so the corresponding terms contain `P_Λ(ηφ)`; the unprojected formula is not its exact finite-cutoff identity. The divergent coefficient multiplies a local vacuum density only in the unprojected/local formulation, and its continuum locality requires the separate limit argument above.

## Regulator breaking and the first locality statement

Suppose the finite regulator changes the action to `S_Λ=S+S_reg,Λ`. The exact identity becomes

`⟨(F·δS/δφ − div_ΛF)X⟩ = ⟨J·F X + δ_FX − (F·δS_reg,Λ)X⟩`.

Thus the regulator-breaking insertion is explicit: `Δ_reg,Λ=F·δS_reg,Λ`, together with any local change in the regulated divergence convention. If `S_reg,Λ` is a finite local polynomial interaction (or if its field variation is otherwise independently shown to be local), then `Δ_reg,Λ` is a local polynomial insertion. Applying the complete-boundary Taylor forest to its graphs adds only the partial-diagonal counterterms proved local above. This establishes locality of those individual counterterms, but not by itself locality of the full renormalized field-variation breaking after quotient gluing. The latter conclusion additionally requires the common forest-map and quotient-gluing compatibility hypothesis stated next, together with uniform decorated-graph limits and a local limit for the regulator-breaking insertion in the same finite-dimensional operator space.

The finite-dimensional change-of-variables identity gives the regulated equality, but that fact alone does not prove that renormalizing its separate terms yields one common forest operation. The renormalized locality conclusion is therefore conditional on the following forest-compatibility hypothesis: after the identity is expanded at the chosen perturbative order, all terms (including the varied-action, divergence, external-contact, and regulator-breaking terms) can be represented with a common admissible forest prescription; the Taylor degrees and complete-boundary variables are compatible across the identity; and quotient gluing of every subgraph Taylor coefficient is the local insertion prescribed by that same forest operation. Under this hypothesis, plus the common integrable majorant below, the difference is a finite sum of local Taylor-contact terms and local marked insertions. The proof then uses locality of each Taylor coefficient only after this common-map and quotient-gluing compatibility has been established. This note does not prove that compatibility for a general field variation or regulator. In particular, locality of individual counterterms on partial diagonals, or linearity of a fixed Taylor map on a finite sum, is not by itself enough to show that the full renormalized breaking is a local insertion after quotient gluing. The conclusion is a conditional locality statement about a possible breaking, not its absence.

This implication does not apply automatically to a nonlocal cutoff term. A proper-time or momentum regulator can have a nonlocal position-space kernel, and `F·δS_reg,Λ` need not be local before the cutoff is removed. One must prove that its renormalized limit is local (or that its nonlocal part vanishes). The scalar B12 estimates established for fixed massive φ⁴ graphs and the single-coupling insertion do not by themselves provide this bound for every high-dimension composite insertion or every regulator variation.

## Conditional cutoff removal for insertions

For a finite set of insertion monomials and a fixed number of marked vertices, the finite-cutoff identities above pass to the cutoff-free limit under the following explicit hypotheses for every graph at the chosen perturbative order:

1. every marked subgraph uses the degree `ω_naive(γ)` and complete-boundary Taylor variables, including source momenta;
2. the forest operation is a finite, source-independent linear combination of those Taylor maps;
3. every marked graph, every differentiated Taylor coefficient, and every contact-counterterm graph has a common full-domain integrable Schwinger majorant, locally uniform in the external field and source momenta;
4. the regulator-breaking insertion `Δ_reg,Λ`, if present, has a local limit with uniformly bounded polynomial degree, and any finite-mode projection smearing in the field variation has a local limit or vanishes after renormalization;
5. the forest-compatibility and quotient-gluing hypothesis stated in the preceding section holds for the full change-of-variables identity, not merely for each graph term separately.

Under these hypotheses, the marked amplitude and its source/field derivatives converge uniformly on compact momentum sets, and the compatible common forest representation of the change-of-variables identity converges termwise. The finite-cutoff identities can then be paired with test functions, and dominated convergence carries each side to its limit. The finite Taylor polynomials remain supported on the same partial diagonals, so the limit of their coefficients is local. If the majorant grows at most polynomially in a source momentum q, Schwartz test profiles absorb that growth; this is the same global-q mechanism as in the single-insertion QAP note.

B12’s final all-graph theorem (proof companion SHA-256 cdeca89533685a833c6390754c8a4e9cd6f00c1af2a1e2c67b09e5ea1ff3acb6) explicitly permits arbitrary finite-degree polynomial local vertices, including marked insertion vertices. For a connected 1PI massive Euclidean scalar graph with the same complete-boundary, inside-first forest convention, positive edge masses and subtraction degree computed from the full numerator, the graphwise forest majorant therefore covers a fixed dimension-five insertion (and any other fixed finite polynomial degree); it does not require every canonical vertex deficit 4−n−d to be nonnegative. The proof uses auxiliary nonnegative integer labels and includes odd degrees. This transfer does not itself cover C61’s field species: application there still requires an explicit finite decomposition of the fixed-ξ propagators into the positive-mass scalar kernels and polynomial vertices, plus verification that the actual forest prescription matches B12. B12’s compact-momentum bound alone also does not provide global growth in an independent source momentum q; that separate estimate is derived conditionally in the local-source QAP work above. Hypothesis 4 is not proved for a general proper-time regulator or for gauge transformations. Consequently this note proves exact finite-dimensional field-variation identities, exact contact support for a local finite-lattice regulator, and the local form of forest counterterms for arbitrary finite polynomial insertions. A finite-mode cutoff has only a smeared contact identity until its projection remainder is controlled. Cutoff-free field-variation identities follow only under the listed graphwise bounds and locality conditions.

## C61 renormalizable insertion class: grading and explicit contacts

For the selected C61 gauge-fixed model, use its symmetric grading `d_sym=d_cohom+gh`: `[W]=[h]=[χ]=[c]=[c̄]=1` and `[b]=[K_W]=[K_Φ]=[K_Φ†]=[L]=2`. A ghost-number-one local breaking can therefore have symmetric dimension five; the monomial `c^a F^b_{μν}F^{b μν}` has dimension five and is within the class. It must not be discarded by using the cohomological dimension-four bound as if it were the symmetric dimension. This is a bookkeeping statement, not a proof that the C61 regulator produces such a breaking.

After eliminating the auxiliary `b` field, consider graph loops whose propagating boson, Goldstone and ghost lines each have large-momentum degree `−2`, as in the chapter's fixed `ξ=1` massive reduction. Let `E` be the external propagating field legs (each of symmetric dimension one), let external nonpropagating source legs have weights `w_j`, and let vertex v's polynomial operator have dimension `d_v^{poly}` including its field/source factors and all derivative factors, but excluding coupling and mass coefficients. Let `r_v` count all derivative factors at v, including any that may ultimately act only on external variables. Half-edge counting and `L=I−V+1` give the upper bound on the loop-momentum degree

`ω_loop ≤ 4 − E + Σ_v(n_v+r_v−4) = 4 − (E+Σ_j w_j) + Σ_v(d_v^{poly}−4)`,

where `n_v` counts only propagating field half-edges and each external source factor of weight `w_j` appears in `d_v^{poly}` but is not an internal propagator. The half-edge identity `Σ_v n_v=2I+E` and `L=I−V+1` give `4L−2I+Σ_vr_v=4−E+Σ_v(n_v+r_v−4)` directly; the second equality above then follows from `d_v^{poly}=n_v+r_v+Σ_{j at v}w_j`. Coupling and mass coefficients do not add loop-momentum powers; derivatives that land on external variables or cancel can make the actual degree smaller. For ordinary vertices of polynomial dimension at most four and one marked breaking monomial of symmetric dimension `d_Δ≤5`, it gives `ω_loop≤d_Δ−(E+Σ_j w_j)≤5−(E+Σ_jw_j)`. Hence the marked Taylor degree is bounded by the positive part of that integer, with no subtraction when the bound is negative. Several simultaneous marks add their separate `(d_i^{poly}−4)` terms. If `b` is retained, its mixed/contact propagators must be counted directly rather than treated as an ordinary `k^−2` line. This degree count supplies a finite Taylor order; it does not prove forest convergence or matching Taylor maps between related BRST graphs.

When a derivative in a marked monomial factors as an explicit momentum `p^a` in a *common independent complete-boundary coordinate system*, the degree shift is matched exactly by the jet identity

`(1−t^D)(p^a f)=p^a(1−t^(D−|a|))f`.

The full differentiated insertion has `|a|` more symmetric momentum degree than the reduced kernel f, and its Taylor order is correspondingly higher by `|a|`; after factoring p^a the reduced jet order is the one on the right. This is the precise derivative-contact cancellation available at the single-subgraph level. The premise that p is an independent boundary variable is essential; after shared-line or contracted-vertex constraints are imposed, the compatible jet maps must be derived through the actual gluing map rather than assumed from this formula.

The local contact algebra itself is explicit. For commuting bosonic fields and an even local variation `δ_F φ^A=F^A`, a polynomial jet `P(φ,∂φ,…,∂^Rφ)` varies as

`δ_F P(x)=Σ_(A,|α|≤R) [∂P/∂(∂^αφ^A)](x) ∂_x^α F^A(x)`.

For a product of homogeneous graded local operators, including ghost fields, use the BRST graded Leibniz sum instead:

`s[O_1(x_1)…O_n(x_n)] = Σ_k (−1)^(Σ_(j<k)|O_j|) O_1…(sO_k)…O_n`,

and the variation of each `O_k` is obtained by applying this graded product rule to its finite jet monomials, with `s(∂^αφ^A)=∂^α(sφ^A)` and the chosen left/right derivative convention. Thus every term is a local polynomial at an insertion point; functional differentiation against a field gives only delta distributions and finitely many derivatives of them. After smearing and integration by parts, these are contact terms on the corresponding coincidence diagonals. Their field degree, ghost number and derivative order are finite; at fixed perturbative order and for a fixed finite collection of external operators, the finite Taylor orders above add only finitely many further local jet monomials. This proves closure of the *algebraic candidate space* of local contacts at that fixed order. It does not show that the full renormalized BRST breaking lies in that space: that stronger conclusion still requires the common forest/quotient-gluing compatibility hypothesis and regulator-limit bounds above.

## Relation to Slavnov identities

In a gauge theory, the Slavnov–Taylor breaking is a particular combination of field variations, ghost/source insertions, and regulator terms. The results here establish the scalar ingredients needed to formulate its first locality step: finite insertions are explicit; field variations generate explicit contact terms; and complete-boundary Taylor counterterms have partial-diagonal support. To conclude that an actual Slavnov breaking is a local polynomial, one would still have to show that its regulated insertion is local or becomes local in the cutoff limit, establish the decorated graph bounds for all fields and sources, and control operator mixing. To prove that the breaking vanishes or is removable requires still more: nilpotency, the consistency condition, and anomaly/cohomology analysis. None is inferred from the scalar identity.
