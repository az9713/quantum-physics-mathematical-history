# C16 independent mathematical review

Date: 2026-12-09. Reviewer: review_ch19_math reassigned to C16. Requested reviewer model gpt-6.1-sol in orchestration; runtime identity is not independently observable in this environment. The author/model separation record belongs to root. Review uses the actual manuscript and controlling original images, not endorsement of author routines.

Final frozen manuscript SHA256: `0cae2b60410942129495497996abc278fc76d75aa2c6b5418be68b0e37f83677`.

## Verdict

**Bounded mathematical pass after actual final-hash recheck.** No unresolved material defect remains in the stated chapter scope. Full manuscript mathematics, equations (16.1)–(16.55), the 15 result-ledger entries, every unnumbered auxiliary argument, all seven solutions, all three quantitative figures and their captions have been reviewed. The modern arguments pass within their stated hypotheses. Located repairs and their final disposition are recorded below. No general full-corpus, wave-operator, experimental, or formal verification is implied.

## Located repairs

1. **Historical ray functional, #born-dipole-model.** Conjugating Born's original positive-time convention must conjugate the prefactor as well as the exponents. In the current convention the ray functional has +1/(4pi² i k_b), hence the evaluated dipole coefficient is −i mu(D·n) A/(pi² k_b hbar²). The author corrected both signs and now states the convention conversion locally. Its squared weight is unchanged. This is an explicitly historical approximation; it is not the exact three-dimensional amplitude. Original p819 equation (13) and p824's dipole/Ci calculation were directly viewed.
2. **Göttingen source comparison, after (16.55).** Original p158 equation (41) prints a plus before the positive rational divided-difference term. Integrating its preceding angular integrand requires a minus. At coincident endpoints y=4/3, the divided logarithm tends to 9/4, and the rational expression to 1575/1024. The printed plus gives 3879/1024 and the approximately 14.9 threshold coefficient on p159; subtraction gives 729/1024 and the exact modern coefficient 2048/729. The author added the controlling p158 location and arithmetic. This identifies an algebraic propagation between printed expressions, not a historical cause or a discovered erratum.
3. **Original high-energy comparison.** The full p159 equation (44), including its small denominator exponent, must be compared in a common normalization. In K² sigma/(pi gamma² b²), its literal expression is 4.26[1−(24/23)log(d*/(3K))]. The modern integrated result is (256/c^5)[log(3K/d*)−25/24]. The literal logarithmic coefficients are close (4.4452173913 versus 4.43943165845); their limited printed precision should not obscure the material constant disagreement, +4.26 versus −4.62440797756. The author made this full-expression comparison explicit; the actual final text was independently rechecked.
4. **Problem 16.6 positivity.** If A=fluence times target areal density times efficiency is zero, counts do not identify s. The author added A>0 and B≥0 to the problem. The displayed constrained MLE and unconstrained variance then hold, including N=0.

No author HTML or shared metadata was edited by this reviewer.

## Analytic review

### Foundations, Green kernels and stationary equivalence (R01–R02)

The relative-coordinate mass and wave-number scaling in (16.1) have the stated units. Tensor-product Fourier unitarity follows by Fubini on rapidly decreasing products, density of box simple functions and independent one-dimensional approximations. The maximal real multiplier |p|²/(2mu) is self-adjoint on its stated weighted domain; subtracting bounded real V from an adjoint pairing proves the bounded-perturbation domain claim. Generalized stationary waves are correctly excluded from the normalized L² domain. This proof does not require any unrepaired C15 spectral theorem.

For g=−e^(ikr)/(4pi r), the punctured-domain inner normal is −partial_r and partial_r g=1/(4pi r²)+O(1). The boundary expression in (16.5) therefore tends to +phi(0). Both outgoing and incoming source signs are correct. The branch Im kappa>0 has kappa→+k above the cut and →−k below it, and produces the corresponding decaying off-spectrum inverse. Its local kernel limit is justified by splitting the integrable singular ball from a compact complement; no false L² operator-norm boundary value is claimed. The principal-value minus i pi delta sign matches (z−H0)^−1 and the negative time exponent.

