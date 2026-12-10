# Independent review — C53 positive spectral-measure lemma

**Reviewed artifact:** `book/research/ch53-positive-spectral-measure-work.md`  
**Exact SHA-256:** `c5fb21ccb5b4548d50e77640fd1a3f5f749855d2e0b5e723a109e961bd7f3214`  
**Reviewer:** Luna, independent mathematical review  
**Disposition:** Bounded PASS for the stated finite-component Hermitian class, conditional on the field-first hypotheses and B11.3a. This is a research-note theorem check, not a transfer to the C53 chapter or verification of Goldstone’s 1961 calculation.

## Independent derivation and findings

Let (X_i(ho)Omega=v_i), with the common invariant-domain and product-regularity assumptions that make these Schwartz-smeared Hilbert vectors well-defined. The joint PVM gives

\[
\mu_{ij}(B)=\langle v_i,E(B)v_j\rangle.
\]

For any finite coefficient vector (z), (z^*\mu(B)z=\|E(B)\sum_jz_jv_j\|^2\ge0). Each diagonal measure is finite; the matrix is Hermitian and positive on every Borel set. Its mixed entries are complex measures, not positive measures.

The B11.3a two-anchor identity is consistent with the declared convention (inner product conjugate-linear in the first slot, (U(a)=\int e^{ip\cdot a}E(dp)), and (w(\xi)=\int e^{-ip\cdot\xi}T(dp))). The anchor separation (u-v-a) contributes (e^{+ip\cdot a}\widehat\rho(p)\widehat\rho(-p)). Fourier transforming in (a) produces the same ((2\pi)^4) on the finite-PVM-measure side and on the weighted distribution side, so it cancels: (d\mu_{ij}=w(p)T_{ij}(dp)), with (w=|\widehat\rho|^2>0). The candidate’s normalization (T_{ij}=w^{-1}\mu_{ij}) is therefore correct.

Because (w) is smooth and strictly positive, (w^{-1}) is bounded on every compact set. Thus (dM_{ij}=w^{-1}d\mu_{ij}) defines a locally finite Radon matrix measure, and (M_{ij}=T_{ij}) on compactly supported tests. The candidate uses no global Schwartz-multiplier property of (1/w), and none is needed. Support in the closed forward cone transfers from (T_{ij}) to (M_{ij}) by this local equality. For every relatively compact Borel set, integrating the positive matrix measure (mu) against the positive bounded weight (1/w) preserves matrix positivity.

For compact Borel (B), positivity gives 
\(|M_{ij}(B_\alpha)|\le[M_{ii}(B_\alpha)M_{jj}(B_\alpha)]^{1/2}\) on every finite measurable partition (B=\coprod_\alpha B_\alpha). Summing and applying finite-dimensional Cauchy–Schwarz, then taking the supremum over partitions, proves

\[
|M_{ij}|(B)\le[M_{ii}(B)M_{jj}(B)]^{1/2}.
\]

The argument is legitimate for the partition pieces because their closures remain inside the compact closure of (B), where (1/w) is bounded.

The polynomial-growth step is sound. If χ is nonnegative, compactly supported, and equals one on the unit ball, then χ_R(p)=χ(p/R) majorizes the indicator of | p |≤R. Local equality to (T_{ii}) and positivity yield
\(M_{ii}(B_R)\le\langle T_{ii},\chi_R\rangle\). A tempered-distribution seminorm bound makes the right side polynomial in (R). The mixed-variation inequality gives the same type of growth for (M_{ij}). Consequently integration against Schwartz tests converges absolutely; smooth expanding cutoffs converge both in the Schwartz topology for (T_{ij}) and by dominated convergence for (M_{ij}). This proves that the global tempered distribution is the measure (M_{ij}), rather than a measure plus an independent derivative-of-delta term.

Finally, Lorentz covariance belongs to the original (T_{j^\mu,\Phi}), not to the chosen non-Lorentz-invariant Gaussian anchor. Since (M=T) as distributions and measures, the resulting measure inherits that covariance. The atom at the Lorentz-fixed point (p=0) must then be an invariant complex four-vector. Rotations set its spatial components to zero; a boost then sets its time component to zero. Local finiteness excludes derivatives of a delta once the object is a measure.

## Assumptions and limits

No hidden global division assumption or spectral-projection-through-field operation was found. The proof does require the stated common-domain and product-regularity hypotheses for noncompact Schwartz smearing, Hermitian field components, a positive Hilbert-space metric, a joint translation PVM with forward spectrum, tempered vacuum matrix elements, and Lorentz covariance for the current–scalar atom. These are substantive inputs and are not consequences of the Gaussian construction.

The result establishes local measure existence, polynomial growth, mixed-measure variation control, and absence of the current–scalar zero-momentum vector atom for this class. It does not prove shell/orbit disintegration, conditional absolute continuity, an isolated Goldstone pole, a model’s existence, or the original 1961 paper’s derivation. Those limits in the candidate are appropriate.

No numerical or browser check is relevant to this measure-theoretic lemma; the finding is an analytic proof audit of the exact note hash above.
