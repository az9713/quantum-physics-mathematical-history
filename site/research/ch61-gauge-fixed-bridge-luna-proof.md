# C61 gauge-fixing and nonminimal-pair bridge

**Bounded proof note for independent review.** This connects the minimal source complex used in the finite dimension-four calculation to C61's off-shell, gauge-fixed polynomial complex. It proves a classical chain isomorphism for the chosen linear gauge and a relative-\(d\) contraction of the antighost/auxiliary doublet. It does not prove QAP, regulator covariance, absence of global anomalies, or all-orders restoration.

## 1. Declared complexes and grading

Use C61's cohomological dimension and source-left sign conventions, with \(q^*=(-1)^{|q|}K_q\), so \(c^*=-L\). The local polynomial variables are jets of \(W_\mu^a,\Phi,\Phi^\dagger,c^a,\bar c^a,b^a\) and minimal sources \(K_{W\mu}^a,K_\Phi,K_{\Phi^\dagger},L^a\). Keep \(b\) off shell. Do not include nonminimal antifields in the reduced complex. The full BV extension used to derive the shift temporarily includes \(\bar c^*,b^*\).

| Variable | Dimension | Ghost number | Parity |
|---|---:|---:|---|
| \(W,\Phi,\Phi^\dagger\) | 1 | 0 | even |
| \(c\) | 0 | +1 | odd |
| \(\bar c\) | 2 | −1 | odd |
| \(b\) | 2 | 0 | even |
| \(K_W,K_\Phi,K_{\Phi^\dagger}\) | 3 | −1 | odd |
| \(L=-c^*\) | 4 | −2 | even |
| \(\bar c^*\) | 2 | 0 | even |
| \(b^*\) | 2 | −1 | odd |

Here \(d=dx^\mu D_\mu\) raises dimension and form degree by one. A density has form degree four; a current has form degree three. Elements are translation-invariant polynomials in finitely many jets, with no inverse fields, parameters, or momenta. The relative cocycle convention is \(s a_4^g+d j_3^{g+1}=0\); a trivial density is \(a_4^g=s r_4^{g-1}+d t_3^g\). I use the coefficientwise convention in which \(s\) commutes with each total derivative \(D_\mu\); signs are changed consistently if \(s\) and \(d\) instead anticommute in total form degree.

C61 has \(s\bar c=b,\ sb=0\), while \(sW,s\Phi,s\Phi^\dagger,sc\) contain neither \(\bar c\) nor \(b\). The gauge fixing is
\[
F^a=\partial_\mu W^{a\mu}+\xi M\chi^a,\qquad
\Psi=\int d^4x\,\bar c^a(F^a+\xi b^a/2),\quad 0<\xi<\infty.
\]
The Goldstone coordinates \(\chi^a\) are linear components of \(\Phi,\Phi^\dagger\). The functional \(\Psi\) is odd, has ghost number −1, and has density dimension four.

Let \(\mathcal A_{\rm pre}\) be the polynomial algebra of all jets of the fields, minimal sources, \(\bar c,b\), and horizontal forms before gauge fixing, but with \(\bar c^*,b^*\) omitted. Let \(\mathcal A_{\rm gf}\) be the corresponding reduced gauge-fixed algebra, also omitting the new nonminimal antifields. Initially take proper-Lorentz scalars in both spaces but allow all color representations; the finite calculation's color-singlet restriction will be justified below in pre-gauge coordinates. At density/current dimensions four/three, these are finite polynomial spaces: each \(\bar c\) or \(b\) consumes dimension two, so a density has at most two such factors and a current at most one. Derivatives consume positive dimension; distinct odd ghost components also give a finite set.

## 2. Derive the sign of the gauge-fermion shift