The source equation gives a distributional solution. For smooth U, first kernel derivatives are locally integrable, hence the interior field is Lipschitz. In the Newtonian second derivatives, subtracting q(x) leaves an O(r^−2) bound in three dimensions, with a finite spherical correction for the constant term. The resulting derivatives are continuous by a small-ball/complement argument. This supplies the classical regularity needed for the later Green identity. The uniform far-field expansion and its radial/angular derivatives follow from |rn−y|=r−n·y+O(a²/r) on the bounded source support.

In the converse, both large-sphere factors are outgoing; their ik leading derivatives cancel, leaving O(R^−3) before the surface-area factor. Thus the source representation and uniqueness in the specified classical outgoing class follow. It does not establish uniqueness for arbitrary distributions or an unstated weak radiation condition.

### Contraction and observable bounds (R03)

The L-infinity kernel norm is bounded by alpha. The Neumann tail, inverse bound, uniqueness argument and amplitude-functional norm M give every bound in (16.10)–(16.13), with correct order indexing: f^[0] is the first Born amplitude, and including N interior iterates includes N+1 potential orders. For a constant ball, the rearrangement/layer-cake estimate yields 2pi a² and equality at its center, hence alpha=|g|/2 and M=|g|a/3. The translation phase and two-center cosine are correct only at the specified first order. The absolute error remains valid at diffraction zeros, while a relative error need not.

The ball transform integral and its forward Taylor limit are correct. Uniform x≤2ka supplies the claimed low-energy leading angular shape. No larger-coupling convergence is inferred from a pointwise potential/energy comparison or a qualitative short-range label.

### Flux and angular asymptotes (R04, R14)

Subtracting the Schrödinger equation and its conjugate gives the stated density/current signs and units. The scattered radial current has coefficient hbar k |f|²/(mu r²). Its division by incident density times speed gives a cross-sectional area per solid angle, not a normalized plane-wave probability.

The manuscript does not discard total-wave interference pointwise. On a smooth aperture away from both axial stationary directions, the tangential phase gradient is nonzero. Two spherical integrations by parts reduce the leading O(r) integrated interference to O(r^−1). Compact-source smooth coefficients and their differentiated expansions justify this estimate. The aperture/far-field limit order is stated. Backward amplitude follows by continuity; the forward interference remains in the optical identity. Packet preparation and positivity of arbitrary arrival-time currents remain separate problems.

The free angular superposition is integrated twice by parts in t. Its endpoint values are 2pi c(±n), and the stated uniform C² bound controls the remainder by C/(kr)². Restricted polynomials satisfy the azimuthal regularity condition. This is a direct reconstruction of Born pp815–816 without assigning L² normalization to those stationary fields.

### Optical identities and second order (R05)

For q=U psi, the real quadratic form integral(bar psi q) makes the forward imaginary part equal the imaginary part of the outgoing Green quadratic form divided by 4pi. The symmetric sine kernel has angular representation k/(4pi) integral e^(ik n·s)dOmega. All compact-support integrations are absolutely finite, so Fubini gives Im f(d,d)=k integral|f|²/(4pi). The outgoing sign produces the positive result.

Scaling U by a real coupling gives a uniform cubic amplitude remainder. Thus comparison of second-order terms proves (16.22) without an uncontrolled formal rearrangement. Direct pairing of the two interaction points gives the same sine-kernel identity. The real first forward Born term is compatible with a cross section beginning at second order.

### Exact radial model and full low-energy limit (R06–R07)

Angular averaging of the radial equation removes the spherical Laplacian and yields u''+(k²−U)u=0 with u(0)=0. The exterior average is sin(kr)/k+f0 e^(ikr), so f0 is the angular average, not the full forward amplitude. Matching value and derivative gives (16.24). Real v and v' cannot vanish simultaneously; hence the denominator stays nonzero even when the logarithmic derivative has a pole, and |S0|=1. The trigonometric, hyperbolic and zero-interior-wave-number cases are covered. The identity sigma=4pi|f0|²+integral|f−f0|² prevents an unjustified s-wave-only claim.

