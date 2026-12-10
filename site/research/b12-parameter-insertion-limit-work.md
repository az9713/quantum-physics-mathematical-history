# A conditional parameter-insertion limit (working proof)

Let J=[a,b] be a compact real parameter interval and let `F_Λ(g,p)` be a finite-cutoff graph integrand or amplitude together with a fixed finite forest set and a parameter-independent linear forest operator `R_G`, including specified inside-out Taylor maps in external momenta at g-independent subtraction points. Assume every forest term and its g derivative is integrable and all indicated derivatives commute with the fixed Taylor maps. Then, as a finite algebraic identity,

`∂_g R_G F_Λ = R_G ∂_g F_Λ`.

For an ordinary regulated path integral with `S_g=S_0+gV`, the finite-dimensional result in `b12-finite-qap-prototype-work.md` identifies ∂g before normalization with one insertion of −V. In a fixed graph, differentiating a product of propagator/vertex factors gives the corresponding finite sum of marked factors; the forest action on those marked terms must be kept, including differentiated counterterms. It is not legitimate simply to drop forest terms involving the insertion or to assume the insertion has the same degree without checking its assigned subtraction rule.

Suppose the scalar-valued renormalized amplitudes `f_Λ(g)=R_G F_Λ(g,p)` are C¹ on J, `f_Λ(g0)→f0` for one g0∈J, and `f'_Λ→h` uniformly on J as Λ→∞. Then the fundamental theorem of calculus gives `f_Λ(g)=f_Λ(g0)+integral_(g0)^g f'_Λ(s) ds`, so f_Λ converges uniformly to `f(g)=f0+integral h(s)ds`, with f'=h. Hence, under these actual uniform-limit hypotheses, the derivative of the limit equals the limit of the renormalized marked insertion. The same proof works in a Banach norm; distribution-valued amplitudes require specifying a topology and uniformity in test-function seminorms before using it.

This is a conditional exchange theorem, not a proof that BPHZ forest subtractions produce the uniform bounds for arbitrary graphs, that insertion counterterms are local in all variables, that a continuum QAP holds, or that a BRST anomaly vanishes. Those statements need additional graph estimates, source and composite-operator normalization, contact-term control and symmetry analysis.
