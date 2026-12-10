# Planck's 1927 light-quantum fluctuation argument: a quantitative reconstruction

**Status.** This is a modern reconstruction of the fluctuation formula invoked in Planck's three-page 1927 communication, not an equation derivation printed there. I read the complete German item in its page viewer (printed pp.529–531); it states the entropy/Boltzmann-probability route but gives no formula or calculation. The derivation below makes the missing statistical assumptions explicit. It neither proves Planck's 1927 interpretation nor derives a microscopic account of the correlations he says remain unexplained.

## 1. Inputs and conventions

Use ordinary frequency \(\nu\), spectral energy density \(\rho_\nu(T)\) per unit frequency and volume, and a narrow band \([\nu,\nu+d\nu]\) in a region of volume \(V\). Let \(E\) be the energy in that band, and write \(x=h\nu/(kT)\). Planck's 1927 paper invokes the radiation entropy and Boltzmann relation \(S=k\log W\), then asserts that the inferred fluctuation law has a term beyond the classical wave term. It does not provide the entropy function or the variance equation in this communication.

The reconstruction assumes a canonical equilibrium for the selected band (or a thermodynamic subregion in contact with a much larger radiation reservoir), differentiability of its partition function, and a continuum of cavity modes. The narrow-band expression is a density formula: it is obtained after the continuum-mode/thermodynamic limit, with terms of order \((d\nu)^2\) neglected. It is not a literal \(d\nu\to0\) limit at fixed finite cavity volume, where the modes are discrete and the expression is a sum. The canonical premise is an explicit modern assumption; it is not established by Planck's short text.

## 2. Exact canonical fluctuation identity

