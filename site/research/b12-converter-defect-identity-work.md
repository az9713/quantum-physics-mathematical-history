# Algebraic origin of converter defect exponents

Let G be a finite connected multigraph, F any finite family of connected edge-subgraphs, and define `L(s)=|s|−|V(s)|+1` for each s∈F. Let `β_e=α_e∏_(s∈F:e∈s)χ_s²` with α_e>0 and χ_s>0. For a spanning tree T and a spanning two-component forest R, define `d_s(H)=(|V(s)|−1)−|H∩s|`. Since H is acyclic, H∩s is an acyclic graph on V(s), so d_s(H) is a nonnegative integer. Then

`∏_(e∉H) β_e = [∏_(s∈F)χ_s^(2L(s))] [∏_(e∉H)α_e] [∏_(s∈F)χ_s^(2d_s(H))]`.

Indeed `|s\H|=|s|−|s∩H|=L(s)+d_s(H)` for each connected s; multiplication collects the powers. This identity applies separately to every spanning tree or two-forest, and does not require F to be laminar. Therefore, for the standard graph polynomials

`U_G(β)=Σ_T ∏_(e∉T)β_e`,

`V_G(p,β)=Σ_R |p(R)|² ∏_(e∉R)β_e`,

where p(R) is the net conserved external momentum entering either component of the spanning two-forest, division of both by the common monomial `∏_s χ_s^(2L(s))` yields precisely the corresponding α-polynomials with exponents `2d_s(T)` and `2d_s(R)`. The equality is first an identity for positive χ; its right side is polynomial and uniquely extends the normalized expressions to χ_s=0. For real Euclidean p, all V coefficients are nonnegative. The loop-bearing assumption is unnecessary for the algebra, although only such subgraphs are used in the subtraction forest.

This is a finite elementary graph-polynomial identity. It does **not** prove that the Taylor momentum converters in the regulated amplitude really induce β_e as above, that the loop Jacobian gives the required common normalization, that the standard U,V formulas survive those converters, or that a non-aligned forest sum can be regrouped. Those separate analytic/operator links remain indispensable. If those links are supplied, this identity verifies the exact χ exponents assumed in `b12-converter-taylor-gain-work.md` without importing them from the lecture as an unproved source assertion.

**Conditional chord-Jacobian cancellation.** Suppose F is a vertex-disjoint/nested forest, T is a simultaneous zero-defect spanning tree as constructed in `b12-laminar-zero-defect-work.md`, and a separately justified finite converter change of variables maps line momenta by `q_e=D_e q'_e`, where `D_e=∏_(s∋e)χ_s>0` and the primed line momenta satisfy ordinary conservation. Choose the L chord momenta `q_e` for e∉T as independent loop coordinates. For fixed external momenta the change to primed chord coordinates is diagonal, so in d=4 its absolute Jacobian is `∏_(e∉T)D_e^4`. Zero defect means `|s∩T|=|V(s)|−1`, hence `|s\T|=L(s)` and the Jacobian is `∏_s χ_s^(4L(s))`.

The standard Gaussian denominator for the primed graph with β_e=α_eD_e² is `U_G(β)^(−2)`. The algebraic factorization above gives `U_G(β)=U_norm(α,χ)∏_sχ_s^(2L(s))`. Multiplying by the chord Jacobian cancels the latter factor exactly: `∏χ_s^(4L(s)) U_G(β)^(−2)=U_norm(α,χ)^(−2)`. Likewise `V_G(p,β)/U_G(β)=V_norm(p,α,χ)/U_norm(α,χ)`. These equalities hold at positive χ, with endpoint extension requiring the established positive normalized determinant bound. This proves the cancellation **if** the converter constraints, chord measure and primed external flow are correctly derived; those hypotheses are not silently assumed to hold for an arbitrary choice of graph momenta or Taylor operators.
