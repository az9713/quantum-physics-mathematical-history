# C61 ξ=1 reduction to B12 massive scalar forests

## Claim and exact theorem interface

This note supplies the graphwise convergence bridge for the scalar-only broken SU(2) model in C61. The source manuscript remains held at SHA-256 `e639deb5c5254310ec349ae858ec523b04eebdaaccf6b1cf054f4301f95ff2a3`.

The exact target is B12's live forest-proof companion `book/bridges/b12-forest-proof.html`, SHA-256 `cdeca89533685a833c6390754c8a4e9cd6f00c1af2a1e2c67b09e5ea1ff3acb6`; its main bridge is `book/bridges/b12.html`, SHA-256 `146601d12d082f1e34a61c3a5cc7783238dc7329afcf661827d6d43ceeadc318`. B12's scalar graph theorem assumes finite connected 1PI graphs, strictly positive Euclidean scalar denominators, local polynomial momentum numerators, finitely many internal index components, and nonnegative integer oversubtraction labels Δ_v. It uses the **complete-independent-boundary**, inside-first fixed-original-α Taylor-kernel convention, a common linewise Schwinger lower cutoff δ, and its compatible forest sum. For each fixed graph and compact set of complete boundary momenta, the prescribed forest amplitude and every fixed finite number of its external derivatives have an absolutely integrable majorant uniform in δ, so the δ↓0 limit exists locally uniformly. The theorem's proofs and caveats are those of the exact B12 companion above; this note proves the gauge-model reduction to its class, not B12's forest theorem anew.

The result below is restricted to finite perturbative graphs of the selected C61 action at ξ=1, after Euclidean continuation, with g, λ, v>0 and a finite number of external source or b insertions. It establishes convergence for the B12 subtraction prescription. It does not prove QAP, loop Slavnov–Taylor identities, ghost-number-zero stability, anomaly cancellation, equivalence with another subtraction convention, physical-threshold continuation, convergence of the perturbation series, or nonperturbative existence.

## 1. ξ=1 quadratic theory and positive masses

C61 uses η=(+---), D_μ=∂_μ−igW_μ^aT^a, M=gv/2, and m_h²=2λv². Its real fields are h and χ^a, a=1,2,3. The bilinear mixing from |DΦ|² is −M W_μ^a∂^μχ^a; integrating by parts gives +Mχ^a∂·W^a. At ξ=1 the linear gauge condition is F^a=∂·W^a+Mχ^a, and −F²/2 contributes −Mχ^a∂·W^a, cancelling that mixing. No W–χ off-diagonal propagator remains.

The quadratic inverse kernels in the convention of C61 equations (61.8)–(61.12) give

\[
D_{W,μν}^{ab}(k)=\frac{-iδ^{ab}η_{μν}}{k²-M²+i0},\qquad
D_χ^{ab}(k)=\frac{iδ^{ab}}{k²-M²+i0},\qquad
D_h(k)=\frac{i}{k²-m_h²+i0}.
\]

From the Faddeev–Popov quadratic operator \(□+M²\), the ghost contraction is \(D_{c\bar c}^{ab}(k)=iδ^{ab}/(k²-M²+i0)\), with its Grassmann ordering kept separately. The minus metric numerator of the covariant vector propagator is a constant tensor, not an additional momentum denominator. Wick rotation therefore gives, up to fixed finite signs and powers of i,

    W, χ, c, c̄: 1/(q_E²+M²);     h: 1/(q_E²+m_h²).

Because g, λ, v>0, M>0 and m_h>0. Every propagating species has a strictly positive mass, with m_min=min(M,m_h)>0. The model contains no U(1) factor or massless gauge field. The positive-mass bound supplies B12's large-Schwinger-parameter decay. The restriction ξ=1 is essential to this simple reduction: it makes the vector numerator η_{μν} and removes the longitudinal double-pole factor; no general-ξ reduction is claimed here.

## 2. Expansion of the action fixes local numerator degrees

Write F_{μν}^a=∂_μW_ν^a−∂_νW_μ^a. Expanding the C61 Yang–Mills term gives

\[
-\frac14W_{μν}^aW^{aμν}
=-\frac14F_{μν}^aF^{aμν}
-\frac g2 ε^{abc}F_{μν}^aW^{bμ}W^{cν}
-\frac{g²}{4}ε^{abc}ε^{ade}W_μ^bW_ν^cW^{dμ}W^{eν}.
\]