For the full low-energy theorem, ||Kk−K0||≤kM and ||phi_d−1||≤ka give (16.28). The outgoing exponential contributes an additional ka M/(1−alpha), giving exactly the uniform full-amplitude bound (16.26). Rotation invariance and uniqueness identify the zero-energy radial exterior 1−a_s/r. The finite angular area then justifies convergence of the full cross section. This is a theorem about the complete amplitude under alpha<1, not only the monopole.

Matching the zero-energy derivative/value ratios proves both scattering-length formulas, with g=0 obtained by continuity and attractive derivative-zero cases excluded. Their weak-g expansion is correct. At an attractive threshold resonance, v'(a)=O(k²), v(a) remains nonzero, S0→−1 and f0=i/k+O(1). The resulting 4pi/k² divergence is a radial resonance statement outside the contraction regime. No illicit interchange of coupling, resonance and low-energy limits is made.

### Finite channels, reciprocity and thresholds (R08–R09)

The finite direct-sum free domain plus bounded Hermitian matrix potential is self-adjoint by the same adjoint argument. The row-sum alpha_N controls the product L-infinity norm for both real open and positive-imaginary closed wave numbers. The source/amplitude formulas and M_b error bound therefore follow from a genuine contraction. Channel currents give k_b/k_a, and orthogonal internal states require summing probabilities. Exponentially decaying closed channels have zero asymptotic current.

Hermiticity makes the combined source quadratic form real. Open-channel sine kernels give their own k_b weights; closed-channel kernels are real symmetric and contribute no imaginary quadratic form. This proves the multichannel optical theorem with the stated factors. Reversing every position/internal label in the absolutely convergent chain proves reciprocity for real symmetric U. Complex Hermiticity alone is correctly insufficient for that time-reversal assertion.

At a fixed threshold, the segment identity for e^(izr)−e^(iwr) bounds kernel differences uniformly in the upper half-plane. Contraction inverses and dominated source integrals give continuity through k_b=0. If k_a stays positive, bounded transition amplitude implies O(k_b) cross section; the nonzero coefficient condition and possible forbidden transition/resonance qualifications are present. Excitation, de-excitation and energy conservation signs agree.

### Coulomb and the ordered one-dimensional proof (R10–R11)

The Yukawa first Born transform and its alpha_R=2mu|C|R/hbar² diagnostic are correct. Angular averaging of 1/|x−rn| gives 1/max(|x|,r). Thus no uniform finite-range contraction survives removal of screening. Rutherford agreement at nonforward angles is algebraic and nonuniform, and the forward integral diverges.

The singular-origin integral operator in (16.39) has weighted norm at most h²/6+|eta|h, so the regular solution exists with u=rho+O(rho²), u'=1+O(rho). Ordinary Picard bounds extend it over every positive finite interval. The logarithmic-phase residual in (16.40) is (−eta²±i eta)w/rho², which is integrable. The approximate basis matrix and inverse are uniformly bounded once rho>2|eta|+1; variation of constants gives an integrable O(rho^−2) coefficient. The terminal Volterra contraction constructs an exact conjugate basis with O(rho^−1) errors for both value and derivative. Its constant nonzero Wronskian proves basis independence, and a nonzero real regular solution has nonzero conjugate coefficients. Dividing u'+iu by u'−iu is stable since the latter asymptotic modulus stays at least A/2. This proves the fixed-s-wave sharp-cutoff rephasing theorem with its explicit limits. No complete angular Coulomb formula or uniform-in-ell theorem has been inferred.

For the 1D construction, the ordered integral of |U| B(y)^(m−1) gives B(x)^m/m!, and its first derivative has the stated extra k. The second derivative series is uniformly summable for bounded continuous compact U. The real ODE current proves |A|²−|B|²=1 and the reflection/transmission probabilities. The x^−2 one-sided tail reproduces Born's factorial mechanism; it does not prove arbitrary-coupling convergence of the unordered 3D series. The auxiliary real wave equation has the correct energy-dependent c(x)^−2, conserved auxiliary flux and possible negative density when V>E. It is explicitly separated from general Schrödinger time evolution.

