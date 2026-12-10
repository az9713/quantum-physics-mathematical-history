# C68 independent mathematics review

## Verdict and boundary

**Bounded mathematical PASS at the exact chapter hash `975A65F8014C986F87BA54679C060065D197DE987245DDA4A0D772693EC576F0`.** The finite pairing model, its continuum integral, the stated BCS mean-field gap, the SU(3) color eigenvalues, the restricted CFL singular-value calculation, and the boundary-value calculation following from Son’s assumed leading-log kernel are correct under the hypotheses written in the chapter. The review does not certify the microscopic reduction of QCD to that kernel, a controlled error estimate for it, the full Eliashberg calculation, an exact many-body phase, or a neutron-star prediction. Those gates remain open in the manuscript and ledger.

## Independent derivations

### §68.2 finite Cooper problem and continuum limit

On the finite shell, the Hamiltonian is (H=D-G\mathbf1\mathbf1^T), with (D_{kk'}=2\xi_k\delta_{kk'}). For a negative eigenvalue (E), the component equation is

\[
(2\xi_k-E)a_k=G S,\qquad S=\sum_k a_k.
\]

If (S=0), positivity of every denominator forces all (a_k=0), so a nonzero eigenvector has (S\ne0), and summing gives (68.1). The function

\[
f(E)=G\sum_k(2\xi_k-E)^{-1}
\]

is continuous and strictly increasing on ((-∞,0]), tends to zero at the left endpoint, and has value (G\sum_k(2\xi_k)^{-1}) at zero. Thus a strictly negative root exists exactly when that endpoint exceeds one; it is unique. At equality the eigenvalue is zero, not negative. This confirms the text’s finite-size caveat.

With the specified constant density and (E=-E_B), integrating gives

\[
\int_0^\omega\frac{d\xi}{2\xi+E_B}=\frac12\ln\frac{2\omega+E_B}{E_B}.
\]

Solving (1=\lambda/2\ln((2\omega+E_B)/E_B)) yields (68.2), and expansion at small positive λ gives (E_B\sim2\omega e^{-2/\lambda}). No many-body conclusion is inferred from this rank-one model.

### §68.3 self-consistent BCS quadratic model

The eigenvalues of the displayed (2\times2) matrix are ξ±√(ξ²+Δ²). For Δ>0, the lower eigenvector satisfies (v/u=(E_k-\xi_k)/\Delta); normalization gives (u_kv_k=\Delta/(2E_k)). Inserting this into Δ=GΣuᵢvᵢ and canceling the assumed nonzero Δ gives (1=GΣ(2E_k)^{-1}). The stated symmetric-shell density convention then gives

\[
1=\lambda\,\operatorname{arsinh}(\omega/\Delta),\qquad \Delta=\omega/\sinh(1/\lambda),
\]

with one positive solution. Since (1/\sinh(1/\lambda)=2e^{-1/\lambda}/(1-e^{-2/\lambda})), the stated small-λ limit and factor of two are correct. The model qualification—quadratic self-consistency rather than an exact finite-volume ground state—is necessary and correctly made.

### §68.4 color attraction and restricted CFL ansatz

For fundamental SU(3) generators with τ(T^aT^b)=δ(^{ab})/2, completeness gives

\[
\sum_a T^a_{ij}T^a_{kl}=\tfrac12(\delta_{il}\delta_{jk}-\tfrac13\delta_{ij}\delta_{kl}),
\]

which is the matrix element of ½(P₁₂−I/3). The exchange eigenvalues (P=+1) on the six-dimensional symmetric space and (P=-1) on the three-dimensional antisymmetric space produce (+1/3) and −2/3. With the displayed positive coefficient in (V=\alpha_s(T_1\cdot T_2)/r), the signs are respectively repulsive and attractive. The chapter states this as a weak-coupling exchange convention and explicitly avoids treating isolated colored charges as observables.

For the particular tensor (68.6), acting on a (3\times3) matrix gives

\[
MX=\Delta[(\operatorname{tr}X)I-X^T].
\]

The scalar line (X\propto I), symmetric traceless subspace, and antisymmetric subspace are orthogonal, of dimensions 1, 5, 3, and have eigenvalues (2\Delta,-\Delta,+\Delta). The map is Hermitian under the Frobenius inner product, so its singular values are (2|\Delta|) once and (|\Delta|) eight times. The quoted common-dispersion Nambu energies follow by replacing the off-diagonal gap by each singular value. This calculation is explicitly attached to the restricted antisymmetric ansatz, not attributed to the original two-parameter ARW gap solution.