The cubic vector vertex has valence n=3 and homogeneous momentum degree d=1; the quartic vector vertex has n=4,d=0. Both have ordinary deficit δ_v=4−n−d=0.

For the scalar kinetic term, direct multiplication gives

\[
(D_μΦ)^†D^μΦ
=∂_μΦ^†∂^μΦ
+igW_μ^a[(∂^μΦ^†)T^aΦ−Φ^†T^a∂^μΦ]
+g²W_μ^aW^{bμ}Φ^†T^aT^bΦ.
\]

After substituting the C61 shifted doublet, the middle term is a finite sum of cubic Wφ∂φ vertices (d=1,n=3), plus the displayed bilinear W–χ mixing. The last term produces the W mass, cubic WWh terms proportional to g²v (d=0,n=3), and quartic WWφφ terms (d=0,n=4), where φ∈{h,χ¹,χ²,χ³}. No nonlocal form factor is introduced. The gauge-fixing square at ξ=1 is purely quadratic because F=∂·W+Mχ is linear.

The shifted potential is exactly

    V=λv²h²+λv h(h²+χ^aχ^a)+(λ/4)(h²+χ^aχ^a)².

The quadratic term is included in m_h. Cubic scalar vertices h³ and hχχ have n=3,d=0 and δ_v=1; quartic scalar vertices have n=4,d=0 and δ_v=0. The vacuum choice removes the classical h tadpole; if a local tadpole counterterm is separately inserted, it has n=1,d=0 and positive deficit 3. Thus every source-free classical interaction is a local polynomial vertex with d_v∈{0,1} and δ_v≥0. Mass terms are kept in the positive denominators; if instead expanded as two-point insertions, they have d=0,n=2 and improve the UV degree by two per insertion.

## 3. Ghost operator, degree and signs

C61 defines \((D_μc)^a=∂_μc^a+gε^{abc}W_μ^bc^c\) and \((sχ)^a=Mc^a+(g/2)hc^a+(g/2)ε^{abc}χ^bc^c\). Inserting these into the actual Faddeev–Popov operator at ξ=1 gives

\[
(\mathscr M_{FP}c)^a
=□c^a+M²c^a
+gε^{abc}\partial_μ(W^{bμ}c^c)
+\frac{gM}{2}h c^a
+\frac{gM}{2}ε^{abc}χ^bc^c,
\qquad
\mathcal L_{gh}=-\bar c^a(\mathscr M_{FP}c)^a.
\]

The free ghost pair has mass M and denominator \((q_E²+M²)^{-1}\). Integrating its derivative interaction by parts gives \(+g(∂_μ\bar c^a)ε^{abc}W^{bμ}c^c\); before integration by parts it is \(-g\bar c^aε^{abc}∂_μ(W^{bμ}c^c)\). This cubic vertex has d=1,n=3. The \(\bar c h c\) and \(\bar cχ c\) interactions have d=0,n=3 and coefficients proportional to gM, hence one unit of positive canonical deficit. These are the only ghost interactions in the classical action.

For a fixed Wick contraction, every closed ghost circuit contributes its usual factor −1, and reordering external or internal Grassmann variables contributes a finite permutation sign. Color factors are products of finite SU(2) tensors δ^{ab} and ε^{abc}; Lorentz contractions are products of η_{μν}; vertex factors carry only finite powers of g, λ, v, M and i. None changes the denominator or creates momentum growth beyond the stated d_v. No positivity argument is applied to the signed sum: convergence is proved for each component first, then the finite signed sum is taken.

## 4. Nakanishi–Lautrup b elimination and contacts

The gauge-fixing fermion in C61 gives, before b is eliminated,

\[
s\Psi=\int d^4x\left[b^aF^a+\frac12b^ab^a-\bar c^a sF^a\right],\qquad
F^a=\partial\!·W^a+M\chi^a.
\]

At ξ=1, complete the square pointwise:

    b·F + b²/2 = (b+F)²/2 − F²/2.

