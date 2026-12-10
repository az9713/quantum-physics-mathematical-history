# C25 independent mathematical review

Date: 2026-12-09. Reviewer: mathematical reviewer, requested orchestration model `gpt-6.1-sol`; runtime model identity was not independently measurable. Role separation is recorded; model agreement is not formal certification.

## Verdict

**Pass within the bounded selected-manuscript mathematical scope after two repairs, actually reread.** Reviewed all fifteen sections, all forty-five tagged equations, all six worked solutions and all three scientific figures. Final actual HTML SHA256: `91bf7fa1189951fa36eba110e6158f3e17b665225f1aaa3bc34a4096d2cb3719`. No unresolved material mathematical defect found in that manuscript under its stated finite-harmonic, uniform-acoustic, quasiharmonic and single-trap hypotheses. This does not accept the full Born corpus, book-wide dependency integrity, historical review, unseen originals, or every physical interpretation of a real solid. It is an independent analytic/numerical review, not machine-checked proof or a claim of infallibility.

Author brief, verification protocol, author handoff, source/result/figure/freeze ledgers, actual C13 oscillator/completeness/domain interface, and science-editor skill/domain instructions were read. No author reproduction script was imported to compute the independent checks. The independent scripts reconstruct from the equations and real-space network; they use standard NumPy/SciPy numerical libraries.

## Located defects, repairs and actual recheck