The exchange-symmetry statement is also consistent: antisymmetric color times antisymmetric flavor is symmetric under simultaneous exchange; combining it with spin antisymmetry and even orbital parity gives fermionic antisymmetry. The gauge-fixed-representative caveat prevents confusing local gauge redundancy with a physical global order parameter.

### §68.5 leading-log boundary-value problem

Set (a=g^2/(18\pi^2)), and denote the right side of (68.7) by (F[\Delta](x)). Differentiation gives

\[
F'(x)=a\int_x^L\Delta(y)\,dy,
\qquad F''(x)=-a\Delta(x).
\]

Thus a solution of the integral equation obeys (68.8), with Δ(0)=0 and Δ'(L)=0. Conversely, if Δ solves the ODE and those endpoint conditions, (D=\Delta-F[\Delta]) has (D''=0), (D(0)=0), and (D'(L)=0); hence (D=0), so no integration constant is lost. The nonzero ODE solution is (C\sin(\sqrt a x)); the right condition requires (\sqrt a L=\pi/2+n\pi). The nodeless first solution gives

\[
L=\frac{\pi}{2\sqrt a}=\frac{3\pi^2}{\sqrt2g}.
\]

The algebra and numerical coefficient in (68.9) are correct. The manuscript correctly labels the kernel approximation as leading-log input and says the differential equation does not establish an error bound. It also does not claim that the first root proves the full nonlinear ground state or that Son Appendix B derives the reported (g^{-5}) prefactor.

### §68.7 solutions and figure

All four solutions follow from the preceding displayed results. The threshold example uses ξ₁=ε and ξ₂=2ε, so the zero-energy test is (3G/(4\epsilon)>1), giving the strict criterion (G>4\epsilon/3). The BCS energy values are Δ and √2Δ. The color factors are correctly evaluated. The boundary-value roots are √ a L=π/2+nπ, with (n=0,1,…), and only n=0 is node-free on the open interval.

The figure generator computes (1/g^2) and (3\pi^2/(\sqrt2g)) for (g\in[0.01,0.2]). At g=0.01, 0.05, 0.2 the respective values are (10000, 2093.65926), (400, 418.731852), (25, 104.682963); the equality occurs at (g=\sqrt2/(3\pi^2)\approx0.0477632640). These values match the output and the plotted curves. Because the caption says the contact coefficient and normalizations are illustrative, the graph does not overstate these scales as predictions for a physical gap.

## Independent check artifacts and reader/print verification

- `book/research/ch68-luna-math-check.py` independently checks the rank-one threshold, color factors, CFL singular values, exact gap identities, and reconstruction of the leading-log integral equation from the ODE solution. Output: `PASS`; singular values are eight 1s and one 2.
- `book/research/ch68-luna-browser-check.py` was run against the exact chapter hash. At 1440 px and 390 px it found 126 rendered MathJax containers, zero `[data-mml-node="merror"]`/MathJax error nodes, zero page errors, no missing images, and no missing internal fragment targets. Document and body widths equal the viewport at both widths; eight mobile display equations scroll horizontally rather than forcing document overflow. Screen captures: `ch68-luna-desktop.png` and `ch68-luna-mobile.png`.
- `book/research/ch68-links-check.py` reported 14 local links/assets and zero missing.
- Independent A4 print: `book/research/ch68-luna-print.pdf`, eight pages; text-coordinate bounds are x=45.0–550.4 pt within 595.92 pt page width, and y=45.1–777.2 pt within 842.88 pt page height. I inspected the eight-page contact sheet `ch68-luna-print-contact.png`; figure, exercises/solutions and source list render, with no clipped text.

## Remaining proof and physics scope

The chapter does not prove that dense QCD reduces to the assumed Son leading-log kernel, derive a controlled error bound for that reduction, or reproduce the full electric/magnetic Eliashberg equation. It does not establish exact finite-density QCD order, a neutron-star equation of state, or detection in a specific star. Those are real remaining proof/source obligations, already marked as such; they are not findings against the bounded calculations reviewed here. This is an independent AI mathematics review, not human editorial certification.
