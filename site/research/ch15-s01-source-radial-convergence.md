# Literal Bose radial transform at large integration variable

This is a source-scope audit of the collected reprint `bose-corpus-audit-volume.pdf`, PDF leaves 268–270 (collection printed pp. 260–262), not a proposed correction to the 1945 paper. Eq. (4.53) displays an integral proportional to

    ∫₀∞ [G₁(ρ+x) − G₁(ρ−x)] dx/x,

and Eq. (4.58) gives the bound-branch expression `G₁(t)=B(t²+a²)^l cos[(2π²λ/a) arctan(t/a)]`, where the original calls the nonnegative solid-harmonic degree `n`; this note writes `l` to avoid collision with the principal integer `N`. On p.262 the source imposes `π²λ/a=N`.

For real t→+∞, `arctan(t/a)=π/2−a/t+O(t⁻³)`, so at this integer condition `G₁(t)=B(−1)^N t^(2l)[1+O(t⁻²)]`. The function is even. For fixed ρ>0,

    [G₁(ρ+x)−G₁(ρ−x)]/x
       = 4l B(−1)^N ρ x^(2l−2) + O(x^(2l−4)),   x→∞.

For nonzero B and l≥1, the displayed ordinary improper integral diverges at the upper endpoint. The conclusion is unaffected by the bounded small-x part. For l=0 the leading difference cancels and this argument does not establish divergence. A finite-part or distributional prescription, subtracting polynomial ambiguities, or a different admissible auxiliary function could potentially define a related transform, but none is specified in the inspected displayed relation; no claim is made about which explanation is historically correct. It also does not show that the physical momentum eigenfunction is nonnormalizable: the latter is obtained after derivatives and denominators, and the independent sphere proof directly establishes its domain and normalization.

An elementary exact witness takes `a=1`, `N=3`, `l=1`, `B=1`. The displayed function is `G₁(t)=(t²+1)cos(6 arctan t)=−t²+17−(48t²+16)/(1+t²)²`. For every fixed ρ>0, the Eq. (4.53) integrand therefore tends to `−4ρ` as x→∞, so its upper integral diverges linearly. This label satisfies even a strict reading `N>l+1` of the source's printed restriction, as well as the standard bound-state domain. The earlier N=2 witness also satisfies the modern domain, but this choice avoids relying on the precise reading of the reprint's borderline inequality.

The source's Gegenbauer generating function uses `(2h)^j F_j^α(t)`, whereas the standard convention in the supplement is `h^j C_j^α(t)`; therefore `C_j^α=2^j F_j^α` at the same α. This factor must be applied before comparing coefficients and normalizations. Independent review requested before insertion into held manuscript.
