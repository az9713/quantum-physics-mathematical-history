# C70-S01 no-ghost proof companion: working record

## Objective and boundary

Prove a free critical open-bosonic-string no-ghost statement at fixed target momentum in the light-cone patch `p^+ != 0`, with `D=26`, intercept `a=1`, Neumann open-string modes, and the metric `(+,-,...,-)` used in C70. The object is the relative BRST cohomology at ghost number one. The proof must identify the cohomology with the 24-transverse-oscillator Fock space, establish its induced positive norm and give the mass-shell relation.

This is not a theorem about `p^+=0`, the absolute BRST complex, noncritical Liouville strings, closed or superstrings, interactions, or a nonperturbative string theory. No claim about these sectors is made. The main C70 central-charge result supplies context, but the supplement derives the BRST charge, relative complex, filtration argument, DDF representatives, norm statement, and completeness argument itself.

## Planned proof chain

1. Fix the matter oscillator algebra and Virasoro generators, the `bc` ghost modes/vacuum/ghost number, and the BRST charge. Derive `{Q,b_0}=L_0^{tot}` and the nilpotency anomaly; show that operator nilpotency imposes `D=26,a=1`.
2. Define the relative complex at fixed momentum and total `L_0=0`. Explicitly exclude the `p^+=0` patch and the absolute complex.
3. For every finite oscillator level, conjugate nonzero longitudinal and ghost modes by a grading parameter `t`; show `Q(t)=d_0+t d_1+t^2d_2`. Write the quartet differential in polynomial Fock coordinates and exhibit a contracting homotopy with `{d_0,h}=N_quartet`.
4. At each fixed level, use a finite recursive lift and explicit injectivity reduction to identify the cohomology with the transverse oscillator states tensored with the ghost down-vacuum; do not leave convergence to a spectral-sequence assertion.
5. Construct DDF operators at the same `p^+ != 0` momentum. Derive their weight-one property, commutation with all matter Virasoro generators, oscillator algebra, momentum shift, and positive Fock norm by contour/OPE calculations. The DDF states are BRST closed.
6. The DDF states provide as many independent positive-norm cohomology classes as the quartet computation gives the full dimension. They therefore span; the cohomology is positive definite and its zero-norm representatives are precisely the BRST-exact null directions in this sector.
7. Work levels zero, one and two, and solve exercises for the zero-mode mass shell, the first-level transverse polarization quotient, and the level-two state count.

## Settled conventions for the proof

- `X^\pm=(X^0\pm X^{25})/sqrt(2)`, so `ds^2=2 dX^+ dX^- - dX^i dX^i`. Directly from `eta^{+-}=+1`, the raised oscillator algebra is `[alpha_m^+,alpha_n^-]=+m delta_{m+n,0}`. Retain this plus sign; do not copy a mostly-plus convention.
- Matter, in the main C70 `(+---)` convention: `[alpha_m^mu,alpha_n^nu]=-m eta^{mu nu} delta_{m+n,0}`, `alpha_0^mu=sqrt(2 alpha') p^mu`, and `L_n^m=-(1/2) sum_k :alpha_{n-k}.alpha_k:`. Thus `L_0^m=-alpha' p^2+N_m`, and `L_0^m=1` is `alpha' M^2=N_m-1` when `M^2=p^2`.
- Ghosts: `{b_m,c_n}=delta_{m+n,0}`, `gh(c)=+1`, `gh(b)=-1`; the relative vacuum is `|down>=c_1|0>_gh`, with ghost number one, `b_0|down>=0`, and `L_0^gh|down>=-1`.
- Use the compatible doubled-open-string chiral OPE `X^mu(z)X^nu(w)=+2 alpha' eta^{mu nu} log(z-w)`, `T=+(1/(4 alpha')):partial X dot partial X:`, and DDF normalization `A_n^i=(i/sqrt(2 alpha')) ∮ partial X^i exp(-i n q dot X)`, with momentum vertices `V_p=exp(-i p dot X)`. Derive the weight, momentum shift, and positive oscillator commutator from this convention; do not mix it with mostly-plus formulas.

