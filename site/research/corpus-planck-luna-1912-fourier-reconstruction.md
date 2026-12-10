# Planck 1912 §3: Fourier absorption and the scope of equation (18)

Status: author reconstruction from the complete inspected *Annalen* article, pp.646–650 (printed pp.646–650; equations (4)–(18)). It supplies a rigorous modern long-time ensemble version of Planck’s resonant absorption coefficient. It does not turn his deterministic finite Fourier-series estimates into exact identities for arbitrary cavity fields.

## Source and exact boundary

Max Planck, “Über die Begründung des Gesetzes der schwarzen Strahlung,” *Annalen der Physik*, fourth series 37 (continuous vol.342, 1912), pp.642–656. The source is the complete Princeton-hosted scan `corpus-planck-luna-1912-annalen.pdf`, SHA-256 `DF95B5EECCEE794B6348520590CE85D398B889D8BCE085D446F960CD0244F1CC`; all fifteen original article page images were inspected. This note rechecks printed pp.646–650 and the preceding oscillator equation. The distinct 1912 DPG communication is not used.

Planck starts from an oscillator reset to zero displacement and velocity after emission. His (4), obtained by omitting the radiation-reaction third-derivative term from (2), is `K f+L f̈=E_z`; set `x=f` and `ω₀²=K/L` to obtain the classical driven oscillator equation used below. His (5) is a long-period Fourier expansion of the exciting field, (6) the spacing `Δω=2π/ℨ`, and (7)–(8) its initially-rest solution. His (10) expresses absorbed work as the time integral of exciting field times oscillator velocity. Equations (11)–(12) expand that work and pass from a dense discrete spectrum to an angular-frequency integral. On pp.648–650, he separates regular terms `J₁`, mixed oscillatory terms `J₂`, and the resonant kernel `J₃`. He estimates `J₁` as order one, asserts the oscillatory `J₂` is negligible, isolates a narrow window around `ω₀` for `J₃`, and replaces the nearby squared Fourier amplitudes by their local mean. With his spectral-intensity definition (17), this gives (18), `dU/dt = 𝔖₀/(4L)`.

The printed argument invokes “irregular” Fourier coefficients but does not state a probability law, decorrelation condition, regularity norm, or error bound for the discarded cross-products. Its passage to a continuum is also a joint idealization: the Fourier base period `ℨ` must be much longer than the observation interval while the frequency mesh becomes dense. Thus (18) is a coarse-grained long-time result of the source’s model, not an exact finite-time statement for an arbitrary fixed field.

## Exact finite-time response identity

For a real forcing field `E(t)`, write the classical equation as
\[
\ddot x+\omega_0^2x=E(t)/L,\qquad x(0)=\dot x(0)=0,
\]
with oscillator energy `U=L(\dot x^2+\omega_0^2x^2)/2`. The retarded solution is
\[
x(T)=\frac{1}{L\omega_0}\int_0^T E(s)\sin(\omega_0(T-s))\,ds,
\qquad
\dot x(T)=\frac1L\int_0^T E(s)\cos(\omega_0(T-s))\,ds.
\]
Squaring and adding, with the sine and cosine integrals as the imaginary and real parts of one Fourier integral, gives the exact identity
\[
U(T)=\frac{1}{2L}\left|\int_0^T E(s)e^{-i\omega_0s}\,ds\right|^2. \tag{F1}
\]
This is equivalent to work balance `U(T)=∫₀ᵀ E(t)\dot x(t)dt`; it is not an asymptotic approximation.

## Stationary spectral reconstruction of (18)

Assume now a mean-zero, real, wide-sense stationary field whose covariance has an absolutely continuous one-sided angular-frequency spectrum:
\[
C(u):=\mathbb E[E(t+u)E(t)]=\int_0^\infty S_\omega(\omega)\cos(\omega u)\,d\omega.
\]
Assume `S_ω` is integrable and continuous at `ω₀>0`. Define the corresponding one-sided spectrum per ordinary frequency `ν=ω/(2π)` by `𝔖_ν(ν)=2πS_ω(2πν)`; then `C(0)=∫₀∞𝔖_ν(ν)dν`, the same mean-square convention as Planck’s (17). Taking expectations in (F1) and using stationarity gives
\[
\frac{\mathbb E U(T)}T=\frac1{2L}\int_0^\infty S_\omega(\omega)\,K_T(\omega)\,d\omega,
\quad
K_T(\omega)=\frac1T\int_{-T}^T(T-|u|)\cos(\omega u)\cos(\omega_0u)\,du.
\]
Set `F_T(a)=T^{-1}∫_{−T}^T(T−|u|)cos(au)du = T sinc²(aT/2)`, with `sinc z=sin(z)/z`. Then
\[
K_T(\omega)=\tfrac12F_T(\omega-\omega_0)+\tfrac12F_T(\omega+\omega_0).
\]
The kernels `F_T` are nonnegative, have integral `2π` on the real line, and form an approximate identity: their mass outside any fixed neighborhood of zero tends to zero, since `F_T(a)≤4/(Ta²)`. Therefore, for the first term, continuity and local boundedness of `S_ω` at `ω₀` give
\[
\int_0^\infty S_\omega(\omega)\tfrac12F_T(\omega-\omega_0)d\omega\longrightarrow \pi S_\omega(\omega_0).
\]
The second term tends to zero: `ω+ω₀≥ω₀`, so `F_T(ω+ω₀)≤4/(Tω₀²)` and its integral is bounded by `2\|S_\omega\|_1/(T\omega_0^2)`. Consequently
\[
\lim_{T\to\infty}\frac{\mathbb E U(T)}T
=\frac{\pi}{2L}S_\omega(\omega_0)
=\frac{\mathfrak S_\nu(\nu_0)}{4L},\qquad \nu_0=\omega_0/(2\pi). \tag{F2}
\]
This is Planck’s coefficient (18), proved as a long-time ensemble-mean absorption rate under a stationary continuous-spectrum hypothesis. It neither states that an individual trajectory absorbs at a deterministic constant rate nor derives the stationary spectrum from mechanics.

