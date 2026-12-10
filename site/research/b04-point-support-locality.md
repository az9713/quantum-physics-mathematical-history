# Point-supported distributions and the degree of a local ambiguity

Root proof component for B04/B12/C61. Author derivation, independent review pending. It proves a distribution-theoretic implication. It does **not** prove that a Slavnov breaking has point/diagonal support or that a forest prescription satisfies a Ward identity.

## 1. Finite order on a compact set

Use the usual test-function space \(D(\mathbb R^n)=C_c^\infty(\mathbb R^n)\). A distribution is a continuous linear functional. On tests with support in a fixed compact set \(K\), continuity implies constants \(C,M\) such that

\[
 |u(f)|\leq C\max_{|\beta|\leq M}\|\partial^\beta f\|_\infty.
 \tag{PS.1}
\]

Here is the precise deduction: continuity at zero gives a neighborhood described by finitely many derivative-seminorm bounds on which \(|u(f)|\leq1\). Enlarge the largest derivative index to \(M\) and shrink the bounds to their positive minimum \(\eta\). For nonzero seminorm \(p_M(f)\), apply that bound to \(\eta f/[2p_M(f)]\), then rescale to get (PS.1). If \(p_M(f)=0\), \(f=0\), since the zeroth derivative is included. No global finite-order assertion is being assumed.

## 2. A distribution supported at one point is a finite delta jet

**Theorem.** If \(\operatorname{supp}u\subset\{0\}\), there are finitely many constants \(a_\alpha\) such that

\[
 u=\sum_{|\alpha|\leq M}a_\alpha\partial^\alpha\delta_0.
 \tag{PS.2}
\]

**Proof.** Choose a compactly supported smooth \(\chi\) which is one near zero and supported in a fixed ball \(K\); (PS.1) supplies \(M\) on that ball. Write \(\chi_\varepsilon(x)=\chi(x/\varepsilon)\). For any test \(f\), \(f-\chi_\varepsilon f\) vanishes on a neighborhood of zero. The support hypothesis gives \(u(f)=u(\chi_\varepsilon f)\).

First suppose \(\partial^\alpha f(0)=0\) for all \(|\alpha|\leq M\). Taylor's theorem applied to \(\partial^\nu f\) on a fixed small ball gives

\[
 |\partial^\nu f(x)|\leq C_f |x|^{M+1-|\nu|}
 \qquad(|\nu|\leq M).
 \tag{PS.3}
\]

The constant is finite because the derivatives of order \(M+1\) are bounded there. For \(|\beta|\leq M\), Leibniz gives

\[
\partial^\beta(\chi_\varepsilon f)
=\sum_{\gamma\leq\beta}{\beta\choose\gamma}
 \varepsilon^{-|\gamma|}
 (\partial^\gamma\chi)(x/\varepsilon)
 \partial^{\beta-\gamma}f(x).
\tag{PS.4}
\]

