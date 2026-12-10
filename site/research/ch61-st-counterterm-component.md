# C61 source-extended Slavnov identity and one gauge counterterm

## Scope and conventions

This note derives the source-extended classical Slavnov functional and the nilpotency of its linearized operator, then classifies one bounded component of the local gauge-field derivative counterterm space. It does not prove full counterterm stability, the Quantum Action Principle, absence of anomalies, or the all-orders forest/locality theorem. Those require separate inputs already tracked in the C61 result ledger and B12 work.

Use the Chapter 61 metric \(\eta=(+---)\), generators \([T^a,T^b]=i\epsilon^{abc}T^c\), and

\[
(D_\mu c)^a=\partial_\mu c^a+g\epsilon^{abc}W_\mu^bc^c,
\quad
sW_\mu^a=(D_\mu c)^a,
\quad
s\Phi=igc^aT^a\Phi,
\quad
s\Phi^\dagger=-ig\Phi^\dagger T^ac^a,
\]

\[
sc^a=-\frac g2\epsilon^{abc}c^bc^c,
\quad s\bar c^a=b^a,
\quad sb^a=0.
\]

The BRST differential is odd and obeys \(s(XY)=(sX)Y+(-1)^{|X|}X(sY)\). The ghosts are odd; \(W,\Phi,\Phi^\dagger,b\) are even. External sources \(K_\mu^a,K_\Phi,K_{\Phi^\dagger}\) are odd and \(L^a\) is even. Source products are ordered with the source on the left, and every functional derivative in this note is a left derivative. This choice is necessary: for odd \(K\), \(\delta_L(Ks\phi)/\delta K=s\phi\), while its right derivative has the opposite sign.

## Extended classical action and Slavnov identity

Let \(S_{\rm inv}\) be the gauge-invariant Yang–Mills-plus-doublet action and \(\Psi=\int d^4x\,\bar c^a(F^a+\xi b^a/2)\) the gauge-fixing fermion of (61.15). Introduce sources only for nonlinear BRST variations:

\[
\Sigma=S_{\rm inv}+s\Psi+\int d^4x\left[
K_\mu^a sW^{a\mu}+K_\Phi s\Phi+K_{\Phi^\dagger}s\Phi^\dagger+L^a sc^a
\right].
\]

The source derivatives are therefore \(\delta_L\Sigma/\delta K_\mu^a=sW^{a\mu}\), \(\delta_L\Sigma/\delta K_\Phi=s\Phi\), \(\delta_L\Sigma/\delta K_{\Phi^\dagger}=s\Phi^\dagger\), and \(\delta_L\Sigma/\delta L^a=sc^a\). The source terms also depend on \(c\), so their ghost derivatives must be kept: for odd \(K_A\) and odd \(s\phi^A\), \(\delta_L(K_A s\phi^A)/\delta c^a=-K_A\delta_L(s\phi^A)/\delta c^a\); for even \(L\), \(\delta_L(L^bsc^b)/\delta c^a=L^b\delta_L(sc^b)/\delta c^a\). For an even field \(\phi^B\), the derivative is \(\delta_L(K_A s\phi^A)/\delta\phi^B=K_A\partial(s\phi^A)/\partial\phi^B\). The linear variations \(s\bar c=b\) and \(sb=0\) need no independent sources.

Define

\[
\mathcal S(X)=\int d^4x\left[
\frac{\delta_L X}{\delta K_\mu^a}\frac{\delta_L X}{\delta W^{a\mu}}
+\frac{\delta_L X}{\delta K_\Phi}\frac{\delta_L X}{\delta\Phi}
+\frac{\delta_L X}{\delta K_{\Phi^\dagger}}\frac{\delta_L X}{\delta\Phi^\dagger}
+\frac{\delta_L X}{\delta L^a}\frac{\delta_L X}{\delta c^a}
+b^a\frac{\delta_L X}{\delta\bar c^a}\right].
\]