### Hydrogen exact integrals and first-order predictions (R12–R13)

I independently normalized all five functions and checked their mutual orthogonality, radial/Cartesian Laplacians and energies. Small-sphere integration removes any fictitious point source, and their L² Laplacians put them in the declared free domain. These five eigenpairs are not claimed to exhaust the atom.

The radial electrostatic average gives Vss=C exp(−2R/b)(1/R+1/b). Differentiating the absolutely convergent auxiliary transform J_lambda gives all three form-factor expressions, including the imaginary Cartesian p sign. Same-regulator Coulomb transforms and finite-regulator Fubini justify the nonzero-transfer identity before removing the regulator. The interaction is singular and the dipole channel is noncompact; no remainder is borrowed from the compact-potential theorem.

The summed four-state strength simplifies to 128 gamma² b²/[s(s+c)^5]. Excitation includes L/K. The elastic angular substitution and the excitation substitution (L/K)dOmega=pi ds/K² give (16.52)–(16.53). Differentiation of the stated primitive yields exactly 1/[(y−1)y^5]. Expanding its lower endpoint gives log epsilon+25/12, and its upper tail is O(y^−5), proving the high-energy expression at fixed positive d*. Uniform bounded threshold integrands give (16.55). The transition dipole coefficient 128sqrt(2)b/243 and its 1/R² potential tail explain why the absolute interaction norm diverges logarithmically. The first-order hydrogen formulas remain model predictions without a proved full-atom error bound.

### Historical ray calculation (R15)

With the repaired overall phase, the opposite dipoles give twice a cosine in the adopted ray functional. Substitution gives −Ci(|z|r0), and integration by parts controls the tail by 2/T. Splitting at one gives the logarithmic singularity with an O((zr0)²) remainder bounded by (zr0)²/4. Its squared projection average is |D|²/3. The excluded core, divergent resonant ray set and original coefficient normalization are explicitly retained. The dimensionless Phi is not mislabeled a plane-beam cross section.

## Seven solutions

All seven questions and answers were independently checked: translation versus relative-center interference; real point-interaction matching and unit flux; positive roots of tan s=s versus its poles; reversed speed ratios and multiplet preparation averages; the screened hydrogen finite forward limit; Poisson constrained likelihood with the repaired A>0 condition; and the cutoff-ratio phase with stable division. Their required qualifications are supplied. No main theorem's missing proof has been delegated to an exercise.

## Executed independent artifacts

`ch16-review-independent.py` and `ch16-review-results.json` are independent of author code, result JSON and figure generator. Python 3.13.5, NumPy 2.2.6, SciPy 1.16.0, SymPy 1.14.0, mpmath 55 digits. Dimensionless tests use a=b=1; hydrogen mu/m_t=1 and gamma²=1. The recorded output contains the exact manuscript hash checked.

- Exact symbolic residual zero for both transition form factors and the excitation primitive; independent radial norm integrals equal one. Direct transform integrations agree at q=.01,.3,1,5,20.
- Second-order optical identity checked by an independent overlap-volume integral against angular integration at ka=.03,.2,1,3,9; maximum discrepancy below 2e−16 for unit step strength.
- Real attractive/repulsive radial models at 70 logarithmic wave numbers for each of seven couplings, including a resonance. Unitarity residual below 5e−16; all tested small-coupling error ratios below .793 of their proved bound. Independent low-k limits agree with the scattering lengths.
- Excited hydrogen totals from 55-digit endpoint evaluation versus direct angular quadrature at six energies from 1.00001 to 1000 times threshold: absolute differences below 1.2e−12 in sigma/(pi b²). The source threshold fractions are computed exactly.
- Independent integration of the regular Coulomb ODE for eta=.7 out to rho=1200 exhibits the rephasing, checked against the Gamma-phase benchmark. This finite test neither proves the asymptotic theorem nor introduces that optional special-function phase identification into the manuscript proof.
- Actual SVG paths were inverse-mapped using their tick coordinates, with logarithmic abscissae treated logarithmically. All 11 scientific curves/threshold lines were checked, comprising 12/49/65/63 ball vertices, 28/3/50/2 low-energy vertices and 64/59/2 hydrogen vertices. Maximum discrepancy is below 9e−8 data units. Axis and normalization conventions agree with captions.

