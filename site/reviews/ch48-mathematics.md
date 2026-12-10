# Independent mathematics review: C48

Reviewed manuscript: `book/chapters/ch48.html`, SHA-256 `A10746BEB2B3BC087AFF6C506AF1D84500E4E2CEF812B068E6A910D84F51A8B6` (the frozen version assigned for review). I reviewed all displayed derivations, the conditional uniqueness proof, three worked solutions, the figure construction and rendered figure. This is an independent mathematical check, not formal verification. No material mathematical defect was found in this frozen manuscript.

## Independent derivation checks

### Gauge transformation and curvature

For (D_mu=partial_mu-igA_mu) and (psi'=Upsi), expand (D'_mu(Upsi)=U D_mupsi). The coefficients of (partial_mupsi) cancel and give (A'_mu=UA_mu U^{-1}-(i/g)(partial_mu U)U^{-1}), matching (48.1). The derivative term is Hermitian and traceless because ((partial U)U^{-1}) is anti-Hermitian with trace (partiallogdet U=0). Linearizing (U=1+igalpha) yields (delta A_mu=partial_mualpha+gA_mu\timesalpha). The component adjoint derivative and Abelian restriction in §48.1 have the stated signs.

Expanding ([D_mu,D_
u]) yields (-ig(partial_mu A_
u-partial_
u A_mu-ig[A_mu,A_
u])). The component cross term has coefficient (+g), and covariance follows from (D'_mu=UD_mu U^{-1}). Applying the operator Jacobi identity gives the stated Bianchi identity. With (A_1=aT^1,A_2=bT^2), the result is (F_{12}=gabT^3) and (2\operatorname{tr}F_{12}^2=g^2a^2b^2), as displayed.

### Transport, loop expansion, and figure

The path ODE coefficient is anti-Hermitian and traceless, so transport stays in (SU(2)). Differentiating (U(y)W U(x)^{-1}) verifies its endpoint transformation. In the rectangular product, later segments multiply on the left; the mixed coefficient is (Y_mu-X_
u+YX-XY=igF_{mu
u}). The collapsed-loop identities (W(h,0)=W(0,k)=I) remove pure one-side terms. The compact-neighborhood (C^2) assumptions support a locally Lipschitz mixed derivative and hence the stated (O(|hk|(|h|+|k|))) control. The parameter-uniformity is properly local and finite; no exact finite-area flux law is claimed.

For constant (A_1=T^1,A_2=T^2), with (g=1), the ordered transport is (V_2^{-1}V_1^{-1}V_2V_1), where (V_j=\cos(s/2)I+i\sin(s/2)\sigma^j). Direct Pauli multiplication gives (\frac12\operatorname{tr}W=1-2\sin^4(s/2)=1-s^4/8+O(s^6)). I independently evaluated the 2×2 matrix products in complex128 at (s=.05,.1,.2,.5,1,2); maximum discrepancy from the closed form was (1.77\times10^{-16}). The saved script/output are `book/research/math-ch48-luna-checks.py` and `.json`. The figure generator uses the same analytic expressions, correct dimensionless sampling, and no data pretending to be experimental. I inspected its rendered PNG and the embedded print figure.

### Action, Noether identity, and matter

Varying (S=-\frac12\int\operatorname{tr}F_{mu\nu}F^{\mu\nu}) gives δF=D_μδA_ν-D_νδA_μ; antisymmetry and covariant integration by parts give (D_μ F^{\mu\nu}=0) with the stated sign. With source convention δS_m=-\int JδA, the equation is (D_μ F^{\mu\nu}=J^\nu). Applying (D_ν) reduces to one half of the contracted commutator; each summand is a commutator of a matrix (F_{μν}) with a scalar multiple of itself, hence vanishes in the stated diagonal metric. This supports covariant current consistency. Direct variation of the stated complex-doublet model gives the displayed real current and (D_μ D^μ\phi+m^2\phi=0); the current divergence vanishes using that equation and its adjoint.

### Hamiltonian and constraints

The definitions give (E_i=\dot A_i-D_iA_0), (\pi_i=E_i), and primary constraint π₀=0. Legendre transformation and the spatial integration by parts produce (H=\int[\frac12(E^2+B^2)-A_0G]) and (G=D_iE_i). For the smeared generator (G[\alpha]=-\int E_i\cdot D_i\alpha), direct canonical brackets yield {A,G[α]}=−Dα, {E,G[α]}=gα\times E, and {G[α],G[β]}=gG[α\timesβ]; the text correctly says the generated gauge parameter is −α. Compactly supported smearings exclude surface charges as stated. Temporal-gauge fixing has the correct ODE sign ∂₀U=−igUA₀.

The torus uniqueness proof is conditional on two already-existing (C^2) constrained solutions. In temporal gauge their difference obeys ẋa=e, ẋe=Δa-∇div(a)+N and div(e)=M, with the stated bounds from bounded background fields and first derivatives. The periodic identity (\|\nabla a\|_2^2=\|\operatorname{curl}a\|_2^2+\|\operatorname{div}a\|_2^2) is valid componentwise. In the derivative of (Q=\|a\|^2+\|e\|^2+\|b\|^2+\|d\|^2), the Laplacian/longitudinal principal term cancels against the curl evolution by periodic integration by parts; the (N,M) terms are bounded by (CQ). Grönwall with (Q(0)=0) proves equality. The statement does not overclaim existence, weak-solution uniqueness, or global gauge fixing.

### Exercises

1. Pure-gauge solution follows from (F'=UFU^{-1}); its topological caveat is appropriate.
2. Applying (D_ν) to the sourced equation gives (D_ν J^\nu=0); the solution's sign and diagonal-metric explanation are correct.
3. For (g=a=b=1), (F_{12}=T^3) and (2\operatorname{tr}[(T^3)^2]=1).

## Presentation checks actually performed

On the frozen HTML I independently loaded Chromium at 1440 and 390 CSS pixels, waited for MathJax, and checked formula errors, failed images, page errors, internal fragments, and document widths. Both widths matched the viewport; 232 MathJax containers rendered, with zero `mjx-merror`, missing local image, broken internal anchor, failed request, or page error. The actual generated A4 PDF had eight pages; the inspected contact sheet retained the figure, formulas, proof and all three worked solutions. The rendered plot's axes, range, legend and caption agree with the code and formula. These are checks of this frozen HTML only; later edits require a new render check.

## Scope and limitations

I did not prove a general nonlinear Yang–Mills PDE existence theorem, quantization, renormalizability, confinement, or the Clay mass-gap statement; the chapter explicitly leaves them open. The gauge-fixed perturbative paragraph in §48.6 is a modern orientation paragraph and has no dedicated citation in the chapter; consider adding a standard primary/scholarly source if the book's local citation policy requires one for every such claim. This is a citation-completeness note, not a mathematical error in a theorem claimed here.

**Verdict for frozen hash only:** no required mathematics repair identified. Figure and explicit-solution calculations independently agree. Review remains bounded to the checks above.