For \(X=\Sigma\), the source derivatives give the listed BRST variations. Summing the field derivatives over every even field and the odd ghost is essential. For an even field \(\phi^B\), its source contribution is \((s\phi^B)K_A\partial_B(s\phi^A)=K_A\partial_B(s\phi^A)s\phi^B\): moving \(K_A\) past the odd \(s\phi^B\) contributes one minus sign, then moving the odd derivative \(\partial_B(s\phi^A)\) past \(s\phi^B\) contributes another. The ghost-field contribution is \((sc^a)(-K_A\delta_L(s\phi^A)/\delta c^a)=-K_A(\delta_L(s\phi^A)/\delta c^a)sc^a\); here \(sc\) is even, while the left derivative of the odd variation \(s\phi^A\) with respect to odd \(c\) is even. For an odd functional \(F=s\phi^A\), the all-left chain rule is \(sF=-\partial_BF\,s\phi^B+(\delta_LF/\delta c^a)sc^a\). Thus, after summing over every even field and every ghost component, the K-source contribution is \(-K_A s(s\phi^A)=-K_A s^2\phi^A=0\). This includes the ghost dependence of every nonlinear variation, not merely its own field. For example, \(s^2W_\mu^a=\partial_\mu(sc^a)+g\epsilon^{abc}[(sW_\mu^b)c^c+W_\mu^b sc^c]=0\), so both the \(W\)- and \(c\)-derivative terms in the K_W contribution are needed. For the even ghost source, \((sc^a)(L^b\delta_L(sc^b)/\delta c^a)=L^b(\delta_L sc^b/\delta c^a)sc^a=L^b s^2c^b\), also zero. The source-free terms are \(sS_{\rm inv}+s(s\Psi)\), and the last term is the \(s\bar c=b\) contribution. Invariance \(sS_{\rm inv}=0\) and \(s(s\Psi)=0\) therefore give

\[
\mathcal S(\Sigma)=0.
\]

This is a classical algebraic identity. It uses no regulator, loop expansion, anomaly cancellation, or claim that a path-integral measure has unit Jacobian; those are additional ingredients for a quantum identity.

## Linearized Slavnov operator and nilpotency

Linearize around \(\Sigma\):

\[
\begin{aligned}
\mathcal B_\Sigma X=\int d^4x\Bigg(&
\frac{\delta_L\Sigma}{\delta K_\mu^a}\frac{\delta_LX}{\delta W^{a\mu}}
+\frac{\delta_L\Sigma}{\delta K_\Phi}\frac{\delta_LX}{\delta\Phi}
+\frac{\delta_L\Sigma}{\delta K_{\Phi^\dagger}}\frac{\delta_LX}{\delta\Phi^\dagger}
+\frac{\delta_L\Sigma}{\delta L^a}\frac{\delta_LX}{\delta c^a}\\
&+\frac{\delta_LX}{\delta K_\mu^a}\frac{\delta_L\Sigma}{\delta W^{a\mu}}
+\frac{\delta_LX}{\delta K_\Phi}\frac{\delta_L\Sigma}{\delta\Phi}
+\frac{\delta_LX}{\delta K_{\Phi^\dagger}}\frac{\delta_L\Sigma}{\delta\Phi^\dagger}
+\frac{\delta_LX}{\delta L^a}\frac{\delta_L\Sigma}{\delta c^a}
+b^a\frac{\delta_LX}{\delta\bar c^a}\Bigg).
\end{aligned}
\]

The displayed first-variation formula applies to an even variation \(X\), since \(\mathcal S\) is expanded with an even formal parameter. To define the operator for either parity, set \(\delta_R F/\delta z=(-1)^{|z|(|F|+1)}\delta_LF/\delta z\) and use the canonical odd bracket

\[
(F,G)_{\rm BV}=\int d^4x\Bigg[
\frac{\delta_RF}{\delta W^{a\mu}}\frac{\delta_LG}{\delta K_{W\mu}^a}
-\frac{\delta_RF}{\delta K_{W\mu}^a}\frac{\delta_LG}{\delta W^{a\mu}}
-\frac{\delta_RF}{\delta c^a}\frac{\delta_LG}{\delta L^a}
+\frac{\delta_RF}{\delta L^a}\frac{\delta_LG}{\delta c^a}
+\frac{\delta_RF}{\delta\Phi}\frac{\delta_LG}{\delta K_\Phi}
-\frac{\delta_RF}{\delta K_\Phi}\frac{\delta_LG}{\delta\Phi}
+\frac{\delta_RF}{\delta\Phi^\dagger}\frac{\delta_LG}{\delta K_{\Phi^\dagger}}
-\frac{\delta_RF}{\delta K_{\Phi^\dagger}}\frac{\delta_LG}{\delta\Phi^\dagger}\Bigg].
\]

Here \(q^A\) denotes each field, \(\epsilon_A=|q^A|\), and \(q_A^*=(-1)^{\epsilon_A}K_A\); in particular, the odd ghost has antifield \(c^*=-L\). The displayed expression is the canonical odd bracket in these antifield coordinates, rewritten using source-left variables. Each spacetime/color index is contracted as in the Slavnov functional. For even \(\Sigma\), the right/left relation gives \(\delta_R\Sigma/\delta q=(-1)^{\epsilon_A}\delta_L\Sigma/\delta q\) and \(\delta_R\Sigma/\delta K=(-1)^{1-\epsilon_A}\delta_L\Sigma/\delta K\). Substitution yields, for \(X\) of either parity,