The Gaussian \(\mathcal D b\) integral is a field-independent normalization times the effective gauge-fixing weight \(\exp[-i\int F²/2]\). Thus b is not a propagating internal line. Keeping its formal momentum-independent contraction as an edge would not meet B12's positive scalar denominator hypothesis; it must be integrated out or eliminated by the following exact identity.

For Minkowski weight \(e^{iS}\) and any time-ordered b-free insertion O,

    ⟨T (b^a(x)+F^a(x)) O⟩ = i ⟨T δO/δb^a(x)⟩.

This follows by functional integration by parts in b using δS/δb=F+b. For m b insertions and a b-free O₀, iterating the identity yields the finite partial-matching formula

\[
\left\langle T\prod_{r=1}^{m}b_r O_0\right\rangle
=\sum_{P\in\mathfrak P_m}i^{|P|}
\prod_{(r,s)\in P}δ^{a_ra_s}δ^{(4)}(x_r-x_s)
(-1)^{m-2|P|}
\left\langle T\prod_{r\notin\operatorname{supp}P}F_r,O_0\right\rangle,
\]

where \(b_r=b^{a_r}(x_r)\), \(F_r=F^{a_r}(x_r)\), and \(\mathfrak P_m\) is the set of partial pairings of the m insertion labels. For m=1 this gives b→−F; for m=2 it gives FF plus the contact \(iδ^{ab}δ^{(4)}(x-y)\). If O has b dependence, the functional derivative on the right acts on every b factor, producing exactly these contacts. Derivatives of b-insertions are handled by differentiating the identity.

Each unmatched b is replaced by \(F=∂·W+Mχ\): a local insertion with at most one momentum factor or a mass coefficient. Each paired b contraction yields a spacetime delta, which becomes a degree-zero polynomial/contact in momentum space and identifies the contact insertion's boundary momenta; it supplies no loop denominator. There are finitely many partial pairings for fixed m. Every term therefore reduces to a finite sum of the same positive-mass graphs with local polynomial insertions, or to a graph with vertices collapsed by a local contact. The BRST source-free term \(b^aδ/δ\bar c^a\) is treated the same way. No b pole or massless denominator survives.

## 5. Sources and the external power count

For explicit canonical accounting assign

    [W]=[h]=[χ]=[c]=[c̄]=1,   [b]=2,
    [K_W]=[K_Φ]=[K_Φ†]=[L]=2.

Ghost numbers are gh(c)=1, gh(c̄)=−1, gh(b)=0, gh(K_W,K_Φ,K_Φ†)=−1, and gh(L)=−2. K sources are odd and L is even, as in C61's source-left convention. They have no propagators; for fixed source derivatives they are boundary insertions/polynomial coefficients. Their Grassmann ordering changes only finite signs. Every source monomial in \(K_WsW+K_ΦsΦ+K_{Φ†}sΦ†+Lsc\) is local: K_W∂c has one dynamical leg and d=1; K_WWc has two dynamical legs and d=0; K_Φ c v has one dynamical leg and d=0 with coefficient gv; K_Φ c h and K_Φ cχ have two dynamical legs and d=0; Lcc has two dynamical legs and d=0. The conjugate scalar source is analogous. Each is a polynomial local vertex, including its fixed source factor.

Let E_dyn count external/cut dynamical half-edges and E_src count fixed external source insertions. At vertex v let n_dyn,v and n_src,v be its corresponding half-edge counts, and let d_v be the homogeneous degree in dynamical and source boundary momenta of its polynomial vertex factor. Define the dimension deficit

    δ̂_v = 4 − n_dyn,v − 2 n_src,v − d_v.

For an interaction monomial of canonical dimension at most four, δ̂_v is nonnegative once any dimensionful coefficient such as gv or λv is counted as a positive mass dimension. If I is the number of internal propagators, V the number of vertices, and L=I−V+1, then Σ_v n_dyn,v=2I+E_dyn and Σ_v n_src,v=E_src. Direct substitution, without counting a nondynamical source as an internal line, gives

\[
\omega(G)=4L-2I+\sum_v d_v
=4-E_{dyn}-2E_{src}-\sum_v\widehat\delta_v.
\]

