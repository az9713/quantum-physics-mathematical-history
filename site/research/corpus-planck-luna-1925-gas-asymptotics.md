# Conditional asymptotics of Planck's 1925 monatomic-gas model (Luna)

Status: modern mathematical consequences of the model spectrum, not a reconstruction of every paper equation. The underlying spectrum and unit-weight assumption are checked at original p.51; the paper's selected general-weight discussion is source-reported in the audit, but its exact formulas are not yet collated. All statements below explicitly assume the displayed model. They do not attribute the derived asymptotic formulas to Planck.

Let

\[
u_n=C(n-\alpha)^{2/3},\qquad n=1,2,\ldots,\quad 0\leq\alpha\leq1,\quad C>0,
\]

and define the dimensionless inverse temperature \(\sigma=\beta C\), where \(\beta=(k_BT)^{-1}\). Assume independent molecules with unit level weights, so \(Z_N=Z_1^N\) and \(Z_1=\sum_{n\geq1}e^{-\sigma(n-\alpha)^{2/3}}\).

## Low-temperature asymptotics for unit weights

Put \(x_n=(n-\alpha)^{2/3}\), \(x_1=(1-\alpha)^{2/3}\), and \(\delta_n=x_n-x_1\). Then \(\delta_1=0\), and \(0<\delta_2<\delta_3<\cdots\). For \(\sigma\geq1\),

\[
\sum_{n\geq3}e^{-\sigma\delta_n}
=e^{-(\sigma-1)\delta_3}\sum_{n\geq3}e^{-\delta_3}e^{-(\delta_n-\delta_3)}e^{-(\sigma-1)(\delta_n-\delta_3)}
\leq e^{-(\sigma-1)\delta_3}\sum_{n\geq3}e^{-\delta_n}.
\]

The final series converges because \(\delta_n\sim n^{2/3}\). Thus the tail is \(O(e^{-\sigma\delta_3})\), with the fixed factor \(e^{\delta_3}\sum_{n\geq3}e^{-\delta_n}\) absorbed into the constant. Therefore

\[
Z_1=e^{-\sigma x_1}\left(1+e^{-\sigma\delta_2}+O(e^{-\sigma\delta_3})\right).
\]

For the mean energy, differentiate \(\log Z_1\), or divide the corresponding energy-weighted sum by \(Z_1\). The expansion of \(1/(1+y)\) contributes a second-order term at exponent \(2\delta_2\); consequently

\[
\frac{U}{N}=C x_1+C\delta_2e^{-\sigma\delta_2}
+O\!\left(Ce^{-\sigma\min(2\delta_2,\delta_3)}\right).
\]

The same ratio expansion applied to the second central moment gives

\[
\frac{\operatorname{Var}(U)}{N}=C^2\delta_2^2e^{-\sigma\delta_2}
+O\!\left(C^2e^{-\sigma\min(2\delta_2,\delta_3)}\right),
\qquad
\frac{C_V}{Nk_B}=\sigma^2\delta_2^2e^{-\sigma\delta_2}
+O\!\left(\sigma^2e^{-\sigma\min(2\delta_2,\delta_3)}\right).
\]

At \(\alpha=1\), \(x_1=0\), so this spectrum has a zero ground level; for \(\alpha<1\), the ground level is \(C(1-\alpha)^{2/3}>0\). In all cases the low-temperature heat capacity vanishes exponentially, while the mean tends to the model's ground energy. This is a consequence of the assumed spectrum, not evidence for a physical zero-point energy.

## General weights: conditional families, not Planck's unreconstructed choice

Let nonnegative statistical weights \(g_n\) be assigned to the same levels and assume \(g_1>0\). If the weighted partition sum converges, the same gap argument yields

Let \(j=\min\{n>1:g_n>0\}\), and, when one exists, let \(k=\min\{n>j:g_n>0\}\). Assuming these weights are finite, the first occupied excitation gives

\[
Z_g=e^{-\sigma x_1}\left(g_1+g_je^{-\sigma\delta_j}+O(e^{-\sigma\delta_k})\right),
\quad
\frac{U_g}{N}=Cx_1+C\frac{g_j}{g_1}\delta_je^{-\sigma\delta_j}
+O\!\left(Ce^{-\sigma\min(2\delta_j,\delta_k)}\right),
\]

when \(k\) exists. If \(j\) is the only excited level with nonzero weight, omit the \(e^{-\sigma\delta_k}\) tail and use error order \(O(Ce^{-2\sigma\delta_j})\). In particular, when \(g_2=0\), both the leading gap and the subsequent remainder are reindexed to occupied levels; one must not retain \(\delta_2\) or \(\delta_3\) in that formula. This low-temperature result depends on the first occupied gap and the ratio of its weight to the ground weight.

At high temperature the leading power is also sensitive to the growth of \(g_n\). If \(g_n\to g_\infty>0\), then a Riemann-sum limit with mesh \(\sigma^{3/2}\) gives

\[
\lim_{\sigma\to0^+}\sigma^{3/2}Z_g
=g_\infty\int_0^\infty e^{-x^{2/3}}\,dx
=g_\infty\frac{3\sqrt\pi}{4}.
\]

Thus asymptotically constant weights preserve the \(Z_1\propto T^{3/2}\) leading power. The mere condition \(g_n\to g_\infty\) does not determine the first finite-cell correction: its order and coefficient depend on how quickly the weights approach their limit.

More generally, if \(g_n\sim c n^\gamma\) for \(c>0\) and \(\gamma>-1\), the same scaled Riemann sum gives

\[
Z_g(\sigma)\sim c\frac{3}{2}\Gamma\!\left(\frac{3(\gamma+1)}{2}\right)
\sigma^{-3(\gamma+1)/2}.
\]

To see the coefficient, put \(x=\sigma^{3/2}n\); then \(n^\gamma=\sigma^{-3\gamma/2}x^\gamma\), and the sum is a Riemann sum of \(x^\gamma e^{-x^{2/3}}\). The integral converges exactly for \(\gamma>-1\) and equals \((3/2)\Gamma(3(\gamma+1)/2)\). Differentiating the leading logarithm, with a differentiable asymptotic remainder required for that operation, gives the conditional leading law

\[
\frac{U_g}{N}\sim\frac{3(\gamma+1)}{2}k_BT.
\]

For \(\gamma\ne0\) this is not the monatomic classical value. The calculation illustrates why unspecified level weights cannot be filled in by assumption: they can alter even the leading thermodynamic power. It does not identify Planck's particular constant-velocity-spacing proposal; the original §6 formula and its hypotheses must first be visually collated and separately reconstructed.

## Open obligations

- Check original 1925 pp.49–57 equation images against all displayed formulas before attaching equation numbers to this modern derivation.
- Read Planck's exact §6 weight prescription and reconstruct its counting function, partition sum, high-temperature limit, and physical assumptions. The generic \(g_n\) families above do not discharge this obligation.
- Compare Planck's original 1925 low-temperature statements, if any, and the Einstein dilute-gas equation at p.57 against their own primary pages.
- Obtain independent review of this conditional asymptotics note.
