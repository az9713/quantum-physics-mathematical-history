# Independent review: C61 finite combined source/field cohomology

## Verdict and bound bytes

**Bounded mathematics PASS** for Terra39’s combined finite source/field candidate, `book/research/ch61-combined-finite-cohomology-terra-work.md`, SHA-256 `ca40264159a29858a71bd1ee55049b28196239c7a9976f0bb792215aafdbd0b0`.

The 14-file freeze at `book/research/ch61-combined-terra-freeze-ca40-v2/freeze-manifest.json` (SHA-256 `e39e48891a3e21910d6dcff95840792aa996afc6c2e7f664e2c44ef6ee5c21e9`) was checked file by file. All 14 snapshot hashes match. The connecting-map certificate’s 12 field/current inputs also match its recorded hashes. My separate exact-rational checks are in `ch61-combined-cohomology-s02-luna-check.py` (SHA-256 `36364e5720f767a647f337cc8447635f2b444c8f4fa839df2ae4e10dc68ef3a5`) and its output `ch61-combined-cohomology-s02-luna-check-results.json` (SHA-256 `be9a62a3eff19c79e7673b141c5cc75ef302217cd692fe696072d16b4bc7cc6e`).

## Mathematical result and scope

For the stated translation-invariant, proper-Lorentz/SU(2)-invariant local polynomial subcomplex of the four-dimensional scalar-only SU(2) model, at cohomological dimension four and ghost numbers zero and one, the candidate proves

\[
H^1(A)=0,\qquad H^0(A)\cong \mathbb Q[\lambda]\{F^2,\rho^2,v^2\rho,v^4\}.
\]

Here $A$ is the minimal source-extended complex, $\rho=\phi^T\phi$, and the normalized fixed-nonzero-coupling representative is used. The result allows nonnegative powers of the explicit parameter $v$ where dimension permits, uses no inverse $v$, $\lambda$, fields, or momenta, and does not extend to $g=0$. The field-only result and bounded source-basis/s-map result are inputs; I reviewed their exact cited reports and freeze bindings, then independently checked the finite assembly and the connecting mechanism. This is not a gauge-fixed/nonminimal, QAP, anomaly, or all-orders theorem.

## Independent connecting-map derivation

The four invariant $K_\phi\phi$ pairings are the identity bilinear and three skew quaternionic complex structures $J_r$ commuting with the gauge action. The source-left differential gives, modulo the source terms that cancel for each invariant pairing,

\[
s(K_\phi^T M\phi)=E_\phi^T M\phi,
\qquad E_\phi=-D^2\phi-\lambda(\rho-v^2)\phi.
\]

For a skew $M=J_r$, both $\phi^T J_r\phi$ and $(D_\mu\phi)^T J_rD_\mu\phi$ vanish. Since $J_r$ commutes with $D_\mu$,

\[
E_\phi^T J_r\phi=\partial_\mu(\phi^T J_rD_\mu\phi),
\]

so these three connecting images are field-current divergences. For (M=I),

\[
E_\phi^T\phi
=-\partial_\mu(\phi^TD_\mu\phi)
+(D_\mu\phi)^T(D_\mu\phi)
-\lambda\rho^2+\lambda v^2\rho.
\]

Thus the sole field cohomology relation is $K-\lambda\rho^2+\lambda v^2\rho=0$. Its coefficient on $K$ is one, so eliminating $K$ requires no division by $\lambda$; the conclusion persists at $\lambda=0$. The exact reconstruction coordinates in the preserved certificate give these same three divergence-only columns and the fourth column’s coordinates $(1,-\lambda,+\lambda)$ on $(K,\rho^2,v^2\rho)$.

The full source ghost-number-$-1$ density/current kernel is $[M_{-1}\ D_0]$ with four generators and zero source-current coordinates. I checked its exact kernel dimension (four), and verified that its source terms cancel in the full source-left image. The three skew pairings and identity pairing therefore exhaust the connecting image; no additional ghost-number-$-1$ source current contributes. There is no invariant source density at ghost number $-2$ or invariant source current at ghost number $-1$ in this dimension, so this kernel is not further quotiented by a lower source primitive.

## Finite quotient and assembly checks

The frozen source matrices have exact ranks $(2,6,1)$; their adjacent products vanish. The two source-current divergence maps have rank one and satisfy the required $\gamma d=d\gamma$ compatibility. I independently checked the source-relative ghost-zero and ghost-one witnesses: kernel/image ranks are respectively $3/3$ and $6/6$, and multiplication of the stored primitive coordinate matrices reproduces every displayed kernel density component exactly. The source quotient therefore has $H^0(Q)=H^1(Q)=0$ in this finite complex.

Because $F$ (field/ghost-only forms) is $s$-stable, $d$ preserves source count, and the source-lowering Euler part vanishes in $Q=A/F$, the candidate has a short exact sequence $0\to F\to A\to Q\to0$. The long exact sequence then gives $H^1(A)=0$ from $H^1(F)=H^1(Q)=0$, and gives $H^0(A)=H^0(F)/\operatorname{im}\delta$. The field-only freeze/report supplies $H^0(F)=\mathbb Q[\lambda]\{F^2,K,\rho^2,v^2\rho,v^4\}$ in the stated grading. The connecting calculation above removes exactly the $K$ generator.

The fixed-$g\ne0$ normalization is an invertible change of variables over $\mathbb Q(g)$: $W'=gW$, $\phi'=g\phi$, $c'=gc$, $v'=gv$, $\lambda'=\lambda/g^2$, $K'_W=gK_W$, $K'_\phi=gK_\phi$, $L'=gL$, and $\Sigma'=g^2\Sigma$. Then $F_g(W)=F_1(W')/g$, $D_g\phi=D_1\phi'/g$, and each source term keeps its normalized coefficient. This verifies an isomorphism only for fixed nonzero $g$; it does not cover the exceptional $g=0$ theory.

## Limits

The exact source input is Terra39’s bounded review, `book/reviews/ch61-antifield-terra-review.md` (SHA-256 `e03e39bcba6000827f31c9607719398f337e09279de42b290a79dd7e63c1234c`). I also consulted the existing independent combined review by `/root/life_fermi_luna`, `book/reviews/ch61-combined-finite-cohomology-luna-review.md`; it is separate corroboration, not the basis of this derivation. The field-only dependency is `book/reviews/ch61-field-only-luna-review.md` at SHA-256 `a3f96cd64e0c47939239bc6d08ec2599d9993fe568ab496e5593dd540400d76a`.

This pass does not establish that quantum breakings are local polynomials, that a selected regulator/subtraction preserves Lorentz covariance, or that a gauge-fixed/nonminimal complex reduces to this minimal one. QAP, forest locality, global anomalies, full source-extended cohomology outside the stated finite sector, and all-orders restoration remain open.
