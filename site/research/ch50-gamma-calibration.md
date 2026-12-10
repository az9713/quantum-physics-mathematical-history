# C50 gamma anisotropy: forward model and calibration limits

## Scope

The 1957 Wu et al. paper reports a gamma-ray anisotropy as an empirical indicator of the Co-60 nuclear orientation and gives an estimated polarization. Its p. 1414 was visually inspected, but the cited 1953 Ambler et al. cobalt-polarization paper is available here only as bibliographic metadata; its original pages were not acquired. This note derives the finite-spin and detector-response structure needed for a calibration, while leaving the cascade coefficients, historical apparatus response and numerical inversion unclaimed.

## Finite-spin population and orientation/alignment moments

For nuclear spin \(I=5\), let the axial spin density matrix in the \(J_z\) basis be

\[
\rho_x=\frac{1}{Z_5(x)}\sum_{m=-5}^{5}e^{xm}|m\rangle\langle m|,
\qquad
Z_5(x)=\sum_{m=-5}^{5}e^{xm}=\frac{\sinh(11x/2)}{\sinh(x/2)},
\]

where \(x\) is the dimensionless effective field-to-temperature parameter and the expression at \(x=0\) is its continuous limit \(Z_5(0)=11\). The vector orientation is

\[
P_5(x)=\frac{\langle J_z\rangle}{5\hbar}
=\frac{1}{5}\frac{d\log Z_5}{dx}
=\frac{1}{10}\left[11\coth\!\left(\frac{11x}{2}\right)-\coth\!\left(\frac{x}{2}\right)\right],
\]

with its continuous value at zero. Replacing \(m\) by \(-m\) in the finite sum shows \(P_5(-x)=-P_5(x)\).

Define two dimensionless even moments using explicit polynomials, so their normalization does not depend on a convention for statistical tensors:

\[
q_2(x)=\sum_{m=-5}^{5}p_m(x)\frac{3m^2-30}{45},
\qquad
q_4(x)=\sum_{m=-5}^{5}p_m(x)\frac{35m^4-875m^2+2520}{2520},
\quad p_m(x)=\frac{e^{xm}}{Z_5(x)}.
\]

Both brackets are even in \(m\), so direct substitution \(m\mapsto-m\) proves \(q_2(-x)=q_2(x)\) and \(q_4(-x)=q_4(x)\). At \(x=0\), the finite sums give \(q_2=q_4=0\); as \(|x|\to\infty\), both normalized polynomials approach one because the populations concentrate at \(m=\pm5\). Thus \(P_5\) is odd in the field parameter and its magnitude \(|P_5|\) is even; these rank-two/rank-four alignment indicators are even as well.

## Radiation and detector forward map

Let \(W_m(\Omega)\) be the photon probability density per solid angle for a specified nuclear substate \(m\), normalized by \(\int W_m(\Omega)\,d\Omega=1\), and including a specified gamma cascade and unobserved photon polarization. In the axially symmetric, parity-conserving, azimuth-averaged intensity model considered here, summing unresolved photon polarizations gives an even-Legendre expansion,

\[
W_x(\theta)=\frac{1}{4\pi}\left[1+\sum_{\substack{\ell\ge2\\\ell\text{ even}}}C_\ell(x)P_\ell(\cos\theta)\right],
\qquad
C_\ell(x)=\sum_{m=-5}^{5}p_m(x)c_{\ell m}.
\]

Here \(c_{\ell m}\) are the line- and cascade-specific radiation coefficients. If the substate response is invariant under reversal of the quantization axis, \(c_{\ell m}=c_{\ell,-m}\), then \(C_\ell(x)=C_\ell(-x)\). In a model with only rank-two and rank-four terms, one may parameterize \(C_2=a_2q_2\), \(C_4=a_4q_4\); this is a declared truncated model, not a source-verified Co-60 cascade calculation. The constants \(a_2,a_4\) encode transition multipolarities, cascade transfer, mixing and normalization.

For detector \(j\), let \(G_j\) be its live-time/gain factor, \(\epsilon_j(\Omega)\) its angular and energy response, and \(B_j\) its background. Expected counts are

\[
\Lambda_j(x)=B_j+G_j\int_{4\pi}\epsilon_j(\Omega)W_x(\theta)\,d\Omega
=B_j+G_j\left[K_{j0}+\sum_{\ell\ge2,\,\ell\,\mathrm{even}}C_\ell(x)K_{j\ell}\right],
\quad
K_{j\ell}=\frac{1}{4\pi}\int_{4\pi}\epsilon_j(\Omega)P_\ell(\cos\theta)\,d\Omega.
\]

For polar and equatorial counters, the measured ratio is \(r=\Lambda_{\rm pol}(x)/\Lambda_{\rm eq}(x)\). To infer \(|x|\), and therefore \(|P_5|\), one must know or calibrate the cascade coefficients \(c_{\ell m}\), energy-dependent detector responses \(\epsilon_j\), relative gains/live times, backgrounds, and the field/temperature dependence assumed by \(p_m(x)\). If the ratio is inferred from finite counts, its statistical likelihood and the uncertainty/covariance of those calibration inputs must also be propagated.

## Sign degeneracy and inference status

Under the stated even-rank response, \(r(x)=r(-x)\): gamma anisotropy can constrain the magnitude of the orientation parameter only. The sign of \(P_5\) requires an independent orientation reference, such as a documented field/hyperfine convention or a sign-sensitive beta asymmetry. This follows exactly from the evenness of the populations’ response coefficients and is not removed by collecting more counts with the same geometry.

The historical value \(P\approx0.6\) remains Wu et al.’s reported estimate. This note does not reconstruct that number, because the inspected p. 1414 does not itself provide the full transition/cascade response coefficients or enough detector-response data, and the 1953 cited source pages remain unavailable in the inspected source set. The next evidence needed is the original 1953 paper’s calibration derivation and parameters for the actual gamma lines, followed by the corresponding detector acceptance and count data. No missing coefficient is assigned an invented value.

## Executed finite-spin check

`ch50-gamma-calibration-check.py` evaluates the finite sums for \(P_5,q_2,q_4\), checks \(P_5(-x)=-P_5(x)\), \(q_k(-x)=q_k(x)\), and the zero-field and large-|x| limits on a symmetric test grid. The script verifies only the spin-statistical statements above; it does not fit a gamma anisotropy or reproduce the 1957 calibration.