For every field \(q^A\), write \(\Psi_{,A}\) for the Euler functional derivative, including integration by parts, with derivative sides matching C61. The odd type-two generating functional
\[
\mathcal F_2[q,q^*_{\rm new}]
=\int d^4x\,q^A q^*_{A,\rm new}-\Psi[q]
\]
with canonical equations \(q^A_{\rm new}=\delta_r\mathcal F_2/\delta q^*_{A,\rm new}\) and \(q^*_{A,\rm old}=\delta_l\mathcal F_2/\delta q^A\) gives
\[
q^A_{\rm new}=q^A_{\rm old},\qquad
q^*_{A,\rm old}=q^*_{A,\rm new}-\Psi_{,A},\qquad
q^*_{A,\rm new}=q^*_{A,\rm old}+\Psi_{,A}.
\]
The generating functional is odd. This is the exact canonical antifield translation; its inverse is the polynomial shift with the sign reversed.

The nonzero Euler derivatives for C61's \(\Psi\) are
\[
\Psi_{,W^{a\mu}}=-\partial_\mu\bar c^a,\quad
\Psi_{,\chi^a}=\xi M\bar c^a,\quad
\Psi_{,\bar c^a}=F^a+\xi b^a/2,\quad
\Psi_{,b^a}=\xi\bar c^a/2,\quad \Psi_{,c}=0.
\]
The first derivative is the functional derivative of \(\int\bar c\,\partial\cdot W\), not an unintegrated partial derivative. In Higgs coordinates \(\Phi,\Phi^\dagger\), use \(\Psi_{,\Phi}=\xi M\bar c^a\,\partial\chi^a/\partial\Phi\) and the corresponding conjugate derivative.

For the even minimal fields this gives
\[
K_{W,\rm old}^{a\mu}=K_{W,\rm new}^{a\mu}+\partial^\mu\bar c^a,\qquad
K_{\chi,\rm old}^a=K_{\chi,\rm new}^a-\xi M\bar c^a.
\]
For the odd ghost, \(c^*_{\rm old}=c^*_{\rm new}-\Psi_{,c}=c^*_{\rm new}\), so \(L_{\rm old}=L_{\rm new}\). For the nonminimal variables,
\[
\bar c^*_{\rm old}=\bar c^*_{\rm new}-(F+\xi b/2),\qquad
b^*_{\rm old}=b^*_{\rm new}-\xi\bar c/2.
\]
The \(b^*\) shift belongs to the canonical transformation even though \(sb=0\) and the source action has no \(b^*sb\) term.

The full pre-gauge BV action is
\[
S_{\rm BV}=S_{\rm inv}+\int d^4x\,[K_WsW+K_\Phi s\Phi+K_{\Phi^\dagger}s\Phi^\dagger+Lsc-\bar c^*b].
\]
Substitute the old antifields above, then set the **new** \(\bar c^*,b^*\) to zero. For an even minimal field,
\[
K_{q,\rm old}sq=K_{q,\rm new}sq-\Psi_{,q}sq
=K_{q,\rm new}sq+(sq)\Psi_{,q},
\]
because \(sq\) and \(\Psi_{,q}\) are odd. The nonminimal term becomes
\[
-\bar c^*_{\rm old}b=-\bar c^*_{\rm new}b+(F+\xi b/2)b.
\]
The \(c\)-source is unchanged, and the \(b\)-shift multiplies \(sb=0\). The extra terms therefore sum to
\[
\sum_{q\in\{W,\Phi,\Phi^\dagger\}}(sq)\Psi_{,q}+b\Psi_{,\bar c}
=s\Psi=bF+\xi b^2/2-\bar c\,sF.
\]
This is C61's (61.15) and (61.16a), including the source-left ordering and the \(-\bar c\,sF\) sign.

The shift preserves dimension, ghost number, parity, translation invariance, and form degree: \(\Psi\) has ghost number −1 and density dimension four, so \(\Psi_{,q}\) has the quantum numbers of \(q^*\). In particular, \(\partial\bar c\) and \(M\bar c\) have dimension three and ghost number −1, while \(F+\xi b/2\) and \(\xi\bar c/2\) have dimension two and the quantum numbers of \(\bar c^*,b^*\). The shift is local, polynomial, and triangular on jets; prolong it by total derivatives. It does **not** preserve antifield number, minimal-source count, or the doublet-count filtration; the proof does not require that.

