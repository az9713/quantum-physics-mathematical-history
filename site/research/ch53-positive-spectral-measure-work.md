# C53 mixed spectral measures from smeared Hilbert vectors — candidate

## Hypotheses and claim

Work under the common invariant field domain, Hermiticity, translation covariance, invariant vacuum, product regularity, temperedness and positive-energy translation spectrum stated in the current C53 successor and B11.3a. Use a finite list of Hermitian field components \(X_1,\ldots,X_N\), including \(j^0,j^1,j^2,j^3,\Phi\). Their translation-reduced two-point distributions have forward Fourier-preimages \(T_{ij}\) by B11.3a. The intended conclusion is that every \(T_{ij}\) is a locally finite complex Radon measure of polynomial growth; the matrix measure is positive semidefinite and its mixed total variation is controlled by the diagonal measures. For the current–scalar vector, Lorentz covariance also forces its possible atom at \(p=0\) to vanish. This does **not** yet establish an invariant mass-shell disintegration or its orbit-density regularity; those remain separate hypotheses in C53.

## One positive matrix PVM measure

Choose a real even Schwartz Gaussian \(\rho\) on spacetime with strictly positive, nowhere-zero Fourier transform. Define the honest Hilbert vectors \(v_i=X_i(\rho)\Omega\), and the matrix of finite complex measures
\[
\mu_{ij}(B)=\langle v_i,E(B)v_j\rangle,\qquad B\text{ Borel}.
\]
For every vector of coefficients \(z\), \(\sum_{ij}\overline z_i\mu_{ij}(B)z_j=\|E(B)\sum_j z_jv_j\|^2\ge0\). Thus every diagonal \(\mu_{ii}\) is a finite positive measure and the matrix is Hermitian and positive on each Borel set. B11.3a's two-anchor calculation gives the distribution identity
\[
T_{ij}(p)=\frac{d\mu_{ij}(p)}{w(p)},\qquad w(p)=\widehat\rho(p)\widehat\rho(-p)=|\widehat\rho(p)|^2>0,
\]
where division means multiplication by \(1/w\) **only on compactly supported momentum tests**. The Gaussian is real and even in the declared Fourier convention; no global assertion that \(1/w\) is a Schwartz multiplier is made. This constructs locally finite complex measures \(M_{ij}\), with \(dM_{ij}=w^{-1}d\mu_{ij}\), whose distributional action agrees with \(T_{ij}\) on compact tests. Their support lies in the closed forward cone. For each Borel set of compact closure, the same matrix positivity follows by integrating the positive matrix measure against the positive bounded function \(1/w\). Countable exhaustion extends this statement locally.

For a compact Borel set \(B\), the mixed variation obeys
\[
|M_{ij}|(B)\le\sqrt{M_{ii}(B)M_{jj}(B)}.
\]
Indeed, for every finite measurable partition \(B=\coprod_\alpha B_\alpha\), the projection Cauchy–Schwarz inequality gives \(|M_{ij}(B_\alpha)|\le\sqrt{M_{ii}(B_\alpha)M_{jj}(B_\alpha)}\); finite-sum Cauchy–Schwarz bounds the sum of these moduli by the displayed right side. Take the supremum over partitions. No projection is commuted through an unbounded field.

## Temperedness supplies polynomial growth

The positive diagonal measures represent the already tempered distributions \(T_{ii}\). Choose a fixed nonnegative \(\chi\in C_c^\infty(\mathbb R^4)\) equal to one on the Euclidean unit ball, and set \(\chi_R(p)=\chi(p/R)\) for \(R\ge1\). Positivity gives
\[
M_{ii}(\{|p|\le R\})\le\langle T_{ii},\chi_R\rangle\le C(1+R)^N,
\]
because every one of the finitely many Schwartz seminorms in the tempered bound grows at most polynomially with \(R\). Mixed total variation on the same ball is bounded by the geometric mean of two such diagonal bounds, and hence also grows at most polynomially. These estimates justify extending each locally constructed measure to its original tempered-distribution action using expanding smooth cutoffs. In particular positivity of the matrix prevents derivatives of a point delta from appearing as independent spectral terms.

## The current–scalar atom at the origin

For \(M^\mu=M_{j^\mu,\Phi}\), Lorentz covariance makes its atom \(M^\mu(\{0\})\) an invariant four-vector, because every proper orthochronous Lorentz transformation fixes \(p=0\). Rotations force its spatial components to zero and a boost forces its remaining time component to zero. Thus this mixed vector measure has no point mass at \(p=0\). Since it is a measure, there are no derivatives of a delta there either. This argument does not require uniqueness of the vacuum: it uses only the stated vacuum invariance and covariant field transformation.

## Scope and review gate

This is a proof candidate, not yet accepted. It removes local measure existence, polynomial-growth and zero-momentum exceptional terms only for the stated positive-metric, Hermitian current–scalar class with product regularity and Lorentz covariance. It does not remove C53's additional orbit disintegration and absolute-continuity hypotheses, prove an isolated Goldstone particle, or construct an interacting model. Independent review should check the precise identification of the anchor-weighted PVM measure with \(T_{ij}\), complex-measure variation on compact Borel sets, tempered growth estimate, Lorentz covariance of the atom, and any hidden assumption about noncompact Gaussian smearing.