`ch16-review-channels.py` and `ch16-review-channels-results.json` separately test the multichannel signs and factors in a 27-position, three-channel finite quadrature model with k=.8,1.3,.6i. A real symmetric and a complex Hermitian matrix potential both satisfy the optical identity to below 3e−19; real-symmetric reciprocity residual is below 8e−20. The symmetric real cell regularization and angular quadrature are stated in the file. This is an algebraic diagnostic, explicitly not a continuum discretization convergence result.

The two small reviewer SVG inventory/tick scripts record the inspection method; they are diagnostic helpers. Numerical tests support the independently checked analytic proofs, and are not substituted for their general hypotheses or estimates.

## Actual visual/source inspection and limits

I actually viewed all three full final figure renders and their captions, plus representative 390-pixel left/right crops. Figure hashes were independently checked against the final manifest and stayed unchanged through the source repairs. They display the correct forward normalization, scattering-length curvature, averaged s-wave error rather than forward error, common absolute bound, hydrogen threshold and speed-weighted total. SVG coordinates were independently checked as above. Author browser validation and print results were read, but this review does not claim a fresh complete cross-browser/print/link acceptance run.

Controlling originals actually viewed: Born 1926a all five pp863–867; Born 1926b all 25 pp803–827; Göttingen all 15 pp146–160; Wentzel all four pp590–593; Lippmann–Schwinger pp474–475. Reading every source image here is not a claim to have reproduced every outside-scope original calculation or audited all later installments. These pages control receipt/convention, mean-square normalization, ordered iteration, auxiliary flux, outgoing angular asymptotes, channel wavelengths and threshold signs, historical dipole approximation, hydrogen functions/potentials/rational strengths/integrals/limits, screened Rutherford derivation and limiting-resolvent terminology. The German original and Delphenich translation are distinct sources. The positive-time convention and modern negative-time convention are translated explicitly. The source images, rather than their OCR, controlled the eq41 sign and eq44 exponent.

The final history reviewer must independently decide issue-closure versus public-availability assertions, institutional biography, reported communications and full publication-trail coverage. I have not inspected private letters, raw detector data or calibration records, nor established the accuracy of actual electron–hydrogen scattering predictions. The contemporaneous hydrogen p160 explicitly reports unavailable atomic-hydrogen measurements. No experimental curve is certified by the deterministic figure checks.

Open obligations remain: general wave-operator/packet/asymptotic-completeness theory, exact full-angular long-range Coulomb scattering, exchange and ionization, complete atomic channel truncation control, later Born corpus and full life portrait. The narrow stationary, radial and first-order results do not close these obligations.

## Final recheck

The author supplied the actual final freeze and `book/research/ch16-review-handoff.md`. I read all changed source/convention paragraphs, the added two free-box phase-space paragraphs in section16.1, and the revised Poisson question. The periodic momentum boundary realization and complete mode basis were checked directly at C14 Proposition14.5. The eigenvalue spacing h/L, interval-count discrepancy at most two, limiting dp/h density and product h^3 cell count are correct under the stated periodic normalization convention. Original Born pp807–808 were viewed to check the documentary connection.

The complete independent numerical/SVG checker and the channel checker were rerun after freeze. `ch16-review-results.json` records this exact final SHA256; saved console output is `ch16-review-run-output.txt`. The run completed without warnings after increasing the explicit oscillatory-transform quadrature subdivision limit to300. All four located repairs were rechecked in their actual final contexts. The chapter and result ledger retain the scope limitations; source-access failures are now labeled superseded, while original and translation editions remain distinct. A final independent SHA256 check still matched.

**Disposition: no further mathematical manuscript repair requested at this exact hash.** Separate historical acceptance, all open contribution obligations and any final presentation integration remain root responsibilities. Any substantive later alteration needs re-review of its affected proofs and a new hash; this verdict must not be transferred to a changed manuscript automatically.
