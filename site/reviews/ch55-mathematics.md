# C55 independent mathematics review — Luna

**Target:** `book/chapters/ch55.html`, SHA256 `bd709a9e50da5576276ae8c5fa224be70667dd67c16f6765f4ade9ee4786b69a` (verified against the chapter and author freeze). **Reviewer:** Luna, independent model from author Terra. **Verdict:** bounded mathematics PASS for the classical quadratic model, finite-dimensional mass example, conditional Ward-identity argument, and all five worked solutions under their displayed hypotheses. No mathematical defect remains in those claims. This does not prove the original paper's full self-consistent fermion loop or a nonperturbative gauge theory; the chapter properly marks those as open. Reader/MathJax/mobile/print gates remain BLOCKED/UNVERIFIED after the recorded explicit preview refusal; I did not attempt another route.

## Proof and equation audit

### Scalar model and transverse kernel

The chapter explicitly fixes (g\ne0), (v>0), and \(\lambda>0\) before (55.1); thus the symmetry-breaking circle is a set of minima and the radial scalar has positive squared mass. Expanding

\[
D_\mu\phi=\frac{1}{\sqrt2}\left[\partial_\mu h+gA_\mu\pi+i\bigl(\partial_\mu\pi-gA_\mu(v+h)\bigr)\right]
\]

to quadratic order gives \(\frac12(\partial h)^2+\frac12(\partial\pi-gvA)^2\). The potential argument is \(vh+(h^2+\pi^2)/2\); its quadratic term is \(\lambda v^2h^2\), hence \(m_h^2=2\lambda v^2\). The linearized transformation \(\delta A_\mu=\partial_\mu\alpha,\delta\pi=gv\alpha\) leaves the phase combination invariant.

For (55.3), integrating the mixed term by parts gives \(+m\pi\,\partial\cdot A\), so the phase equation is \(\Box\pi=m\partial\cdot A\). With the stated symmetric inverse \(G\), substitution into the stationary quadratic action gives

\[
\frac{m^2}{2}A^2+\frac{m^2}{2}(\partial\cdot A)G(\partial\cdot A)
=\frac{m^2}{2}A_\mu\left(\eta^{\mu\nu}-\frac{\partial^\mu\partial^\nu}{\Box}\right)A_\nu,
\]

where the last equality uses integration by parts and the specified inverse/boundary prescription. Its Fourier kernel is \(m^2P_T\); the contact and phase-exchange pieces are separately nontransverse and cancel in their sum. The text correctly excludes \(q^2=0\) unless a limit or distributional prescription is supplied.

### Local spectrum, gauge fixing, and mass matrix

For \(B_\mu=A_\mu-\partial_\mu\pi/m\), the linearized gauge quotient is represented one-to-one by \(B\), giving the Proca action plus the radial scalar. The Proca equation yields \(m_A^2\partial\cdot B=0\) and then \((\Box+m_A^2)B^\mu=0\). In the rest frame its transversality condition removes the time component and leaves three independent spatial polarizations. The canonical constraint calculation has

\[
\mathcal H_V=\tfrac12\Pi^2+\tfrac12|\nabla\times\boldsymbol B|^2+\tfrac12m_A^2|\boldsymbol B|^2+B_0\nabla\cdot\Pi-\tfrac12m_A^2B_0^2.
\]

Eliminating \(B_0=(\nabla\cdot\Pi)/m_A^2\) leaves \((\nabla\cdot\Pi)^2/(2m_A^2)\), so every reduced vector and scalar contribution is nonnegative. The required \(m_A\ne0\) condition is explicit.

In the \(R_\xi\) calculation, the gauge-fixing cross term cancels the integrated phase-vector mixing. The transverse and longitudinal eigenvalues of \(K\) are \(-(q^2-m^2)\) and \(-(q^2-\xi m^2)/\xi\), respectively, yielding the displayed propagator. Antisymmetric field-strength insertions annihilate \(P_L\); they also remove the projector's apparent \(1/q^2\). Thus the free field-strength correlator has only the massive denominator. This is not an interacting physical-state proof.

For a real orthogonal representation, the generator mass matrix is the Gram matrix of \(gT_av\):

\[
c_a(M^2)_{ab}c_b=g^2\left\|\sum_ac_aT_av\right\|^2.
\]

This proves positive semidefiniteness, identifies the kernel with the stabilizer Lie algebra, and gives rank as the dimension of the span of \(T_av\). The worked two-scalar matrix has trace \(2+t^2\), determinant \(t^2\), and eigenvalues \((2+t^2\pm\sqrt{4+t^4})/2\); the normalized combinations and the separate nonfaithful example in Problem 2 check out.