\[
\mathcal B_\Sigma X=(\Sigma,X)_{\rm BV}+D_0X
=\int d^4x\left[\Sigma_{K_W^a_\mu}X_{W^{a\mu}}+\Sigma_{W^{a\mu}}X_{K_{W\mu}^a}
+\Sigma_{K_\Phi}X_\Phi+\Sigma_\Phi X_{K_\Phi}
+\Sigma_{K_{\Phi^\dagger}}X_{\Phi^\dagger}+\Sigma_{\Phi^\dagger}X_{K_{\Phi^\dagger}}
+\Sigma_{L^a}X_{c^a}+\Sigma_{c^a}X_{L^a}+b^aX_{\bar c^a}\right].
\]

On the elementary variables this convention gives \(\mathcal B_\Sigma W=\Sigma_{K_W}\), \(\mathcal B_\Sigma K_W=\Sigma_W\), \(\mathcal B_\Sigma \Phi=\Sigma_{K_\Phi}\), \(\mathcal B_\Sigma K_\Phi=\Sigma_\Phi\), \(\mathcal B_\Sigma c=\Sigma_L\), \(\mathcal B_\Sigma L=\Sigma_c\), \(\mathcal B_\Sigma\bar c=b\), and \(\mathcal B_\Sigma b=0\). The coefficients remain on the left; this is the odd Hamiltonian derivation on arbitrary products. For example, if \(\Sigma=L^1c^2\), then \(\mathcal B_\Sigma(c^1c^3)=c^2c^3=(\mathcal B_\Sigma c^1)c^3-c^1(\mathcal B_\Sigma c^3)\), illustrating the graded Leibniz sign. Put \(D_0=\int d^4x\,b^a\delta_L/\delta\bar c^a\). For compactness, group the even canonical coordinates as \(x_i=(W,\Phi,\Phi^\dagger,L)\) and their odd partners as \(\theta_i=(K_W,K_\Phi,K_{\Phi^\dagger},c)\); the ghost pair is ordered \((L,c)\), as fixed by \(c^*=-L\). The Hamiltonian operator generated by the even functional \(\Sigma\) is \(X_\Sigma=\sum_i[\Sigma_{\theta_i}\partial_{x_i}+\Sigma_{x_i}\partial_{\theta_i}]\), with left derivatives and coefficients on the left. Its odd Hamiltonian is \(\mathfrak M=\sum_i\Sigma_{x_i}\Sigma_{\theta_i}=\tfrac12(\Sigma,\Sigma)_{\rm BV}\). Differentiate \(M\) and use equality of even Hessians and anticommutation of the odd \(\theta\)-derivatives. On each even coordinate \(x_j\),
\[
X_\Sigma^2x_j=\sum_i[\Sigma_{\theta_i}\partial_{x_i}\Sigma_{\theta_j}+\Sigma_{x_i}\partial_{\theta_i}\Sigma_{\theta_j}]
=-\partial_{\theta_j}\mathfrak M=X_{\mathfrak M}x_j.
\]
The first equality to the negative derivative follows by moving the two odd factors in the first term past each other; in the second term \(\partial_{\theta_i}\partial_{\theta_j}=-\partial_{\theta_j}\partial_{\theta_i}\). On each odd coordinate \(\theta_j\),
\[
X_\Sigma^2\theta_j=\sum_i[\Sigma_{\theta_i}\partial_{x_i}\Sigma_{x_j}+\Sigma_{x_i}\partial_{\theta_i}\Sigma_{x_j}]
=\partial_{x_j}\mathfrak M=X_{\mathfrak M}\theta_j,
\]
using \(\partial_{x_i}\Sigma_{x_j}=\partial_{x_j}\Sigma_{x_i}\) and commutation of \(\partial_{x_j}\) with \(\partial_{\theta_i}\). For odd \(\mathfrak M\), the canonical bracket gives \(X_{\mathfrak M}x_j=-\mathfrak M_{\theta_j}\) and \(X_{\mathfrak M}\theta_j=\mathfrak M_{x_j}\), explaining the signs. Since the square of an odd derivation is an even derivation, agreement on the elementary coordinates proves \(X_\Sigma^2=X_{\mathfrak M}\) on polynomials and local functionals; compact support or vanishing boundary variations justify the integrations by parts in the functional statement.