## Primary-source access record (working)

- Richard C. Brower, “Spectrum-Generating Algebra and No-Ghost Theorem for the Dual Model,” *Physical Review D* 6 (1972), 1655–1662, DOI 10.1103/PhysRevD.6.1655. APS bibliographic page identifies publication 15 September 1972 and receipt 12 May 1972. A public indexed full-text rendering of the original scan was opened and read for the abstract and introduction; the APS PDF browser route triggered the publisher's automated security check and the available PDF screenshot route did not return an image. No claim of direct visual page-image inspection is made yet. The abstract reports unit intercept, Virasoro subsidiary conditions, DDF transverse generators and the no-ghost conclusion. The proof in this supplement is an independent modern reconstruction, not a transcription of Brower's proof.
- Peter Goddard and Charles B. Thorn, “Compatibility of the Dual Pomeron with Unitarity and the Absence of Ghosts in the Dual Resonance Model,” *Physics Letters B* 40 (1972), 235–238, DOI 10.1016/0370-2693(72)90420-0. The ScienceDirect record and abstract were opened; the abstract states a state-counting result at `d=26` and absence of ghosts for `d<=26`. Full article pages were not obtained or visually inspected in this pass.
- Peter Goddard, Jeffrey Goldstone, Claudio Rebbi and Charles B. Thorn, “Quantum Dynamics of a Massless Relativistic String,” *Nuclear Physics B* 56 (1973), 109–135. The accessible transcription was consulted for its title-page metadata and references to Brower, Goddard–Thorn and the DDF work. It is not a page-image inspection and does not count as a full technical collation.
- Mitsuhiro Kato and Kaku Ogawa, “Covariant Quantization of String Based on BRS Invariance,” *Nuclear Physics B* 212 (1983), 443–460, DOI 10.1016/0550-3213(83)90680-6. Bibliographic record and abstract were checked; full original pages not obtained in this pass.
- Stephen Hwang, “Covariant Quantization of the String in Dimensions `D<=26` Using a Becchi-Rouet-Stora Formulation,” *Physical Review D* 28 (1983), 2614–2620, DOI 10.1103/PhysRevD.28.2614. Original indexed full-text PDF opened. Its abstract says nilpotency requires `D=26` and intercept one and says unitarity is established by relation to old covariant quantization. The web-rendered text was inspected for the appendix scope; full page-image collation remains pending.

## Known dependency risks

- The light-cone grading must preserve the relative `L_0` subspace and have finite range on each fixed-level sector; the manuscript now gives explicit finite recursive lifting, surjectivity and injectivity rather than relying on spectral-sequence convergence.
- BRST cohomology dimension alone does not prove positivity. Positivity must be supplied by explicit DDF classes and their oscillator inner product, and completeness by comparing their exact count to the quartet result.
- Exact-state nullness uses the sesquilinear relative form with c0 insertion; the manuscript defines Hermitian mode adjoints and derives exact-closed orthogonality from Qtilde†=Qtilde and {Qtilde,c0}=0. Independent sign review remains due.
- DDF current normalization, signs, target momentum shifts, the tachyon ground-state norm, and the relation between the source's convention and C70's `(+---)` require independent algebra checks.
- Any claim of `p^+=0` coverage is forbidden unless separately proved; avoid suggesting Lorentz covariance of a single patch closes that gap.

## Progress

The C70-S01 manuscript and chapter-specific ledgers/checks exist. The main C70 OPE repair was independently checked and transferred narrowly. The exact candidate and checks are recorded in `ch70-s01-checkpoint.md`. It includes a full stepwise BRST-current Wick contraction and intercept-boundary calculation; Terra36 independently reviewed the integrated chapter at the exact checkpoint hash and gave a bounded mathematics/reader PASS. The calculation cites Polchinski as comparison, not as an imported proof. Browser, figure, exact algebra and A4 checks are rebound in the checkpoint. This author record does not claim the original Brower, Goddard–Thorn, DDF, Kato–Ogawa or Hwang page-image audits are complete.