### Gauge-invariant current and axial Ward identity

The current \(\mathcal J_\mu=i[\phi^*D_\mu\phi-(D_\mu\phi)^*\phi]\) is invariant because \(\phi\) and \(D_\mu\phi\) transform with the same phase. Its linear term is \(-v(\partial_\mu\pi-mA_\mu)=vmB_\mu\), so at tree level it has nonzero overlap with the three-polarization massive vector whenever \(gv\ne0\). The text limits this to a tree-level pole and does not infer an interacting composite-operator theorem.

For (55.7), expand \(\Sigma_j(p\pm q/2)=\Sigma_j(p)\pm(p\cdot q)\Sigma'_j(p)+O(|q|^2)\), using the stated local \(C^2\) regularity. The scalar pieces sum to \(2\Sigma_1\gamma^5+O(q^2)\). Anticommuting \(\gamma^5\) across the vector terms leaves \(-[\slashed q\Sigma_2+2(p\cdot q)\slashed p\Sigma'_2]\gamma^5+O(q^2)\); adding the bare vertex gives (55.7). If \(\Sigma_1(p^2)\ne0\), a vertex bounded in every direction would have \(q_\nu\Gamma_5^\nu\to0\), contradicting the nonzero constant term. The proposed \(2\Sigma_1q^\nu\gamma^5/q^2\) is one longitudinal realization away from the null cone; the identity does not determine the transverse vertex or prove a physical massless particle. The explicit anomaly/regulator and nonzero-\(\Sigma_1\) limits are stated.

In the source expression (55.8), differentiating \(SS^{-1}=I\) gives \(S(\partial S^{-1})S=-\partial S\). The chapter correctly warns that a momentum derivative in a divergent loop cannot be discarded absent regulator/shift/boundary control. Its separate Euclidean cutoff example has boundary flux \(2\pi^2\Lambda^4/(\Lambda^2+M^2)\,\delta_{\mu\nu}\), which grows quadratically. For (55.9), the axial/vector numerator difference is \(-2M\operatorname{Tr}(N\gamma_\nu\gamma_\mu)=-8M^2\delta_{\mu\nu}\); the radial integral is

\[
\int_{|p|\le\Lambda}\frac{d^4p}{(2\pi)^4(p^2+M^2)^2}
=\frac{1}{16\pi^2}\left[\log(1+\Lambda^2/M^2)-\frac{\Lambda^2}{\Lambda^2+M^2}\right].
\]

Multiplication gives exactly (55.9). This hard cutoff diagnostic is explicitly not claimed to preserve the source's gauge identity or solve its self-consistent gap equation.

## Source, figures, and solutions

I inspected the actual local primary-source scans for all three pages (printed pp. 321–323), including the high-resolution p. 322 and p. 323 images. The p. 321 scan confirms that the article starts below an unrelated preceding article and that the source states it assumes a symmetry-breaking mechanism rather than deriving it. Page 322 Eq. (2) contains the contact and longitudinal-pole terms, Eq. (3) gives \(\mu^2=e^2\langle\varphi_1\rangle^2\), and the authors explicitly say they have not constructed an arbitrary-order proof. Its Eq. (5) includes \(\lambda^2\), while Eq. (6) omits an explicit coupling factor; the chapter records the notation discrepancy without assigning a cause. Page 323 Eqs. (9)–(12) support the path-dressed \(\gamma^5\) current and the axial Ward identity used in the conditional derivation. The manuscript does not present the full self-consistent loop evaluation as proved.

Both computed figures were inspected and their formulas/data checked. The dispersion curve is \(\omega/m_A=\sqrt{1+(k/m_A)^2}\), with the massless comparison \(k/m_A\). The mass-rank curve follows the two exact eigenvalues above, remains positive for \(t>0\), and has one zero eigenvalue at \(t=0\). They are model outputs, not measurements.

All five worked solutions are internally consistent: the numerical masses in Problem 1; the null/massive eigenvectors and nonfaithful-generator note in Problem 2; the pure-gauge transverse response in Problem 3 for \(q^2\ne0\); the constrained longitudinal Proca energy and dispersion in Problem 4; and the general longitudinal-plus-arbitrary-transverse decomposition in Problem 5. Independent symbolic outputs are in `book/code/math-ch55-luna-independent-check.py` and `book/research/math-ch55-luna-independent-check.txt` (script SHA256 `276fca41fbacf4b79d11e06613145e96c7eb3b8e4fad76ae21b23e259c675dde`; output SHA256 `38704f214101539ca59ab0e287333098888b50d5867f847b351af816d67baeae`).

## Limits of this review

