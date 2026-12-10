# C50 source-specific apparatus reconstruction: Wu–Shaknov p. 136

## Purpose and source boundary

This note derives the contrast observable needed for a finite-acceptance reconstruction of the coincidence ratio in C. S. Wu and I. Shaknov, “The Angular Correlation of Scattered Annihilation Radiation,” *Physical Review* 77 (1950), 136, DOI [10.1103/PhysRev.77.136](https://doi.org/10.1103/PhysRev.77.136). The original printed p. 136 was visually inspected from the locally preserved issue scan `ch50-wu-shaknov-p136-original.png`.

The source reports a measured ratio 2.04 ± 0.08, explicitly calling ±0.08 the “probable mean error,” and a calculated ratio 2.00 for the actual geometry. It also reports the ideal maximum 2.85 at 82°. These are three different quantities: a measured ratio, a source-specific finite-geometry prediction, and an idealized maximum. The derivation below explains what the finite-geometry number constrains without claiming to reproduce an unpublished or underspecified integration.

## Local analyzer response

For a fixed phase-space point \(x\), let analyzer \(a\) have unpolarized coincidence weight \(w(x)\,d\Gamma\), analyzing power \(\mu_a(x)\), and analyzer azimuth \(\phi_a(x)\). Absorb the product of arm efficiencies and the differential source/scatter rate into \(w\geq0\). In the linear-polarization Stokes plane define

\[
\sigma(\phi)=\sigma_3\cos(2\phi)+\sigma_1\sin(2\phi),\qquad
E_a(x,\phi_a)=I-\mu_a(x)\sigma(\phi_a).
\]

For the ideal two-photon polarization state used in the chapter, choose the analyzer-angle convention so that

\[
\operatorname{Tr}\!\left[\rho\,\sigma(\phi_1)\otimes\sigma(\phi_2)\right]
=-\cos 2(\phi_1-\phi_2),\quad
\operatorname{Tr}\!\left[\rho\,\sigma(\phi_1)\otimes I\right]
=\operatorname{Tr}\!\left[\rho\,I\otimes\sigma(\phi_2)\right]=0.
\]

The coincidence density is therefore

\[
dC(x)=w(x)\,d\Gamma\,[1-\mu_1(x)\mu_2(x)\cos 2\Delta(x)],
\qquad \Delta(x)=\phi_1(x)-\phi_2(x).
\]

If the chosen “parallel” configuration puts the cosine at its maximum, define \(b(x)=\mu_1\mu_2\cos2\Delta\). Then

\[
C_\parallel=\int w(x)[1-b(x)]\,d\Gamma=A-B,
\quad
C_\perp=\int w(x)[1+b(x)]\,d\Gamma=A+B,
\]

where \(A=\int w\,d\Gamma\) and \(B=\int wb\,d\Gamma\). This representation allows the finite source, scatter locations, photon directions, attenuation, energy acceptance, finite counter solid angles, and position-dependent Compton analyzing powers to enter through \(x\), \(w\), and \(b\). The simple two-rate form assumes the 90°-rotated configuration changes the sign of the correlation term while leaving the unpolarized acceptance \(A\) unchanged. If the two settings have different acceptances or detector gains, their separately calibrated integrals must replace \(A\pm B\); the ratio formula below cannot then be used without those corrections.

Under that symmetry condition,

\[
R=\frac{C_\perp}{C_\parallel}=\frac{A+B}{A-B},
\qquad
\frac BA=\frac{R-1}{R+1}.
\]

For the paper’s geometry prediction \(R=2.00\), this gives \(B/A=1/3\). For its measured central value \(R=2.04\), the same model would give \(B/A=0.342105\); this is only an effective contrast extracted from the reported ratio and does not revise the source’s probable-mean-error convention.

## Constructive non-identifiability from one contrast

The ratio determines this one weighted moment, not the angular-acceptance function. This can be proved by constructing two distinct, strictly positive normalized angular densities that give the same moment. Let \(\varphi=2\Delta\) modulo \(2\pi\), let the product of the two arm analyzing powers be the constant \(\mu_1\mu_2=2/5\), and define

\[
g_{11}(\varphi)=\frac{(1+\cos\varphi)^{11}}{2\pi c_{11}},\quad
c_{11}=\frac{\binom{22}{11}}{2^{11}},\qquad
f_1(\varphi)=\frac{1}{22\pi}+\frac{10}{11}g_{11}(\varphi),\quad
f_2(\varphi)=f_1(\varphi)+\frac{\cos2\varphi}{44\pi}.
\]

The identity \(\frac1{2\pi}\int_0^{2\pi}(1+\cos\varphi)^n\,d\varphi=\binom{2n}{n}/2^n\) makes \(g_{11}\) normalized. Also \(\int\cos\varphi\,g_n(\varphi)\,d\varphi=n/(n+1)\), since \((1+\cos\varphi)g_n\) has normalization ratio \(c_{n+1}/c_n=(2n+1)/(n+1)\). Thus \(g_{11}\) has mean cosine \(11/12\), and the 10/11 mixture in \(f_1\) has mean cosine \(5/6\). The uniform component makes \(f_1\ge1/(22\pi)>0\); because the added second harmonic integrates to zero and has zero first cosine moment, \(f_2\) is normalized and has the same mean. Its lower bound is \(f_2\ge1/(22\pi)-1/(44\pi)=1/(44\pi)>0\). They are distinct because \(f_2-f_1\) is a nonzero second harmonic. Therefore

\[
\int_0^{2\pi}\cos\varphi\,f_1(\varphi)\,d\varphi
=\int_0^{2\pi}\cos\varphi\,f_2(\varphi)\,d\varphi=\frac{5}{6}.
\]

Thus each yields \(B/A=(2/5)(5/6)=1/3\) and the same \(R=2\), although the angular distributions differ. These are mathematical counterexamples to uniqueness, not models fitted to Wu and Shaknov’s apparatus. The arm product 2/5 respects \(0<\mu_1\mu_2<1\). The full experiment has still more unobserved variables—source position, photon direction, scattering location, attenuation path and detector response—so one reported ratio cannot identify their joint acceptance model. Independent response data or the authors’ detailed integration would be needed to recover it.

## What the point model can and cannot infer

If, as an extra approximation, the two arms have identical constant analyzing power \(\mu\), the geometry is a single fixed scattering plane, and no acceptance averaging reduces the modulation, then \(B/A=\mu^2\). The source’s 2.00 prediction would correspond to

\[
\mu_{\rm eff}=\sqrt{1/3}=0.577350\ldots.
\]

The point-scatter model in `ch50-wushaknov-model.csv` instead gives \(\mu(82^\circ)=0.69175839\ldots\), whose identical-arm ideal ratio is 2.83530929…. The difference is consistent with finite angular and spatial averaging lowering the effective correlation contrast, but the scalar \(\mu_{\rm eff}\) is not a reconstruction of their apparatus calculation. In the general integral, \(B/A\) is a weighted average of products and angular factors; it need not factor into two single-arm powers.

## Source constraints on an exact numerical reconstruction

Printed p. 136 supplies useful constraints: an active Cu-64 source in an 8 mm diameter by 8 mm long aluminum capsule; a 6 inch square lead block with a 3/4 inch channel; a beam spread below 3°; aluminum scatterers 3/8 inch in diameter and 1 inch long; approximately 40% absorption of annihilation radiation along the scatterer length; multiple scattering of the 90°-scattered radiation limited to below 15%; and a counter crystal subtending 43° at the location where 20% of the incident radiation had been absorbed. The authors call that location the “absorption midpoint” and give a mean scattering angle near 82°. They used four relative azimuths (0°, 90°, 180°, 270°), then exchanged which counter was fixed and rotated.

These summaries do not determine the integration variables’ distributions or the response functions. In particular, the page’s Fig. 1 is labeled schematic; the page does not tabulate the full counter positions and active volumes, the source’s spatial/radiation distribution, energy thresholds and efficiency versus direction, attenuation coefficients and paths for each ray, or the detailed multiple-scattering response. The measured 43° counter aperture and 20% absorption point do not specify those functions. A unique first-principles reproduction of 2.00 cannot be obtained from the inspected page alone. This is an information limit, not evidence that the authors’ calculation was wrong.

## Reproducible numerical check

The inversion \(B/A=(R-1)/(R+1)\) is algebraically exact for the stated symmetric-acceptance model. Direct substitution gives \((2-1)/(2+1)=1/3\) and \((2.04-1)/(2.04+1)=0.34210526315789475\). The equal-arm effective value is \(\sqrt{1/3}=0.5773502691896257\). The ideal point-scatter value and ratio are independently recorded in the executed C50 model manifest and CSV; no simulated finite geometry has been fitted to force agreement with 2.00.

## Remaining source obligation

To reproduce 2.00 rather than diagnose it, acquire a source that specifies the original finite-geometry integration or enough apparatus response data to construct \(w(x)\) and \(b(x)\), then implement and independently check the integral against 2.00. The original page and all parameters already visible there must remain the provenance baseline. Until that additional information is available, the result is a rigorously derived contrast inversion plus a documented non-identifiability boundary, not a completed apparatus reconstruction.
