# C52 independent mathematics review

**Reviewed snapshot:** book/chapters/ch52.html, SHA-256 7515FD61A4DA3A4A7F95890AAEEB2BEA40B65D542BA75E9738966361F0263D01.

**Scope:** §§52.1–52.8, equations (52.1)–(52.16), the scalar and two-flavor extensions, all three worked solutions, the plotted gap curves, and the stated finite-volume/large-N limitations. I read the C52 ledger, restart checkpoint, author brief, and verification protocol. I did not edit the author HTML or shared book files.

## Verdict

Within the model, regulator, and approximation stated in the chapter, I found no unresolved material mathematical error after the author clarified the scalar-loop sign. The central factor, sign, cutoff, and limiting claims checked below are consistent. The calculation is correctly bounded as mean-field/large-N or ladder output rather than an exact finite-N or continuum-QFT result.

One precision defect was found and repaired during review: the former phrase “changes ... by 8M²” did not state the direction of the scalar-loop change. The corrected text now says the scalar numerator is the pseudoscalar numerator minus 8M², equivalently that the scalar inverse response gains the positive 8M² bubble term. The author's successor matches that algebra.

## Independent derivations and checks

### Reduced BCS model and gap

Writing B = ⟨B⟩ + δB, dropping the δB†δB term, and using Δ = g⟨B⟩/V gives the two linear pairing terms and the constant V|Δ|²/g in (52.2). For a fixed k, the even-sector matrix is

[[0, -Δ], [-Δ, 2ξₖ]],

whose characteristic equation is E² − 2ξₖE − Δ² = 0; its eigenvalues are ξₖ ± sqrt(ξₖ² + Δ²). The lower state has uₖ²=(1+ξₖ/Eₖ)/2, vₖ²=(1−ξₖ/Eₖ)/2, and uₖvₖ=Δ/(2Eₖ). The two odd states have energy ξₖ, so for Δ>0 the lower even eigenstate is the block ground state. Because K is inversion symmetric, the k and −k blocks pair disjoint spin-momentum modes; the displayed sum does not double count a single block.

From the block ground energies, Ω/V is the stated quadratic mean-field functional (52.3). Differentiating gives

Ω′ = 2Δ[1/g − (1/V) Σₖ 1/(2Eₖ)].

The bracket's second term decreases strictly and continuously from V⁻¹Σₖ(2|ξₖ|)⁻¹ to zero; if any ξₖ=0 its limit is +∞. Hence a positive root exists iff 1/g is strictly below that limit, and it is unique. Differentiating once more at the root gives V⁻¹Σₖ Δ²/Eₖ³>0, only a radial local-minimum statement for the variational functional. The equation 1/g=ν asinh(ω/Δ) and the stated 2ωe⁻¹⁄⁽ᵍⁿᵘ⁾[1+O(e⁻²⁄⁽ᵍⁿᵘ⁾)] follow by direct integration and expansion of 1/sinh x; no finite-order Taylor series about g=0+ captures that exponential.

### Charge Ward identity

Direct matrix multiplication with the chapter's convention gives

(iω′−ξ′τ₃+Δτ₁)τ₃ − τ₃(iω−ξτ₃+Δτ₁)
= iΩτ₃ − (ξ′−ξ)I − 2iΔτ₂.

The commutator [τ₁,τ₃] fixes the negative sign of the last term. At zero spatial transfer and Ω≠0, multiplying Γ₀=τ₃−2Δτ₂/Ω by iΩ reproduces it. The chapter does not infer a transverse response or a Coulomb-coupled spectrum from this identity.

### Finite-cutoff NJL analogue

The scalar and pseudoscalar bilinears rotate by angle 2α, so their squared sum is invariant under the declared global axial rotation. Completing the auxiliary-field square produces the positive four-fermion term with the stated formal Gaussian prescription. In the defined finite-regulator functional,

v′(ρ)=ρ[λ⁻¹ − (2/V)Σ|p|<Λ 1/sqrt(p²+ρ²)],
v″(M)=(2/V)Σ|p|<Λ M²/(p²+M²)^(3/2)>0.

The spatial antiperiodic boundary condition removes p=0, so the finite sum at M=0 is finite. In the continuum, radial integration gives the bracket in (52.11) with prefactor 1/(2π²); its M↓0 limit is Λ²/(2π²), hence λc=2π²/Λ². Strict monotonicity for M>0 and decay to zero yield exactly one nonzero radial solution iff λ>λc. These statements keep the sharp three-momentum cutoff and are not attributed to the original paper's invariant cutoff.