## Relation to Planck’s `J₁`, `J₂`, `J₃`

For one Fourier component, Planck’s (7)–(8) are the same retarded oscillator response used in (F1). His `J₃` contains the resonant squared kernel. The elementary limit
\[
\frac1T\int_0^\infty f(\omega)\frac{\sin^2((\omega-\omega_0)T/2)}{(\omega-\omega_0)^2}d\omega
\longrightarrow \frac\pi2 f(\omega_0)
\]
is a direct approximate-identity calculation for bounded `f` continuous at `ω₀`, and supplies the local resonance step on p.649. The regular `J₁` contribution is bounded independently of `T` after frequency integration, hence contributes zero after division by `T` when its spectral weight is bounded near the oscillator resonance and integrable away from it.

Planck’s `J₂` step is not a pointwise identity: a deterministic finite Fourier sum can retain cross terms, and “irregular coefficients” alone is not a mathematical decorrelation hypothesis. The stationary-covariance calculation above controls the full mean-square response (including the counter-rotating and mixed pieces) without discarding terms one by one; the nonresonant Fejér lobe vanishes and the resonant lobe gives (F2).

The isolated continuum `J₂` kernel can also be bounded directly with an explicit regularity assumption. Let its spectral envelope satisfy \(F\in L^1([0,\infty))\), have compact support, and be locally Hölder continuous near \(\omega_0\); define
\[
G(x)=\frac{\omega_0F(\omega_0+x)}{(2\omega_0+x)^2},\qquad x\ge-\omega_0.
\]
Assume \(G\) is Hölder continuous with some exponent \(\gamma>0\) near zero. Planck’s `J₂` integrand (p.648), with this envelope, becomes
\[
J_2(T)=\int_{-\omega_0}^{\infty}G(x)\frac{\sin(xT/2)}x\sin(2\omega_0T+3xT/2)\,dx.
\]
The apparent singularity at \(x=0\) is removable in the original product. The product-to-sum identity gives
\[
J_2(T)=\tfrac12\operatorname{Re}\{e^{2i\omega_0T}[P(T)-P(2T)]\},\qquad
P(a)=\operatorname{PV}\int_{-\omega_0}^{\infty}\frac{G(x)e^{iax}}x\,dx.
\]
To find the high-frequency limit of \(P\), choose an even smooth cutoff \(\chi\) supported inside \((-\omega_0,\infty)\) and equal to one near zero. Then
\[
\frac{G(x)}x=G(0)\frac{\chi(x)}x+h(x),\qquad h(x)=\frac{G(x)-G(0)\chi(x)}x\in L^1.
\]
The \(L^1\) claim follows from \(G(x)-G(0)=O(|x|^\gamma)\) near zero and compact support away from it. The Riemann–Lebesgue lemma makes \(\int h(x)e^{iax}dx\to0\). By oddness of \(\chi(x)/x\),
\[
\operatorname{PV}\int\frac{\chi(x)e^{iax}}x\,dx
=2i\int_0^\infty\chi(x)\frac{\sin(ax)}x\,dx\longrightarrow i\pi\qquad (a\to+\infty),
\]
using the Dirichlet integral, with the cutoff tail tending to zero by integration by parts. Hence \(P(a)\to i\pi G(0)\), so \(P(T)-P(2T)\to0\) and \(J_2(T)\to0\). Thus the source’s `J₂` term is rigorously negligible under this explicit compact-band Hölder-envelope hypothesis. The hypothesis is stronger than Planck’s phrase “irregular coefficients”; the argument does not establish a deterministic finite-sum cancellation or a bound for arbitrary nonsmooth spectra. The 1912 DPG version is also still uninspected and uncollated.

## Conclusion for the chapter

The source’s equation (18) now has a full, independently checkable modern justification in the natural stationary continuous-spectrum model, with the coefficient and frequency convention derived. The exact source-level `J₂` estimate for deterministic coefficients remains conditional, not a proved identity. The chapter should therefore present (F2) as the rigorous long-time ensemble reconstruction and state the remaining deterministic-source limitation, rather than claiming Planck’s termwise argument is complete for arbitrary fields.