## 3. Restrict by an image subcomplex, not an ideal quotient

Do not define the gauge-fixed complex by quotienting the full shifted algebra by the ideal \((\bar c^*_{\rm new},b^*_{\rm new})\); that ideal need not be stable. Instead:

1. The full pre-gauge BV differential preserves \(\mathcal A_{\rm pre}\). Variations of minimal fields and sources are computed from \(S_{\rm inv}\) and the minimal source terms, and contain only minimal variables. The nonminimal term \(-\bar c^*b\) gives \(s\bar c=b,\ sb=0\); it creates no \(\bar c^*\) or \(b^*\) in variations of the minimal generators. Thus the omitted nonminimal antifields are never generated from \(\mathcal A_{\rm pre}\).
2. The canonical map \(T\) is the identity on fields and sends each old minimal antifield to its new minimal antifield minus \(\Psi_{,q}\). Its inverse is polynomial and triangular, so \(T(\mathcal A_{\rm pre})=\mathcal A_{\rm gf}\).
3. Canonical covariance gives \(s_{\rm new}T=T s_{\rm BV}\). Since \(\mathcal A_{\rm pre}\) is a subcomplex, its image \(\mathcal A_{\rm gf}\) is a subcomplex of the full transformed algebra. This proves restriction without assuming stability of the omitted-antifield ideal.

On this image the restricted differential is C61's \(\mathcal B_\Sigma\): on minimal fields/sources it follows from \(\Sigma=S_{\rm new}|_{\bar c^*=b^*=0}\); on \(\bar c\) it gives \(b\), represented in (61.16d) by \(b\,\delta_L/\delta\bar c\); on \(b\) it gives zero. Equality on generators extends to all polynomials by the graded Leibniz rule. Hence \(T\) is a chain isomorphism between the reduced pre-gauge and gauge-fixed complexes.

For a minimal antifield generator the chain rule is explicit: since \(q^*_{\rm new}=T(q^*_{\rm old}+\Psi_{,q})\), its gauge-fixed variation is \(\mathcal B_\Sigma q^*_{\rm new}=T(s_{\rm BV}q^*_{\rm old}+s_{\rm BV}\Psi_{,q})\), with the parity conversion \(q^*=(-1)^{|q|}K_q\). The second term is precisely where the \(\bar c,b\)-dependent gauge-fixing contributions to source variations enter. It is still in \(\mathcal A_{\rm gf}\): \(\Psi_{,q}\) depends only on fields and the nonminimal pair, and the pre-gauge differential maps that pair to \(b,0\). Thus the transformed source variation cannot generate an omitted nonminimal antifield.

The substitution is prolonged to antifield jets by total differentiation, so \(T D_\mu=D_\mu T\) and \(T d=d T\). It preserves form degree and the density/current cutoffs. It therefore induces an isomorphism of relative cohomology \(H(s_{\rm BV}\mid d;\mathcal A_{\rm pre})\cong H(\mathcal B_\Sigma\mid d;\mathcal A_{\rm gf})\), not just ordinary \(H(s)\). The map need not preserve the naive unshifted color action: the gauge fixing references the chosen Goldstone coordinates relative to the vacuum. Accordingly, the gauge-fixed invariant subcomplex corresponding to pre-gauge color singlets is defined as \(T(\mathcal A_{\rm pre}^{SU(2)})\); it is not identified here with a separately imposed naive \(SU(2)\)-singlet condition on gauge-fixed variables. The full gauge-fixed proper-Lorentz complex is treated using the pre-gauge color reduction below.

## 4. Contract the all-jet doublet modulo \(d\)