1. **Resolved, statement correctness:** original Proposition25.8, around lines279–288, allowed eta=0 or n0=0 while claiming a unique intensity peak. Counterexample: eta=0 gives I(T)=0 for every T despite H(T0)<1. Root added positive absolute starting temperature T0>0, explicitly restricted peak assertions to eta*n0>0, stated the zero-intensity exception, and included boundary equality. Actual amended statement and proof were reread at intermediate hash `79b3e7603129a2d988075b34f6b83cb18f31630a094527c7725be0cacc6f58af` and final hash. They agree: H is strictly increasing on positive T, H tends to infinity, and sign(I') is sign(1-H) only in the positive-signal case.

2. **Resolved, missing regularity in a bound:** original Solution25.6, line323, said any positive candidate escape rate, then invoked continuity/compactness to bound the reconstructed yield. Pointwise positivity alone need not give a strictly positive infimum. Root now fixes compact K=[T0,T1], positive continuous I and candidate rate, and explicitly defines m=min r>0, M=max r and Imax. Actual saved replacement was reread: n(T)>=n0 exp(-LM/b), hence eta(T)<=Imax exp(LM/b)/(m n0); the stated n0 choice enforces eta<=1 everywhere. This is a complete bounded-yield nonuniqueness construction at the stated regularity. No repair remains pending.

These repairs do not change figure definitions or numerical examples. Both independent checker scripts were rerun against the final hash.

## Analytic reconstruction and coverage

### Equations25.1–25.6: Hessian, sum rule and Fourier transform

Reconstructed Taylor's integral remainder by applying the one-dimensional third-order identity to V(tu); the factor is one half before the integral and one sixth in the norm bound. C3 regularity on the segment is sufficient. Differentiating common-displacement invariance gives the row sum over cells/species at each fixed Cartesian beta; mixed-derivative symmetry supplies the transpose relation. These are distinct conditions; neither guarantees positivity. Mass weighting preserves p du and yields M^(-1/2)Phi M^(-1/2), with frequency-squared units.

Reconstructed finite character orthogonality from geometric sums in each periodic direction, inversion/Parseval and the convolution phase using l'=l+d. Hermiticity follows by swapping species/Cartesian indices and R to -R. Basis-position gauge U transforms D to U-dagger D U as stated. This is exact finite DFT, not an infinite determinant argument. Periodization later samples the same absolutely convergent infinite Fourier series on the finite grid.

### Real modes and equations25.7–25.16

For non-self-inverse q, f and conjugate f are orthogonal. Their real/imaginary combinations have unit norm and are orthogonal. At self-inverse q the phase and dynamical block can be real. Therefore each conjugate pair supplies two real vectors per polarization and each self-inverse point one: 3rN total before removing three translations. The mass-weighted uniform vectors are orthonormal; the exact-kernel assumption is needed to conclude all remaining modes are positive. No extra traveling-wave factor appears.

Independently differentiated the two bonds of the alternating chain and derived the off-diagonal phase. Trace=2S and determinant=4*kappa^2 sin²(qa/2)/(mA*mB), giving25.8–25.10. Rationalization gives speed²=a²*kappa/[2(mA+mB)]. Band extrema occur at sin²=0 or1; a strict mass difference opens precisely the stated gap, while equal masses meet at the folded-cell edge. Both q=0 polarizations are normalized, orthogonal, solve the eigen-equations and give physical center-of-mass counter-motion. The general vector (b,lambda-dA) solves both rows; the coordinate-vector fallback handles its vanishing, and repeated eigenvalues require an orthonormal eigenspace basis.

For the acoustic Schur reduction, the third moment controls the Taylor remainder uniformly in direction. Positivity at both signs of epsilon kills PD1P by polarization. Completing the square gives the negative relaxation correction, not a positive one. The inverse resolvent identity controls C^-1-C0^-1. Small trial-vector Rayleigh quotients bound three eigenvalues by O(epsilon²); the optical gap persists by the stated min–max estimate. Eliminating the optical component adds a lambda-dependent correction of order epsilon^4. Congruence/inertia of the Schur factorization counts ordered small eigenvalue clusters; bracketing t at g_s plus/minus a uniform multiple of |epsilon| gives lambda_s=epsilon²g_s+O(epsilon³), even at crossings. A positive uniform g lower bound then justifies division in the square-root estimate. No unproved analytic eigenvector choice is required.

The eight-bond three-dimensional vector network has product structure factor and determinant64*kappa²[1-product cos²]/(mA*mB). Its sole zero is the reciprocal origin; expanding gives speed²=2*kappa*a²/(mA+mB). It deliberately lacks free-material rotational invariance. The text correctly refuses to infer rotational elasticity symmetries or polar-Coulomb limits from positivity and translations alone.

### Equations25.17–25.24: finite quantum construction and thermodynamics

Checked ladder commutator/sign, zero-point half term and physical units. Finite tensor completeness follows by iterated partial inner products, Cauchy–Schwarz/Fubini and one-dimensional completeness, with countability permitting a common null exceptional set. It is a valid finite induction, not an infinite tensor-product assertion. The diagonal Hamiltonian domain is square summability of E_n c_n; testing adjoint pairing on finite sums gives exactly that same domain. The C13 oscillator/Hermite interface actually exists; this review does not recertify every unrelated claim in C13.

Each oscillator geometric series has positive ratio below one. Compact uniform convergence justifies differentiating it; finite tensor factorization makes the Gibbs operator trace class. Ladder products give the stated coth covariances, vanishing symmetrized QP and the complex-to-real pair identity supplies the 1/N in25.20. Zero translations cannot be inserted in those formulas. Finite beta derivatives give25.21–25.22 without an infinite-sum exchange.

For the bulk limit, absolute summability ensures uniform convergence/continuity of D; min–max gives continuous ordered eigenvalues and square roots. f extends continuously with f(0)=1. The explicit modulus-of-continuity bound proves the Riemann average; omitting three labels changes it by exactly3kB/(Nv_c). The spectrum is bounded on the torus, so the high-T limit is uniform. Expansion sinh(x/2)/(x/2)=1+x²/24+O(x4) gives -x²/12 in f and the trace correction. The text does not incorrectly differentiate the logarithmically singular free-energy limit.

### Equations25.25–25.30 and Solution25.4: acoustic limits

Uniform linear dispersion and a positive uniform sound-speed lower bound are indispensable. Reducing the ball makes omega comparable to radius. Gapped contributions divided by t³ vanish exponentially. With radius=t*y, the stated product-domain integrand is dominated by y²(1+y²)exp(-cmin*y/4), so moving cutoff and limit exchange are justified. Radial substitution produces c^-3. The nonnegative exponential series permits monotone termwise integration; four integrations by parts give24/m5, then sum24/m4. The Fourier coefficients/Parseval calculation gives pi4/90 and hence4pi4/15 with the correct angular-frequency normalization.

The sublevel-set argument uses indicators and a compact radial dominator; it does not illicitly differentiate an o(w³) remainder. Fixed-N low-T exponential behavior and thermodynamic-first T³ behavior are correctly separated. The displacement infrared exponents rho^(d-3) at T>0 and rho^(d-2) at zero T are correct for linear branches and refer to absolute harmonic fluctuations. The dimensional/power-law exercise correctly gives T^(d/p), with convergence at zero requiring d/p>0 and exponential convergence at infinity.

### Equations25.31–25.39: measurement, information and quasiharmonic identities

Linearization uses small projected displacement moments, and its caveat concerning a large coherent background is necessary. Reconstructed the oscillator two-time covariance: positive-frequency weight is nbar+1 and negative-frequency weight nbar. The finite cell sum gives sqrt(N) per amplitude; product cancels the 1/N convention; 1/(2pi) time Fourier transform yields the unit-normalized delta. Species phases/mass factors and conjugate-q basis yield |B|². Units are m²*s. At non-grid momentum the exact selection rule is replaced by finite shape factors, as the text states.

The Poisson score expectation removes cross-bin terms and gives derivative outer products divided by positive mu. A null Jacobian direction has zero first-order Fisher information; nonsingularity alone is not global identifiability. Common scaling of masses and springs indeed leaves S and P unchanged. The optical-dark exercise gives bA*mB=bB*mA; invisibility changes the matrix element without deleting thermodynamic modes.

Differentiating each quasiharmonic free-energy term gives hbar(nbar+1/2); chain rule with gamma=-V*w'/w produces the positive pressure contribution. Implicit differentiation of fixed external pressure gives alpha=(sum gamma*C)/(KT*V). Fixed count, positive differentiable frequencies and stable local modulus are explicitly assumed. The finite classical cubic/quartic amplitude ratio is correct; the text does not promote RMS estimates into an operator remainder theorem. Detector impulse-response units and thermal-lag solution satisfy their equations; the spectral-scan error bound requires the stated time derivative bound.

### Equations25.40–25.45 and remaining solutions

Separation with dT/dt=b gives the depletion exponent s/b; differentiating log I gives A/T²-r/b. Strict monotonicity of H establishes uniqueness in the repaired positive-signal domain. For T>=A the release rate is at least s/e, so all traps empty and the integrated count is eta*n0; dT/b is essential. Full-tail integration yields eta*b*n(T), giving bI/tail=r. Equality of log rates at two distinct inverse temperatures proves unique A,s; only eta*n0 appears in amplitude. Peak-only data give a one-parameter curve and cannot do this. Subtracting the two log peak equations gives25.45 with the correct sign, and dTp/dlog b=Tp²/(2Tp+A)>0. Initial-rise total depletion and derivative error are explicitly distinguished. The monatomic folded-cell, relaxed two-by-two, dark mode and varying-yield solutions were all reconstructed; their mathematical conclusions follow under their stated conditions.

## Independent executed evidence

Files: `ch25-review-check.py`, `ch25-review-results.json`, `ch25-review-coordinates.py`, `ch25-review-coordinate-results.json`. Python3.13.5, NumPy2.2.6, SciPy1.16.0. All assertions passed against final manuscript hash.

- Independently assembled14x14 real-space mass-weighted seven-cell chain: eigenvalue disagreement with analytic Fourier branches8.88e-16; sum-rule residual0;13 internal real oscillators.
- Adaptive integration C/kB per cell at T=12:1.998554295012176, caption difference1.22e-11.
- Acoustic integral difference from4pi4/15:7.11e-15.
- Trap peak239.67005348657486K; adaptive integrated normalized rate0.9999999999999992. The caption's0.9999984104 is explicitly a finite-grid quadrature value, not an exact model area; its difference from one is numerical integration error.
- Tail inverse relative errors at200,230,250K: at most5.56e-15.
- Independent finite-difference quasiharmonic pressure discrepancy5.13e-10 in chosen dimensionless example.
- Literal SVG curve vertices, inverse-transformed using SVG tick coordinates rather than author arrays: diatomic max vertical errors5.42e-9/5.97e-9; thermal9.76e-9; trap7.36e-8. All below3e-6 chosen absolute coordinate/data tolerance. This checks every retained line vertex, not an unsaved original interpolation grid.

## Actual visual/source inspection and notation crosswalk

Actually viewed all three final figure raster renders in saved contact sheet0; axes, two branch colors, gap, zero acoustic center, thermal saturation at2 and trap peak/temperature domain agree with the models. Saved contact sheets0–3 provide visual provenance. Also inspected original technical page images:1912printed303–304 and307;1913thermal16–18;1913distribution70–71;1914p185;1915pp51,72–73;Bose collected reprint314–318 including plate. Local page images were supplied sources; no claim of a fresh network retrieval or independent archive-authentication audit. This is narrower than a complete history review.

The1912 alternating-mass secular equation uses a nearest-neighbor phase for alternating positions; the modern two-atom cell phase has twice that nearest-neighbor phase. Its mass products, two roots and spectral split agree after this cell-length change. The original discussion includes an electron–atom interpretation; the chapter correctly defines its two-atomic-mass network separately. The1912p307 footnote explicitly qualifies the three-dimensional reduction, so the modern finite theorem must not be read as an original1912 full proof.

The1913thermal source uses ordinary frequency nu with h*nu, whereas the chapter uses angular frequency omega=2pi*nu and hbar*omega. Source phase coordinates satisfy phase_i=2pi*a*nu*n_i/c. Their volume Jacobian gives nu²/c³ times solid angle. Thus thermal energy density is (kBT)^4/h³ times(pi4/15)*sum integral c^-3; converting h³=(2pi)^3*hbar³ and differentiating T4 reproduces25.26. For isotropic cL,cT, the angular integral is4pi(cL^-3+2cT^-3), giving25.29. There is no missing 2pi or three-polarization factor. The1913distribution p71 explicitly distinguishes phase volume from frequency volume via a Jacobian, matching the chapter's distinction rather than a flat frequency density.

Born1915p51 separates three long-wave acoustic frequencies from3r-3 finite frequencies; pp72–73 assigns Planck energy to normal coordinates and prints thermal excitation without the modern half quantum. These source statements support the chapter's original/modern separation. The1914 first page is only a source-trail check here, not reconstruction of its full argument. Bose reprint apparatus/scanning/plate are nonequilibrium emission evidence, not an equilibrium phonon density. The0.95s sweep and3/7/17s plate labels were visually checked. Original1955 journal issue was not inspected. No microscopic defect model or historical numerical trap fit is established by those pages.

## Limits and integration requirements

No browser session, MathJax rendering, print or mobile validation was independently rerun by this mathematical reviewer; author presentation records are separate evidence. Figure raster appearance and actual SVG geometry/data were independently inspected as described. No uncertainty analysis of historical raw observations is possible from the qualitative plate alone. No all-page1914/1915 or broader Born crystal corpus review was performed or implied. The explicitly open corpus rows remain obligations, not mathematical defects in this bounded selected foundation. Historical acceptance remains a separate reviewer decision. No external people were contacted. No author/shared files were edited.

The strongest feature is the separation of exact finite identities, controlled bulk limits and inverse-model assumptions: zero translations, polar-force caveats, first-order invisibility, finite count effects and detector ambiguity are stated locally. The final repaired manuscript meets the mathematical acceptance standard within this documented scope.

## Presentation-only repaired-hash transfer — 2026-12-09

Root requested a narrow independent recheck after its renderer discovered two unsupported `psmallmatrix` environments. Exact raw-byte comparison against `book/research/ch25-render-91bf7fa1-before.html` confirms that **only four environment-name occurrences** changed: two `begin`/`end` pairs became `pmatrix`. Every matrix entry, sign, order, equation and prose byte is unchanged. Previous SHA256 `91bf7fa1189951fa36eba110e6158f3e17b665225f1aaa3bc34a4096d2cb3719`; repaired actual SHA256 `a8ae0d05619b3fd97e59cc7897b4e1ee915be07c5d59bc591cb43712b9b1a0b2`.

Independent `book/code/ch25-review-renderrepair.py` executed against those repaired bytes. Actual Chrome at 1440 and 390 pixels renders 716 math expressions with zero `mjx-merror`, MathML `merror` or SVG `data-mml-node="merror"` nodes, zero red SVG error elements and no document-width overflow. A4 print likewise has no error/red nodes, opens the solution details and restores their original nonuniform states afterward. Results: `book/reviews/ch25-review-renderrepair-results.json`.

Actually viewed desktop/mobile screenshots of both repaired matrices: the block decomposition on P⊕Q is `(A B; B† C)`, and Problem 25.2 is `(aq² bq; bq Δ²)`. Also rendered and viewed actual printed PDF pages 8 and 23 containing those matrices; their entries/brackets are legible and intact. Evidence is prefixed `ch25-review-matrix-*`, `ch25-review-print-page-*` and `ch25-review-renderrepair-print.pdf` under `book/reviews`.

**Narrow presentation recheck PASS; prior bounded mathematical verdict transfers to this hash because the exact delta changes no mathematical content.** This addendum does not repeat the prior analytic/source review or claim a new full-chapter proof audit. The earlier statement that presentation had not been independently rerun is superseded only by the precise checks documented here. No author/shared files were edited.