The remaining gauge-fixing differential is \(D_0=b^a\partial_{\bar c^a}\). It annihilates every \(x_i,\theta_i\); \(D_0\) commutes with the even-coordinate derivatives and anticommutes with the odd-coordinate derivatives. Coordinate by coordinate these relations give \(\{D_0,X_\Sigma\}x_j=-(D_0\Sigma)_{\theta_j}=X_{D_0\Sigma}x_j\) and \(\{D_0,X_\Sigma\}\theta_j=(D_0\Sigma)_{x_j}=X_{D_0\Sigma}\theta_j\), where the first sign uses that the Hamiltonian \(D_0\Sigma\) is odd. Both sides vanish on \(\bar c,b\). Also \(D_0^2=0\), because its odd second derivatives anticommute while \(b^a(x)b^b(y)\) is symmetric. Therefore
\[
\mathcal B_\Sigma^2=(X_\Sigma+D_0)^2=X_{\mathfrak M+D_0\Sigma}
=X_{\mathcal S(\Sigma)}=0.
\]
This proves nilpotency directly from the coordinate algebra and the classical Slavnov identity, including its \(b\,\delta_L/\delta\bar c\) term.

## One pure-gauge two-derivative counterterm component

Consider only a local quadratic polynomial in \(W\), with exactly two derivatives, no scalars, ghosts, or external sources, translation invariance, Lorentz invariance, parity evenness, invariance under global adjoint \(SU(2)\), and equality modulo integration by parts. Global adjoint invariance makes the rank-two color tensor proportional to \(\delta^{ab}\). This is one component, not a classification of every allowed dimension-four counterterm. Its most general Fourier kernel is

\[
X_2=\frac12\int\frac{d^4p}{(2\pi)^4}\,W_\mu^a(-p)
\left[a\,p^2\eta^{\mu\nu}+b\,p^\mu p^\nu\right]W_\nu^a(p).
\]

At quadratic order the BRST transformation is the free gauge variation \(s_0W_\mu^a=\partial_\mu c^a\). Varying \(X_2\), then integrating by parts, gives

\[
s_0X_2=-\int d^4x\,c^a\partial_\mu\left(a(-\Box)\eta^{\mu\nu}-b\,\partial^\mu\partial^\nu\right)W_\nu^a.
\]

In momentum space the coefficient contracted with \(p_\mu\) is \((a+b)p^2p^\nu\). Since \(c(p)\) and \(W_\nu(-p)\) are arbitrary, closure requires \(a+b=0\); conversely that condition makes the variation vanish. Thus the unique kernel in this declared component is

\[
K^{\mu\nu}(p)=a\left(p^2\eta^{\mu\nu}-p^\mu p^\nu\right),
\qquad
X_2=\frac a4\int d^4x\,F^{a,\rm lin}_{\mu\nu}F^{a,\rm lin\,\mu\nu},
\quad F^{a,\rm lin}_{\mu\nu}=\partial_\mu W^a_\nu-\partial_\nu W^a_\mu.
\]

This free, quadratic calculation alone would not prove non-Abelian closure. The full field strength is \(F^a_{\mu\nu}=\partial_\mu W^a_\nu-\partial_\nu W^a_\mu+g\epsilon^{abc}W^b_\mu W^c_\nu\). Direct substitution of \(sW=Dc\) and the Jacobi identity gives \(sF^a_{\mu\nu}=g\epsilon^{abc}F^b_{\mu\nu}c^c\). Therefore

\[
s\left(\frac z4\int d^4x\,F^a_{\mu\nu}F^{a\mu\nu}\right)
=\frac{zg}{2}\int d^4x\,\epsilon^{abc}F^a_{\mu\nu}F^{b\mu\nu}c^c=0,
\]

because \(F^a_{\mu\nu}F^{b\mu\nu}\) is symmetric in \(a,b\). Since the functional has no source dependence, the same substitution gives \(\mathcal B_\Sigma\Delta S=s\Delta S=0\). This proves that the gauge kinetic operator is one admissible BRST-closed counterterm direction. It does not prove that it is the only gauge-sector direction in a larger field/source basis, that every closed term is exact or parameter-renormalizable, that regulator breaking is local, or that the full model is all-orders stable.

## Review boundary

The derivation is classical and local. The source extension is the algebraic setup for the linearized identity; the quadratic-kernel argument is deliberately restricted to a parity-even pure-vector two-derivative component; \(F^2\) is shown closed, not shown to exhaust the full cohomology. Quantum restoration still needs locality/QAP, the full ghost-number-zero cohomology and anomaly analysis, and compatible counterterm stability hypotheses.
