# Field-first to functional joint spectral support — proof candidate

## Exact hypotheses and target

Inner products are conjugate-linear in the first slot and linear in the second.

Use Minkowski space with (p\cdot x=p^0x^0-\mathbf p\cdot\mathbf x), (C=\overline V_+), and the ordered differences \(\xi_j=x_j-x_{j+1}\). Let a Hilbert space carry a strongly continuous unitary translation representation \(U(a)=\int_C e^{ip\cdot a}\,dE(p)\), with invariant unit vacuum \(\Omega\). The joint spectral theorem for \(\mathbb R^4\) is the explicitly declared analytic baseline. A finite set of operator-valued tempered fields and their adjoints acts on a common dense domain \(\mathcal D\), invariant under all smeared fields and translations, containing \(\Omega\), with \(U(a)\phi_a(f)U(a)^{-1}=\phi_a(f_a)\), where \(f_a(x)=f(x-a)\). The adjoint identity holds on \(\mathcal D\); no equality of operator-adjoint domains is assumed.

The domain assumptions alone do **not** justify arbitrary products of point fields or arbitrary Schwartz kernels. Require the standard Wightman product regularity explicitly: for every ordered label list, the multilinear map of smeared fields applied to \(\Omega\) extends continuously from simple tensors to a Hilbert-valued tempered distribution \(V_n:\mathcal S(\mathbb R^{4n})\to\mathcal H\), compatible with the iterated products on simple tensors; the vacuum expectation products are the corresponding tempered distributions. This is a regularity/domain hypothesis, not a spectral-support hypothesis. No spectral projection is assumed to preserve \(\mathcal D\).

The target is that the translation-reduced Wightman distribution \(w_n(\xi_1,\dots,\xi_{n-1})\) has inverse Fourier transform supported in \(C^{n-1}\), in B11's convention \(w_n=\mathcal F T_n\), \(\mathcal F T_n(\xi)=\langle T_n(p),e^{-i\sum p_j\cdot\xi_j}\rangle\). This is a derived implication, not the assumption that the support is already known. For \(n=0,1\), there are no relative momenta.

## Translation reduction without point-field restriction

Translation covariance and vacuum invariance make \(W_n\) invariant under common translations of its \(n\) arguments. In the invertible coordinates \((s,\xi_1,\ldots,\xi_{n-1})\), with \(s=x_n\), a translation-invariant tempered distribution is independent of \(s\): differentiating its invariance gives zero derivatives in each \(s\)-direction. For completeness, if a Schwartz test in \(s\) has zero integral, write it as a sum of Schwartz derivatives by successive one-dimensional antiderivatives after subtracting a fixed unit-integral Gaussian; integration by parts shows a derivative-zero distribution annihilates it. Thus \(W_n\) is the pullback of a unique tempered relative distribution \(w_n\) times Lebesgue measure in \(s\). The same statement follows by a Fourier transform in \(s\): the translation invariance forces the total-frequency distribution to be a multiple of \(\delta\), not its derivatives. The Gaussian construction makes the regularity and uniqueness explicit.

## One junction: smearing both block anchors

Fix \(1\le j<n\). Do not evaluate a field at a fixed spacetime point. Let \(h(\xi_1,\ldots,\xi_{j-1})\) and \(g(\xi_{j+1},\ldots,\xi_{n-1})\) be arbitrary Schwartz tests; if a block consists of one field, interpret its internal test as the scalar 1. Choose a real even Schwartz Gaussian \(\rho\) on \(\mathbb R^4\) whose Fourier transform is strictly positive everywhere. Smear the complete left block in its final point \(u=x_j\) with \(\rho(u)h\), and the complete right block in its initial point \(v=x_{j+1}\) with \(\rho(v)g\). The linear changes from \((u,\xi_1,\ldots,\xi_{j-1})\) and \((v,\xi_{j+1},\ldots,\xi_{n-1})\) to the corresponding absolute field coordinates are invertible. Consequently both full block kernels are Schwartz, and the product-regularity hypothesis defines vectors \(A_{h,\rho},B_{g,\rho}\in\mathcal H\); reverse and adjoint the left labels and conjugate its kernel when constructing the bra.

Translate the right block by \(a\). Covariance and vacuum invariance then give, as a tempered distribution in \(a\),

\[
M_{h,g}(a)=\langle A_{h,\rho},U(a)B_{g,\rho}\rangle
 =\int du\,dv\,\rho(u)\rho(v)\,w_{h,g}(u-v-a),
\]

where \(w_{h,g}\) denotes the distribution obtained by smearing every internal relative variable of \(w_n\) by \(h\) and \(g\). This formula is shorthand for the fully smeared distributional pairing; it is justified first on tensor-product Schwartz kernels and then by continuity. The sign \(u-v-a\) follows from \(x_j=u\), \(x_{j+1}=v+a\). The joint spectral theorem expresses the left side as a finite complex measure \(\langle A_{h,\rho},E(dp)B_{g,\rho}\rangle\) supported in \(C\), with phase \(e^{ip\cdot a}\). Fourier transformation in \(a\) therefore has support in \(C\).

Let \(T_{h,g}=\mathcal F^{-1}w_{h,g}\). Fourier transforming the right side in \(a\), with all \((2\pi)^4\) factors fixed by the stated convention, gives \((2\pi)^4\widehat\rho(p)\widehat\rho(-p)T_{h,g}(p)\). The product is smooth and nowhere zero. If \(\chi\in C_c^\infty(C^c)\), then \(\chi/[\widehat\rho(p)\widehat\rho(-p)]\) is a smooth compactly supported test, so the vanishing of the Fourier transform of \(M\) on \(C^c\) implies \(\langle T_{h,g},\chi\rangle=0\). Thus the \(j\)-th relative momentum has support in \(C\) after arbitrary internal block smearings. The nonzero Gaussian factor is essential: it removes the need to restrict a distribution to an unsmeared anchor point.

## Joint support, not just individual statements

Apply the previous conclusion to every junction. For a compactly supported momentum test in the complement of \(C^{n-1}\), its compact support is covered by finitely many product rectangles, each with one factor disjoint from \(C\). A smooth partition of unity reduces to tests in those rectangles. On each rectangle, cutoff Fourier-series approximations are finite sums of tensor products converging in the test-function topology; choose each cutoff supported in the corresponding rectangle and equal to one near the partition piece. The preceding junction result annihilates each tensor term, and continuity passes to the limit. Therefore \(\operatorname{supp}T_n\subset C^{n-1}\). For a general Schwartz test vanishing near the closed cone product, first insert expanding compact cutoffs and pass to the Schwartz limit.

## Boundaries and checks still required

The proof uses product regularity and vector-valued Schwartz continuity as explicit field-first hypotheses. A common invariant dense domain and individual temperedness alone are not silently treated as proving that regularity. The exact signs and normalizations, translation-reduction lemma, test-kernel density and complex-conjugation conventions await independent scrutiny; in particular, the \((2\pi)^4\) coefficient above must be checked against B11's distribution transform convention. No interacting model, Wightman reconstruction converse, or spectral-projection domain invariance is claimed. The proposed result applies to all finite ordered field lists under these hypotheses and would justify, rather than stipulate, the B11 functional spectral postulate for that field-first class.