This is the canonical source-aware form of superficial power counting. It says which Taylor degree is allowed when local source insertions are present; it does not promote a source to a propagating particle. In applying B12, hold each source monomial and its boundary momenta fixed. Its momentum dependence is part of the local polynomial vertex, and all source/dynamical boundary momenta are included among B12's complete external arguments. B12's Δ_v remains exactly its nonnegative integer oversubtraction label; it is not used to imitate a source dimension. For the uncontracted C61 action all Δ_v=0. After a B12 forest contraction, if the inserted Taylor coefficient has degree d≤ω'(s), its quotient label is Δ'_{v_s}=ω'(s)−d≥0, exactly as in the B12 contraction lemma. This bookkeeping and the source canonical deficit are distinct.

This source count applies to any fixed finite number of source insertions. If an all-orders QAP/stability theorem were to generate further allowed source-dependent local counterterms, each fixed monomial of canonical dimension ≤4 would again be a polynomial vertex of this class. The existence and allowed classification of those counterterms is still assumption (v) in C61, not proved by this reduction.

## 6. Componentwise scalar-graph reduction

Fix one finite 1PI graph at fixed loop order, with any fixed finite source insertions. Expand each internal propagator numerator, Lorentz contraction, color contraction, vertex tensor and ghost permutation into components. The internal species labels are among h, W^a_μ, χ^a, c^a and c̄^a. Color has three adjoint values and a Lorentz index has four values, so the sum over index assignments is finite for this fixed graph. For each assignment α, the Euclidean integrand has the form

\[
I_G(p)=\sum_{\alpha\in\mathcal I_G}\sigma_\alpha C_\alpha
\int\prod_{r=1}^{L}d^4q_r\,
\frac{\prod_{v\in V(G)}P_{v,\alpha}(q,p)}
{\prod_{e\in E_{int}(G)}(q_e^2+m_e^2)},
\qquad m_e\in\{M,m_h\},
\]

where each \(P_{v,\alpha}\) is a local homogeneous or finite-sum polynomial of degree \(d_v\), \(C_\alpha\) is a finite coupling/color/Lorentz coefficient, and \(\sigma_\alpha\) contains the ghost-loop and Grassmann-ordering signs. Tensor contraction does not join numerator factors across an edge in a way that creates a nonlocal numerator: with fixed indices every metric and structure constant is a numerical coefficient, and each derivative still belongs to the vertex where it came from. Thus each component is precisely a scalar denominator graph with local polynomial momentum vertices and finite nonnegative integer oversubtraction labels—the B12 graph class. Summing over the finite index set cannot spoil a uniform convergence bound; take the finite sum of the componentwise majorants.

Apply B12's theorem separately to each component using its complete-independent-boundary, inside-first fixed-original-α Taylor kernels, compatible forest family, and common linewise cutoff δ. The original C61 vertex degrees are d=0 or 1; a Taylor counterterm is another local polynomial vertex with finite degree and the quotient Δ' assigned above. All subgraph denominators remain among the positive masses M and m_h. The B12 majorant therefore gives absolute convergence as δ↓0 and local uniformity in the full Euclidean external/source-momentum compact set, together with every fixed finite number of external derivatives. Because the component sum is finite, the same follows for the original Lorentz/color/ghost graph, including all ghost signs. Finite connected non-1PI diagrams are assembled from finitely many such 1PI kernels and massive bridge propagators at each fixed perturbative order; this statement is graphwise, not a bound on the infinite perturbation series.

## 7. What this bridge establishes—and does not

The actual ξ=1 C61 action reduces to B12's positive-mass, polynomial-numerator scalar graph class after (i) the bilinear Goldstone/vector mixing is canceled, (ii) auxiliary b is integrated out and its exact local contacts are accounted for, and (iii) finite Lorentz, color, species, source, and Grassmann components are expanded. The canonical source-weight formula above supplies the required external/source Taylor degree. Under the exact B12 prescription and its theorem hypotheses, every finite selected-model graph receives the stated δ-uniform convergence and external-derivative bounds.

No step here proves the Quantum Action Principle, regulator invariance of the measure, BRST/Slavnov–Taylor identity at loop level, model-specific H¹ anomaly triviality, H⁰ counterterm stability, equivalence to an alternate forest or momentum-subtraction convention, the general-ξ or massless limit, physical-cut analytic continuation, perturbative-series convergence, or a nonperturbative interacting theory. Those are separate obligations in C61's current state ledger; this convergence reduction does not discharge them.