### Pseudoscalar loop, axial relation, and scalar threshold

For A=p₄²+E² and B=(p₄+Ω)²+E², the numerator bracket obeys 2[p₄(p₄+Ω)+E²]=A+B−Ω². Thus the loop numerator 4[…] = 2(A+B−Ω²). Using the two one-propagator integrals 1/(2E) and

∫dp₄/(2π) 1/(AB) = 1/[E(Ω²+4E²)]

gives 8E/(Ω²+4E²)=2/E−2Ω²/[E(Ω²+4E²)], exactly (52.14). The Feynman-parameter evaluation of the two-propagator integral is valid because the spatial cutoff does not truncate p₄; translating that integration variable is permitted. The saddle gap equation cancels the constant term, leaving a positive Ω² coefficient (2V)⁻¹Σ Eₚ⁻³ and a simple zero of the inverse response at zero frequency in this approximation. Analytic continuation below the two-particle threshold is stated conditionally; the chapter does not claim a Lorentz-invariant dispersion from a frequency-only result.

With scalar vertices, the trace changes the numerator from 4[p₄(p₄+Ω)+Eₚ²] to 4[p₄(p₄+Ω)+p²−M²], a decrease of 8M². Since the inverse kernel is the coupling term minus the loop, the inverse scalar response gains the positive bubble. Combining it with (52.14) yields the displayed 2(Ω²+4M²)/(V Eₚ(Ω²+4Eₚ²)) sum. Its formal continued zero is at 2M, at threshold; no isolated stable scalar follows. The repaired sentence now states this sign unambiguously.

For two equal flavors the scalar determinant and each diagonal τⱼ pseudoscalar trace gain a factor of two. The gap equation becomes 1/λ=(4/V)ΣE⁻¹, and each of three pseudoscalar kernels at zero frequency has the same constant term, so all three vanish at the saddle. The reported λc=π²/Λ² follows with this explicitly defined coupling convention. I find no missing factor of three in an individual pion kernel.

### Symmetry, approximation, and exercises

For a U(1)-invariant finite-volume density matrix, cyclicity and e^(iθN) B e^(−iθN)=e^(−2iθ)B imply ⟨B⟩=0 for every θ. The source-first thermodynamic limit is described as a construction whose existence is not assumed. The chapter distinguishes this global symmetry from local gauge redundancy and disclaims uniform 1/N control, an exact finite-N order parameter, and a continuum construction.

All three worked solutions were independently checked: the one-level eigenpair is correct; λ=λc/2 cannot have positive M because the right-hand side of (52.11) is always below 1/λc for M>0; the zero-transfer phase-vertex substitution yields precisely the Ward identity for Ω≠0.

## Numerical and rendered evidence

I wrote an independent deterministic quadrature/solver at book/research/math-ch52-luna-independent-math.py; its transcript is math-ch52-luna-independent-math.txt. Three different (E,Ω) quadratures match 8E/(Ω²+4E²) within 4.5×10⁻¹⁶; three scalar-minus-pseudoscalar bubble checks match 8M²/[E(Ω²+4E²)] within 1.2×10⁻¹⁶; three radial cutoff integrals match the closed form within 1.4×10⁻¹⁷. Independent roots reproduce the plotted BCS ratios at gν=0.2,0.5,1 and the NJL mass ratios at λ/λc=1.1,2,3, with residuals below 5.6×10⁻¹⁶. The author's separate bubble and scalar-check scripts also execute and agree with their stated values; numerical checks support, but do not prove, the identities.

Chromium/Playwright against this exact HTML hash completed at 1440 and 390 px: each viewport has 163 MathJax containers, zero merror, zero unprocessed delimiters, zero page/console errors, zero failed decoded images, and document widths 1440/390. At 390 px the 680-pixel figure sits in a 354-pixel overflow-x:auto figure wrapper; the page itself does not overflow. Thirteen local anchors and file targets all resolve. The quantitative SVG was inspected: both curves, labels, scales, and figure caption match the stated models; at mobile the second panel is reachable by horizontal scroll, and the print stylesheet restores the full two-panel figure. The generated A4 PDF has nine pages; visual pages 1, 2, 4, 6, 8, 9 and extracted full text were checked. All three problem solutions appear in the print output.

## Boundaries

This review establishes only the displayed results under their stated finite models and approximations. I did not prove existence of an interacting continuum theory, a uniform large-N error estimate, a general Goldstone theorem, or exact finite-system symmetry breaking. The historical record and primary-page access limitations are separately documented in ch52-history.md.