Inside \(\mathcal A_{\rm pre}\), split \(s_{\rm BV}=s_{\rm min}+s_D\). The minimal differential is independent of \(\bar c,b\); on every symmetric derivative multi-index \(I\), \(s_D\bar c_I^a=b_I^a,\ s_D b_I^a=0\). The two odd derivations anticommute. Define
\[
N=\sum_{a,I}\left(\bar c_I^a\frac{\partial_L}{\partial\bar c_I^a}
+b_I^a\frac{\partial_L}{\partial b_I^a}\right),\qquad
h=\sum_{a,I}\bar c_I^a\frac{\partial_L}{\partial b_I^a}.
\]
Each sum acts finitely on a local polynomial. On generators, \(\{s_{\rm BV},h\}\bar c_I^a=\bar c_I^a\), \(\{s_{\rm BV},h\}b_I^a=b_I^a\), and the anticommutator vanishes on minimal generators. Thus
\[
\{s_{\rm BV},h\}=N,\qquad [N,s_{\rm BV}]=[N,d]=0,\qquad [h,d]=0
\]
in the declared coefficientwise convention. The identities extend to all jet polynomials and local forms.

For a relative cocycle \(s a_4^g+d j_3^{g+1}=0\), decompose both terms into finite \(N\)-homogeneous pieces \(a_n,j_n\). Since \(s,d\) preserve \(N\), each obeys \(s a_n+d j_n=0\). For \(n>0\),
\[
n a_n=\{s,h\}a_n=s(h a_n)+h(s a_n)=s(h a_n)-d(h j_n).
\]
Therefore \(a_n=s(h a_n/n)+d(-h j_n/n)\) is trivial modulo \(s,d\). The \(N=0\) part is a cocycle in the minimal subcomplex, proving surjectivity of its inclusion on \(H^g(s\mid d)\). For injectivity, if a minimal \(a_0=s r+d t\) in the larger algebra, project to \(N=0\); because \(s,d\) preserve \(N\), \(a_0=s r_0+d t_0\) with minimal \(r_0,t_0\). The inclusion is thus an isomorphism on relative cohomology at each ghost number.

### Bounds and filtration

The homotopy \(h\) replaces a dimension-two \(b\)-jet by a dimension-two \(\bar c\)-jet, so it preserves cohomological dimension, form degree, translation invariance, and the \((4,3)\) density/current bound; it lowers ghost number by one. Its action on the relevant pairs is

| Class | \(a_4\) | \(j_3\) | \(h a_4\) | \(h j_3\) |
|---|---|---|---|---|
| Counterterm \(g=0\) | dim 4, gh 0 | dim 3, gh 1 | dim 4, gh −1 | dim 3, gh 0 |
| Breaking \(g=1\) | dim 4, gh 1 | dim 3, gh 2 | dim 4, gh 0 | dim 3, gh 1 |

These are precisely the primitive/current spaces required to transfer the finite minimal \(H^0/H^1\) result. In C61's symmetric graph grading, \(d_{\rm sym}=d_{\rm coh}+\mathrm{gh}\), so \(h\) has symmetric degree −1: a ghost-one breaking of symmetric dimension at most five maps to a ghost-zero counterterm of symmetric dimension at most four. This does not impose the wrong symmetric-dimension-four bound on anomalies.

The \(N\)-filtration is finite at the relevant cutoffs: \(N\le2\) for dimension-four densities and \(N\le1\) for dimension-three currents. The contraction is done in pre-gauge coordinates, where \(s_{\rm min}\) is independent of the doublet. The homotopy is color-equivariant because it contracts two adjoint variables with \(\delta^{ab}\). Only after reducing to \(N=0\) do we use the pre-gauge color reduction and transport by \(T\); the antifield shift itself need not preserve \(N\), source count, or antifield number.

### Why pre-gauge color singlets suffice

The target gauge-fixed complex allows all color representations. In the minimal pre-gauge complex, however, finite dimension and jet-order cutoffs give finite-dimensional coefficient spaces carrying representations of compact \(SU(2)\). The source-left minimal differential obeys the constant-ghost Cartan identity
\[
\{s_{\rm min},\iota_a\}=g\,\mathcal L_a,\qquad
\iota_a=\frac{\partial_L}{\partial c^a},
\]
on the fields, ghosts, all minimal sources, and their jets; \(\mathcal L_a\) is the corresponding infinitesimal color action. The source-sign and generator checks on the minimal generators are recorded in \(book/reviews/ch61-antifield-terra-review.md\), and \(\iota_a,\mathcal L_a\) commute with total differentiation.