For any subsystem with partition function \(Z(\beta)=\sum_a e^{-\beta E_a}\), \(\beta=(kT)^{-1}\),
\[
\bar E=-\partial_\beta\log Z,\qquad
\operatorname{Var}(E)=\partial_\beta^2\log Z=-\partial_\beta\bar E
=kT^2\left(\frac{\partial\bar E}{\partial T}\right)_{V,\nu,d\nu}.
\tag{1}
\]
The first equality follows by differentiating the normalized canonical probabilities twice; no Gaussian approximation is involved. In the continuum-mode model, independent frequency bands have factorizing canonical partition functions (and additive log partition functions, mean energies, and variances). For a finite band \(B=[\nu,\nu+d\nu]\), \(\bar E=V\int_B\rho_{\nu'}(T)d\nu'\), so differentiating under this integral gives the exact band identity \(\operatorname{Var}(E)=VkT^2\int_B\partial_T\rho_{\nu'}(T)d\nu'\). Smoothness of \(\rho_{\nu'}\) and its temperature derivative then gives
\[
\operatorname{Var}(E)=VkT^2\,\partial_T\rho_\nu(T)\,d\nu+o(d\nu).
\tag{2}
\]

Insert the Planck spectral law,
\[
\rho_\nu(T)=\frac{8\pi h\nu^3}{c^3}\frac1{e^x-1},\qquad x=\frac{h\nu}{kT}.
\tag{3}
\]
Since \(\partial_T(e^x-1)^{-1}=x e^x/[T(e^x-1)^2]\), equations (2)–(3) give
\[
\operatorname{Var}(E)=Vd\nu\,\frac{8\pi h^2\nu^4}{c^3}
\frac{e^x}{(e^x-1)^2}+o(d\nu).
\tag{4}
\]
To separate the two terms, set \(A=8\pi h\nu^3/c^3\) and use \(\rho_\nu=A/(e^x-1)\):
\[
h\nu\rho_\nu+\frac{c^3}{8\pi\nu^2}\rho_\nu^2
=\frac{h\nu A}{e^x-1}+\frac{h\nu A}{(e^x-1)^2}
=h\nu A\frac{e^x}{(e^x-1)^2}.
\]
Thus
\[
\boxed{\operatorname{Var}(E)=Vd\nu\left[h\nu\rho_\nu+
\frac{c^3}{8\pi\nu^2}\rho_\nu^2\right]+o(d\nu).}
\tag{5}
\]
Equation (5) is the modern equilibrium fluctuation identity implied by (1) and (3) under the stated band/subsystem assumptions. The \(o(d\nu)\) reminder matters: a literal finite interval also includes smooth variation of \(\rho_\nu\) across the band, while the canonical band variance is additive over independent mode sets only under the canonical mode-factorization assumption.

## 3. Independent oscillator check and the two regimes

The density of transverse cavity modes per unit volume and frequency is \(g_\nu=8\pi\nu^2/c^3\). If, as an additional microscopic model, each mode is an independent harmonic oscillator with energies \(nh\nu\), its canonical occupation is geometric with mean \(\bar n=(e^x-1)^{-1}\) and variance \(\bar n(1+\bar n)\). One mode therefore has energy variance \((h\nu)^2\bar n(1+\bar n)\). Summing \(Vg_\nu d\nu\) modes gives
\[
Vg_\nu d\nu\,(h\nu)^2\bar n(1+\bar n)
=Vd\nu\left[h\nu\rho_\nu+
\frac{c^3}{8\pi\nu^2}\rho_\nu^2\right].
\tag{6}
\]
This cross-check reproduces (5), but it uses independent quantized mode oscillators. Planck's 1927 communication does not state this microscopic model, and his closing discussion expressly treats the required statistical dependence of light quanta as unresolved. Equation (6) must not be attributed to his argument as a derivation.

As an exact surrogate model, take an integer \(M\ge1\) of independent modes with the same frequency \(\nu\), and set \(q=e^{-x}\). The occupation in each mode is geometric, so the probability-generating function for total occupation \(N_\gamma\) is
\[
\mathbb E[z^{N_\gamma}]
=\left(\frac{1-q}{1-qz}\right)^M,
\qquad
\Pr(N_\gamma=n)=\binom{M+n-1}{n}(1-q)^M q^n.
\tag{6a}
\]
Thus \(\bar N_\gamma=Mq/(1-q)\) and \(\operatorname{Var}(N_\gamma)=Mq/(1-q)^2=\bar N_\gamma+\bar N_\gamma^2/M\). For \(E=h\nu N_\gamma\),
\[
\operatorname{Var}(E)=h\nu\,\bar E+\frac{\bar E^2}{M}.
\tag{6b}
\]
For a physical narrow band, using this result with \(M\simeq Vg_\nu d\nu\) and \(\bar E\simeq V\rho_\nu d\nu\) is a leading continuum/narrow-band approximation; the exact unequal-frequency band is instead a sum over its individual mode energies. By comparison, a Poisson model of statistically independent energy-\(h\nu\) quanta would give only \(\operatorname{Var}(E)=h\nu\bar E\). The extra term in this bosonic mode-counting model is a consequence of the geometric occupation statistics; it does not show that Planck's 1927 historical inference had this microscopic derivation, nor that the word “dependent” in his text maps exactly onto modern photon-counting terminology.

The linear term dominates in the Wien limit \(x\gg1\), where \(\rho_\nu\sim A e^{-x}\) and the quadratic term is smaller by \(e^{-x}\). The quadratic term dominates in the Rayleigh–Jeans limit \(x\ll1\): their ratio is
\[
\frac{(c^3/(8\pi\nu^2))\rho_\nu^2}{h\nu\rho_\nu}
=\frac1{e^x-1}\sim x^{-1}.
\tag{7}
\]
The high-temperature/long-wavelength part is the wave-like contribution; the low-density/short-wavelength part is the linear, corpuscle-like contribution in Einstein's historical reading. The algebra separates contributions to a variance. It does not establish that two independently existing physical mechanisms generate them.

## 4. Entropy-curvature route and its limitation

For a narrow band with a smooth microcanonical entropy \(S(E)\), a reservoir at temperature \(T\) assigns probability proportional to \(\exp[(S(E)-E/T)/k]\), after dropping constants independent of \(E\). At an equilibrium maximum \(E_0\), \(S'(E_0)=1/T\). A quadratic expansion gives
\[
\log P(E_0+\Delta E)=\text{constant}+
\frac{S''(E_0)}{2k}(\Delta E)^2+O((\Delta E)^3),
\quad \operatorname{Var}(E)\simeq-\frac{k}{S''(E_0)}=kT^2 C_V.
\tag{8}
\]
This is a local Gaussian/thermodynamic approximation, requiring a stable maximum \(S''<0\), sufficiently small relative fluctuations, and control of higher derivatives. It is not a derivation of an exact full probability law from the entropy alone. Nor does the exact canonical variance identity determine the local shape of the energy distribution: a second moment alone does not imply a Gaussian law. The saddle approximation is a separate large-system step.

## 5. Historical/source boundaries

Planck's *Die physikalische Realität der Lichtquanten* (\textit{Die Naturwissenschaften} 15 (1927), pp.529–531) invokes an energy-fluctuation argument from entropy and Boltzmann's relation, compares the quantum term against the wave term, and says an independent-light-quantum gas would omit the classical contribution. He then labels the correlations among light quanta an unresolved difficulty. The page images and complete extent/read status are recorded in `corpus-planck-luna-1927-light-quanta-source-read.md`; the short paper supplies no explicit equations (1)–(8) above.

Einstein's 1909 *Über die Entwicklung unserer Anschauungen über das Wesen und die Konstitution der Strahlung*, *Physikalische Zeitschrift* 10, no.22, pp.817–825, gives a separate radiation-pressure fluctuation discussion on printed pp.823–824. The public scan's text extraction was read around the formula, but no original page image was independently inspected in this pass, so this note does not quote or rely on its exact pressure equation. That paper is not the separate Einstein item *Zum gegenwärtigen Stande des Strahlungsproblems*, pp.185–193. A full source packet for the 1909 passage and a comparison of the 1927 German communication with its English Franklin Institute translation remain open.

This reconstruction supports a carefully bounded statement: Planck's 1927 entropy/probability appeal is consistent with the usual canonical variance law, and the Planck spectrum makes that law split into linear and quadratic spectral-density terms. Establishing that this is precisely the inference Planck intended, rather than a later canonical reconstruction, requires direct equation collation from the cited source chain and a comparison with Einstein's 1909 derivation. It supplies no mechanism for the non-Poisson correlations Planck explicitly leaves unexplained.