The original authors state that the arbitrary-order argument is not proved. The chapter's scalar/gauge derivation establishes the classical quadratic model only. The axial example assumes a formal Ward identity, a nonzero scalar self-energy component, and a specified regularity; it does not construct a gauge-compatible regulator, a broken solution, or a self-consistent gap. Source Eqs. (5)–(6)'s coupling convention is left open. These boundaries are correctly stated and are not defects in the conditional claims reviewed here. This mathematics PASS does not imply independent acceptance of the full historical narrative or live presentation.

## Exact successor review: C55 97d08baf

**Target:** `book/chapters/ch55.html`, with byte-identical saved candidate `book/research/ch55-candidate-97d08baf.html`, SHA-256 `97d08baffdf61c03d655f5e4c58ceb53d5bae5071b0d5263b70a072545053d20` (both actual files verified). This is a static-only review; I did not render, serve, or preview the chapter, respecting its recorded explicit refusal.

### Added infrared cutoff and pole argument

The exact delta from the preceding `fc17222a` snapshot adds a finite upper proper-time cutoff (S) to the general-background trace, requiring removal only when the infrared limit exists. This is correct: at finite volume and finite (S), the heat operator (e^{-sD^\dagger D}) is trace class for (s\ge\Lambda^{-2}>0), and the stated unitary conjugation leaves its trace invariant, including when zero modes occur. The text does not incorrectly send (S\to\infty) for arbitrary backgrounds. At the (M>0) saddle, the proper-time factors for the determinant and its quadratic expansion decay exponentially, so the stated limit exists.

The new pole argument is also correct within its displayed approximation. On the transverse subspace, adding a canonical Maxwell term to the (B=eA) quadratic response gives (F(Q^2,e^2)=Q^2+2e^2\beta(Q^2)). For (M>0), the parameterized integrand is holomorphic in a neighborhood of (Q^2=0), since (M^2+x(1-x)Q^2) has positive real part there; for real (-4M^2<Q^2\le0) it remains strictly positive. At ((Q^2,e^2)=(0,0)), (F=0) and (\partial_{Q^2}F=1). The implicit-function theorem therefore yields a unique local real simple root (Q^2(e^2)=-2e^2\beta(0)+O(e^4)). Since \(\beta(0)=4NM^2I_2>0\), this root is timelike after continuation, has (0<m_V^2<4M^2) for sufficiently small positive (e^2), and its transverse residue (1/F'(-m_V^2)) is positive. This is only a pole of the explicitly defined finite-cutoff, leading-(N), parity-even quadratic effective action; the author states that limitation.

I reran the exact-hash static checker: 394 math fragments, 21 tagged equations, 16 local references, no missing local files, duplicate IDs, or broken anchors. I independently reran the arbitrary-four-vector gamma trace check and the finite-(Q^2) quadrature; all 16 trace components pass and the recorded (Q^2=0,0.1,1) values plus the zero-momentum identity reproduce. I also ran the pole quadrature at (N=2,e=0.1): (m_V^2=0.0002688484921), versus (4M^2=1.0696724721), consistent with the stated below-threshold example. The derivations of the contact term, Feynman-parameter exponent, and (Q^2=0) normalization are as recorded in the prior report and remain internally consistent.

**Disposition:** bounded static mathematical PASS for this successor’s finite-(S) qualification and new implicit-function pole claim, together with the finite-cutoff quadratic response checked above. The prior historical/source PASS transfers because this exact delta contains no new historical-source or chronology claim. The original Englert–Brout p. 321–323 image inspection and source limits remain exactly as documented in `ch55-history.md`. No reader, runtime MathJax, or print PASS is implied; those remain blocked/unverified under the explicit refusal.

## Exact successor transfer: C55 3160c5ff

A further exact successor appeared while this report was being written. `book/chapters/ch55.html` and preserved `book/research/ch55-candidate-3160c5ff.html` both hash to `3160c5ffd4d1612024130013b6205dd750afd1c281de13fecec4bbd8092adae8`. The verified delta from the reviewed `97d08baf` is only the three-paragraph 55.9k Maxwell-plus-pole argument and the linked example check. That delta was independently checked above, including the analytic domain, implicit-function theorem, mass expansion, positive residue, threshold bound and numerical example. Static check on the exact 3160 hash reports 412 math fragments, 22 equation tags, 17 local references, no missing links or duplicate IDs; the held dynamic-results JSON binds the gap, form-factor and pole calculations to the same hash. Bounded mathematical PASS transfers to this exact successor for the claims reviewed here. The explicit C55 preview/print refusal still blocks reader, runtime MathJax and print acceptance.