On a nontrivial spin-\(j\) coefficient summand, set \(C_j=-\sum_a\mathcal L_a^2=j(j+1)\,1\) in the standard normalization. Then
\[
H_j=-\frac{1}{gC_j}\sum_a\iota_a\mathcal L_a
\quad\Longrightarrow\quad
\{s_{\rm min},H_j\}=1.
\]
Because \([\mathcal L_a,s]=0\), this follows by summing \(\{s,\iota_a\mathcal L_a\}=g\mathcal L_a^2\). Also \([H_j,d]=0\): both the ghost contraction and color action commute with total derivatives. Thus any non-singlet relative cocycle \(s a+d j=0\) satisfies \(a=s(H_ja)-d(H_jj)\) and is trivial. The homotopy lowers ghost number by one, preserves cohomological dimension and form degree, and stays inside the density/current bounds. Complete reducibility therefore identifies full minimal relative cohomology with its pre-gauge color-singlet sector. This justifies using the finite singlet calculation to compute the full-color minimal result.

Color reduction is applied before the gauge-fermion map. Since \(T\) need not commute with \(\mathcal L_a\), the result does not assert that the naive gauge-fixed singlet subcomplex itself has the same cohomology. Instead, full gauge-fixed cohomology is isomorphic to full pre-gauge cohomology, and the latter is computed by its singlet representatives.

## 5. Transfer and limits

Combining the doublet contraction, pre-gauge color reduction, and the chain isomorphism,
\[
H^g(\mathcal B_\Sigma\mid d;\mathcal A_{\rm gf})
\cong H^g(s_{\rm BV}\mid d;\mathcal A_{\rm pre})
\cong H^g(s_{\rm min}\mid d;\mathcal A_{\rm min}).
\]
Thus the reviewed minimal finite result transfers for \(g=0,1\): in the stated scalar-only, proper-Lorentz/SU(2)-invariant dimension-four polynomial subcomplex, \(H^0\) is generated by \(F^2,\rho^2,v^2\rho,v^4\) over the declared coefficient ring, and \(H^1=0\). This is a classical algebraic transfer, not a QAP or quantum stability theorem. It does not establish locality of a quantum breaking, regulator covariance, forest convergence, absence of global anomalies, or all-orders restoration. Eliminating \(b\), adding sources for \(\bar c,b\), adding fermions, allowing inverse parameters/nonlocal functionals, or changing translation/Lorentz restrictions needs separate work.

## Exact dependencies and review checklist

- C61 conventions: book/chapters/ch61.html, (61.6), (61.13), (61.15), (61.16a–e).
- Minimal finite source/field candidate: book/research/ch61-combined-finite-cohomology-terra-work.md, SHA-256 ca40264159a29858a71bd1ee55049b28196239c7a9976f0bb792215aafdbd0b0; freeze manifest book/research/ch61-combined-terra-freeze-ca40-v2/freeze-manifest.json, SHA-256 e39e48891a3e21910d6dcff95840792aa996afc6c2e7f664e2c44ef6ee5c21e9.
- Independent minimal-result review: book/reviews/ch61-combined-finite-cohomology-luna-review.md, SHA-256 adb3cbdad7a3cab8fd13ace480ec81b78d924adf2f6982d27cf41c3ede73f908.
- Doublet source/work: book/research/ch61-brst-cohomology-terra-work.md; its broader QAP and all-orders targets remain open.

For review: verify the generating-functional derivative sides against (61.16c), the reduced image-subcomplex argument generator by generator, \(T d=d T\) for derivative-dependent gauge fixing, the graded signs of \(h\) on every jet, and all dimension/ghost/current bounds.