Every summand is supported in a ball of radius \(R\varepsilon\). In that ball (PS.3) bounds it by a constant times
\(\varepsilon^{-|\gamma|}\varepsilon^{M+1-|\beta|+|\gamma|}
=\varepsilon^{M+1-|\beta|}\).
For \(0<\varepsilon\leq1\) this is at most a constant times \(\varepsilon\). There are finitely many indices; (PS.1) therefore implies \(|u(f)|\leq C'\varepsilon\), whence \(u(f)=0\).

For arbitrary \(f\), put \(P_M f(x)=\sum_{|\alpha|\leq M}x^\alpha\partial^\alpha f(0)/\alpha!\). All derivatives through order \(M\) of \(f-\chi P_M f\) vanish at zero. The preceding argument yields

\[
u(f)=\sum_{|\alpha|\leq M}
u\left(\frac{\chi x^\alpha}{\alpha!}\right)\partial^\alpha f(0).
\tag{PS.5}
\]

Since \((\partial^\alpha\delta_0)(f)=(-1)^{|\alpha|}\partial^\alpha f(0)\), take
\(a_\alpha=(-1)^{|\alpha|}u(\chi x^\alpha/\alpha!)\). This proves (PS.2).

The coefficients are unique: test against \(\chi x^\beta/\beta!\), whose derivatives at zero through the finite order are zero except for \(\alpha=\beta\). They do not depend on the chosen cutoff, since they represent the same functional on every test. ∎

## 3. Scaling degree bounds the derivative order

Define the pullback under dilation by

\[
u_\lambda(f):=\lambda^{-n}u(f(\,\cdot\,/\lambda)),
\qquad \lambda>0.
\tag{PS.6}
\]

For an ordinary locally integrable function this is the distribution of \(u(\lambda x)\), by the change of variables \(x=\lambda y\). Define

\[
\operatorname{sd}_0u=
\inf\{\omega\in\mathbb R:
 \lambda^\omega u_\lambda\longrightarrow0
 \text{ in }D' \text{ as }\lambda\downarrow0\}.
\tag{PS.7}
\]

For the zero distribution set the infimum to \(-\infty\).
Direct testing gives

\[
(\partial^\alpha\delta_0)_\lambda
=\lambda^{-n-|\alpha|}\partial^\alpha\delta_0.
\tag{PS.8}
\]

If \(u\neq0\) has the expansion (PS.2) and the largest nonzero order is \(m\), then \(\lambda^\omega u_\lambda\to0\) for \(\omega>n+m\), because every term has a positive remaining power. Conversely choose a multi-index \(\alpha\) of order \(m\) with \(a_\alpha\neq0\) and test against \(\chi x^\alpha/\alpha!\). This isolates the single nonzero term proportional to \(\lambda^{\omega-n-m}\). It does not tend to zero when \(\omega\leq n+m\). Hence

\[
\operatorname{sd}_0u=n+m.
\tag{PS.9}
\]

This argument rules out a supposed cancellation among highest-order delta derivatives rather than assuming none.

## 4. Ambiguity between two extensions

Let \(t\) be a distribution on \(\mathbb R^n\setminus\{0\}\). Suppose \(T_1,T_2\) extend it to \(\mathbb R^n\), and each has scaling degree at most a finite \(s\). Their difference \(w=T_1-T_2\) vanishes on every test supported away from zero, so \(\operatorname{supp}w\subset\{0\}\). For every \(\omega>s\), both \(\lambda^\omega (T_i)_\lambda\) tend to zero; their difference does too. Thus \(\operatorname{sd}w\leq s\).

Apply (PS.2) and (PS.9). If \(s<n\), a nonzero difference would have scaling degree at least \(n\), a contradiction; the extension is unique if it exists. If \(s\geq n\), then

\[
 T_1-T_2=
 \sum_{|\alpha|\leq\lfloor s-n\rfloor}
 a_\alpha\partial^\alpha\delta_0.
 \tag{PS.10}
\]

The argument proves ambiguity and uniqueness, not existence of a scaling-degree-preserving extension. In particular it does not infer existence from a superficial power count.

## 5. Fourier and diagonal meanings

With \(\widehat f(p)=\int e^{-ipx}f(x)d^nx\), distributional duality gives
\(\widehat{\partial^\alpha\delta_0}=(ip)^\alpha\). This follows by applying the distribution to the exponential kernel, or by the proved Fourier derivative rule. Thus the ambiguity (PS.10) is exactly a polynomial in momenta of degree at most \(\lfloor s-n\rfloor\).

For a translation-invariant numerical \(N\)-point coefficient use relative variables \(y_j=x_j-x_N\), \(j=1,\ldots,N-1\). The total diagonal is \(y_1=\cdots=y_{N-1}=0\) in dimension \(n=d(N-1)\). If a numerical breaking is already proved to have support there and bounded scaling degree, (PS.10) converts that support statement into a finite polynomial counterterm in the \(N-1\) independent relative momenta.

Neither translation invariance nor dimensional analysis establishes that support premise. A proof of a QAP must still show that its combined renormalized breaking vanishes off the total diagonal, including partial-coincidence configurations, and must derive the relevant degree bound. For fields/ghosts/sources the algebra and its signs also require a separate argument. This lemma supplies one exact distributional step, not those additional physical conclusions.
