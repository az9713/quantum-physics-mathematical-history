# C06-S01 independent mathematical review

Date: 2026-12-09. Reviewer: Luna, independent mathematical reviewer. **Bounded PASS** for the selected derivations, examples, and three solution proofs in the exact current supplement `book/chapters/ch06-s01.html`, SHA-256 `f29f38f7c01e818c75abd9d7a599b4b3991c3af5e2bb1ed2dbd20214077df321` (also preserved as `book/research/ch06-s01-candidate-f29f38f7.html`). This is not a claim of full historical-source coverage or of physical validity of Bohr's model.

## Independent derivation checks

- For distinct radii, the pair expansion has a uniform remainder because `d ≥ |a_r−a_s| > 0`. Summing its quadratic energy gives `−κ I_rs Σ_ij(z_ri−z_sj)²/2`. With `z_ri=Z_r+η_ri` and `Σ_iη_ri=0`, the pair sum is exactly `n_r n_s(Z_r−Z_s)²+n_sΣ_iη_ri²+n_rΣ_jη_sj²`. This yields the stated `G_r=Z−Σ_{s≠r}n_sR_rs` and separates zero-centroid from centroid tests.
- The ordered centroid sum's factor `1/4` is consistent: each unordered pair occurs twice, producing `−κ n_r n_s I_rs(Z_r−Z_s)²/2`. The displayed matrix `H` reproduces `Q_c=κ ZᵀHZ/2`. This agrees with the actual Part II p. 485 image. Strict positivity is correctly kept as a separate finite-dimensional condition.
- Direct substitution `a_r/a_s=tan²α`, `k=sin(2α)` gives `I_rs=2E(k)/[π(a_r+a_s)(a_r−a_s)²]`. The identity `∫(1−k²sin²φ)^(−3/2)dφ=E(k)/(1−k²)` produces the stated expression. Independent 60-digit quadrature agrees at five angles to below `3.2×10⁻⁶⁰`; table entries and `R_sr=(a_s/a_r)³R_rs` are consistent.
- The unequal-charge energy (6S.6) gives (6S.7) by differentiating `b_1,b_2`; those equations imply the `z`-force balance rather than adding another independent condition. The `a` equation gives `a=1/F`. Homogeneous scaling at a full stationary point gives `U=−nF²/2`, so the binding and frequency ratios in (6S.8) follow in the declared `κ/a₀` and `W₀=κ/(2a₀)` units.
- Twice differentiating (6S.6) gives (6S.8a), including radial term `3n/a⁴+2nS_n/a³`, nuclear term `2Z_1Z_2/(b_1+b_2)³`, and both attraction Hessians. Symbolic comparison of all 16 entries is exact in `ch06-s01-luna-independent.py`; common translation `(0,1,−1,1)` is an exact null vector. The Schur complement is used only when the electronic block is positive definite.
- At the stated `n=3, Z_1=1, Z_2=2` solution, the independent stationarity residuals are below `8×10⁻⁴⁶`, and `F=1.5517954437257…`. Recomputed electronic Hessian and Schur complement agree with the printed values. The Schur matrix has one translation zero mode and relative-stretch eigenvalue `2.33195325…>0`. The article correctly limits this to a static relaxed test; normal-mode frequencies require nuclear kinetic energy and an adiabatic assumption.
- Problem 1 follows from Sylvester's criterion for the symmetric 2×2 collective matrix. Since `A,B,C>0`, `AB−C(A+B)>0` implies `C<AB/(A+B)<min(A,B)`, so the other principal-minor condition follows. Problem 2's averaged lithium matrix has eigenvalues `0.28979343…` and `125.47830974…`; the one-electron ring correctly has no zero-centroid mode. Problem 3's completion of the square gives `C−B²/A`, and (6S.9) gives `16.95868738…>0`.

## Interval root certificate

I executed `book/code/ch06-s01-interval-root.py`. Its Jacobian entries match the derivatives of the two stationarity equations. The interval fixed-point image lies strictly inside the radius-`10⁻²⁵` box and its reported row-sum contraction bound is `4.3074×10⁻²⁴<1`. The preconditioner determinant at the stated center is `1.0784…≠0`; thus a fixed point is a root, and Banach contraction proves a unique root within this tiny box. This is conditional on the interval library's outward-enclosure behavior; the script does not prove global uniqueness. The chapter itself retains its pre-certificate, accurately bounded local numerical statement.

## Source and scope boundary

I inspected actual original page images for Part II pp. 479, 482–485 and Part III pp. 859, 862–863, 866–867, 870–871. Part II p. 479 defines the ring sum with `1/4`; p. 485 prints the ordered centroid expression with `1/4` and the tabulated `R` values. Part III p. 859 prints the sum without that `1/4`; the manuscript reports the literal difference without inferring its cause. Part III p. 867 prints the `e,2e,n=3` values 1.446, 0.137, 1.552, 0.644, 2.41, and 7.22, matching the modern reconstruction's rounding. Part III p. 862 qualitatively warns that changing nuclear separation changes radial force and requires radial readjustment. The repaired wording distinguishes that warning from the modern explicit `U_az≠0` calculation. Part III p. 871 supports the qualified statement about Bohr's slow-approach formation argument.

The modern finite-polygon dynamics, arbitrary-charge Hessian, interval root certificate, and Schur complement are not attributed to Bohr. Distinct radii and the azimuthal averaging approximation remain hypotheses; the result is not a proof of radial, time-dependent, or full molecular stability. The source comparison is limited to the pages listed above; it assigns no historical cause to the Part II/Part III coefficient difference.

## Reader/print evidence

I independently reran `book/code/ch06-s01-reader-check.py` against the active chapter, which reported the exact SHA above, 145 MathJax containers at 1440 px and 390 px, no MathJax/page errors, broken images, or horizontal overflow, and correct details-state restoration through print. I inspected the generated 1440 px and 390 px screenshots and the six-page A4 contact sheet. They show legible equations, no visible clipping, and all three solution bodies; the successor properly renders the repaired less-than expressions. This is a check of the named local-reader artifact, not a claim about an external hosted copy.

## Independent artifacts

- `book/reviews/ch06-s01-luna-independent.py` — independent quadrature, centroid-matrix, symbolic Hessian, translation-mode, stationary-root, lithium eigenvalue, and relaxed-curvature checks.
- `book/reviews/ch06-s01-luna-independent.json` — machine-readable outputs from that script.
- Independent script SHA-256: `4ae2d803e41e2ef4384026dbc5bd571790e9e0527d936e250c2e6902ae175069`; results SHA-256: `523b7f285ab1707ae73b04d6c8fafb2bfb76622fd98ffe98b1859f59dc0dc04e`.
- Exact candidate hash: `f29f38f7c01e818c75abd9d7a599b4b3991c3af5e2bb1ed2dbd20214077df321`.
- Exact reader-results hash: `667dedef73e3bfd9d651e3cc44bed0a8ec744b1459b6c834083a31b3b24c1851`.
- Exact printed PDF hash after my reader rerun: `c5179d29fb87c6e5d55af68ffa38017c47827a034236e188a8dda4a9d1614b20`.
