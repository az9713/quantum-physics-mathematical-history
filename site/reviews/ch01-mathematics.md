# Chapter 1 independent mathematical review

Date: 2026-12-08. Reviewer/model: gpt-6.1-sol. Scope: independent derivation prepared before inspecting the chapter; actual manuscript review is pending below. Files owned by this reviewer: this report and `ch01_math_check.py` only.

## Initial verdict and brief

**No chapter acceptance verdict yet.** At initial inspection, `book/chapters/ch01.html` was not available. This record is an independent reconstruction and a set of exact checks for the later frozen draft, not a claim that unwritten mathematics was verified. The controlling brief is `EDITOR_DOMAIN.md`, with its latest scope clarification; the verification protocol and science-editor five-part standard also apply. Scientific depth does not excuse omitted definitions, proof steps or limits.

The needed separation is: (i) exact finite counting, (ii) a large-N entropy density, (iii) thermodynamic identification of temperature plus a physical energy-element hypothesis, (iv) a large-cavity electromagnetic mode density, and (v) the later canonical oscillator reconstruction. These are different logical steps with different assumptions.

## Independent derivation

### 1. Finite counting is exact within a specified counting model

Let N≥1 labeled resonators share P≥0 identical energy elements of size ε>0. A configuration is an ordered tuple `(n_1,...,n_N)` of nonnegative integers whose sum is P. It does not record permutations of the identical elements. Write P stars and N−1 separators; the number of stars before and between the separators recovers the tuple uniquely. This bijection gives

`W_N(P) = binom(P+N−1,P) = (P+N−1)!/[P!(N−1)!]`.

The edge cases are W_N(0)=1 and W_1(P)=1. For example, N=2, P=2 has `(0,2),(1,1),(2,0)`, hence W=3. Equiprobability and the physical legitimacy of this counting are assumptions, not consequences of the bijection. This is not the counting of P labeled particles distributed among resonators, which would be N^P.

### 2. Leading entropy follows from explicit logarithmic asymptotics

For integer n≥1, monotonicity of log gives, by bounding the integral over every unit interval,

`∫_1^n log t dt ≤ log(n!) ≤ ∫_1^n log t dt + log n`.

Thus `log(n!)=n log n−n+1+r_n`, where `0≤r_n≤log n`. This is sufficient; a full Stirling expansion is not needed. Never write `n!≈n^n` as an asymptotically correct ratio statement: the omitted exponential is not a small relative correction.

For P≥1, use the exact identity `W_N(P)=[N/(N+P)] binom(N+P,P)`. Let x_N=P/N. Inserting the integral bounds yields

`log W_N(P) = N[(1+x_N)log(1+x_N)−x_N log x_N] + R_N`,

`R_N=−1+r_(N+P)−r_N−r_P+log[N/(N+P)]`.

In particular,

`|R_N|≤1+log(N+P)+log N+log P+log[(N+P)/N]`.

If P/N→x∈(0,∞), then R_N/N→0. At x=0 the same conclusion follows along sequences with P≥1 and bounded P/N using continuity of x log x at zero; the P=0 terms give zero exactly. Consequently, after choosing the entropy convention S_N=k log W_N,

`s(x)=lim S_N/N=k[(1+x)log(1+x)−x log x]`, with `s(0)=0`.

This is a limit for entropy per resonator. It is not exact finite-N entropy, nor a statement that W itself has relative error tending to zero when replaced by the exponential of the leading term. Discrete P prevents a naive ordinary derivative of the finite combinatorial entropy. An arbitrary interpolation using gamma functions would be an additional construction and would not make the thermodynamic formula exact.

### 3. Thermodynamic temperature gives the mean energy

Set u=εx, holding resonator frequency and ε fixed during energy differentiation. Assume thermodynamic equilibrium and the entropy identity `(∂s/∂u)_ν=1/T`. For u>0,

`ds/du=(k/ε){log(1+u/ε)−log(u/ε)}=(k/ε)log(1+ε/u)`.

The `+1` terms from the two product derivatives cancel. Then

`ε/(kT)=log(1+ε/u)`,

`u=ε/[exp(ε/(kT))−1]`.

The derivative is positive and `d²s/du²=−k/[u(u+ε)]<0`, supporting the local entropy maximum under energy redistribution. In the quantum radiation model ε=hν is a physical input; the statistical algebra does not prove it from classical mechanics. At fixed ν, kT≫hν gives u→kT; kT≪hν gives u∼hν exp[−hν/(kT)]. At T→0 with ν>0, u→0. The u=0 endpoint is reached as the positive-temperature limit, not by taking a finite derivative at zero.

### 4. Electromagnetic mode density is a thermodynamic cavity limit

A transparent modern calculation uses a periodic cube of side L, volume V=L³, allowed wave vectors `k=(2π/L)n`, n∈Z³, and two transverse polarizations for nonzero k. This boundary choice is a model and must be identified as a reconstruction rather than assigned to Planck's original method.

To justify the leading count, surround each lattice point by its unit cube. If R is the lattice radius and a=√3/2, the union of cubes centered at points in the radius-R ball contains the radius-(R−a) ball and lies inside the radius-(R+a) ball. Its volume is the number of lattice points. The difference from `(4π/3)R³` is therefore O(R²) for large R. The finitely exceptional zero mode disappears after division by V. For a physical wave-number cutoff K, R=LK/(2π), so

`lim_(L→∞) N_modes(K)/V = 2(4πK³/3)/(2π)³ = K³/(3π²)`.

With `K=2πν/c`, the cumulative count per volume is `8πν³/(3c³)`. Differentiation of this limiting function gives

`g(ν)=8πν²/c³`.

Equivalently, counts in a fixed nonzero frequency interval are obtained by subtracting two cumulative limits. A finite cavity has discrete frequencies, so the smooth density is not an exact finite-volume identity. Reflecting-cavity derivations need their own boundary/mode argument; special coordinate-plane modes cannot simply be counted with a universal two-polarization rule without qualification.

Assigning the thermal mean u to each electromagnetic mode in the modern reconstruction gives

`ρ_ν(T)=g(ν)u=8πhν³/[c³(exp(hν/(kT))−1)]`.

This should not be silently identified with the original historical derivation of the resonator/radiation relation. The latter uses classical radiation theory as a separate input. “Resonator” and “cavity field mode” need distinct definitions before a modern equivalence is argued.

### 5. Canonical reconstruction is exact under its additional assumptions

Assume levels E_n=nε for n≥0 and canonical probabilities proportional to exp(−βE_n), β=1/(kT)>0. Setting q=exp(−βε)∈(0,1), the finite geometric sum `(1−q^(M+1))/(1−q)` tends to

`Z=1/(1−q)`.

The weighted series can be evaluated without unjustified differentiation: `n=Σ_(j=1)^n 1`, so nonnegative finite partial sums and monotone passage to the limit give

`Σ_(n≥0) n q^n = Σ_(j≥1)Σ_(n≥j)q^n = Σ_(j≥1)q^j/(1−q)=q/(1−q)²`.

Therefore `⟨E⟩=εq/(1−q)=ε/(exp(βε)−1)`. This exact canonical result agrees with the thermodynamic counting result, but it uses canonical weights and a spectrum as assumptions. A later quantum harmonic oscillator has a zero-point offset ε/2; its total mean energy includes that offset, while the thermal excitation energy above the ground state has the expression above. The chapter must not claim to have proved the oscillator spectrum before that proof is supplied.

### 6. Density transformations and units

For vacuum λ=c/ν, positive energy in corresponding intervals requires `ρ_λ(λ)dλ=ρ_ν(ν)|dν|`. Since `|dν/dλ|=c/λ²`,

`ρ_λ(λ,T)=ρ_ν(c/λ,T)c/λ²=8πhc/[λ⁵(exp(hc/(λkT))−1)]`.

The frequency density has SI units J m⁻³ Hz⁻¹; the wavelength density has units J m⁻⁴. The density of modes has units m⁻³ Hz⁻¹ and the mean resonator/mode energy has units J. The exponential argument is dimensionless because hν and kT are energies. Simply replacing ν by c/λ without the Jacobian is incorrect. Their maxima are not images of one another under ν=c/λ because the densities refer to different measures. Radiance, energy density and emitted flux likewise require angular factors and separate definitions.

### 7. Additional results need their own full proofs

If the draft includes the Stefan–Boltzmann coefficient, the route `∫_0^∞ x³/(e^x−1)dx=6Σ_(n≥1)n⁻⁴=π⁴/15` needs both an interchange justification and a derivation of the zeta value beyond the declared baseline. Numerical integration is a check, not that proof. If frequency/wavelength peak constants appear, derive the equations, demonstrate the relevant root/maximum and reproduce any printed numeric root with saved executed code.

## Source access and historical technical checks

Sources inspected externally through web extraction, not from local project PDFs:

- [Planck's December 1900 paper, English translation credited to D. ter Haar's *The Old Quantum Theory*](https://www2.fisica.unlp.edu.ar/materias/fisica4gral/2012/planck1900.pdf), PDF pp. 3–5: counting; energy elements; resonator/radiation relation; entropy-temperature relation; explicit statement that equal-complexion probabilities ultimately require empirical testing. The extracted equations lose fraction formatting and at least one factor, and the extracted k exponent is wrong. These OCR issues must not be copied into prose. I did not verify all mathematical glyphs against page images or the original German 1900 scan.
- [Planck's 1901 paper, German Wikisource transcription](https://de.wikisource.org/wiki/Ueber_das_Gesetz_der_Energieverteilung_im_Normalspectrum), §§3–10, printed pp. 556–561: finite complexion count; equal-weight assumption; entropy; radiation relation; Wien scaling and ε=hν; resulting spectrum. This is a transcription, not an independently collated facsimile. Its general proofread notice is not proof that each equation is correct.

Those source passages support the historical distinction: finite equal-element counting and equal statistical weights are physical premises; the spectrum follows with thermodynamic and radiation relations. The modern cavity and canonical reconstructions above are independent pedagogical arguments. They must not be labeled Planck's original exact method. The short 1900 exposition and expanded 1901 presentation must be cited separately. This report has not audited experimental datasets, priority disputes, interpersonal history, or the full radiation-theory paper underlying the classical resonator relation.

## Independent executed checks

`ch01_math_check.py` enumerates small exact compositions, checks the integral factorial bounds, compares finite combinatorial entropy with the proved remainder bound, checks canonical sums, and checks the frequency/wavelength algebra in dimensionless variables. It ran successfully with the workspace's `python` command on 2026-12-08. These tests supplement the derivations above and cannot prove a general theorem or validate an unwritten figure.

Actual output:

```text
Counted 40 finite composition cases; factorial integral bounds checked n=1..499.
Entropy at P/N=2, units k=1: N, exact s_N, limit-minus-exact, proven bound
10 1.61195950263 0.297583002251 1.07981270369
100 1.86835874908 0.0411837558001 0.177058823159
1000 1.90427371175 0.00526879312953 0.0246136375948
10000 1.90890050507 0.000641999817604 0.00315213928738
Canonical sums: 4 q values passed. Frequency/wavelength algebra: 9 cases passed.
```

The initial wavelength spot check used a 10⁻¹⁴ relative tolerance and failed at exponent arguments near 100 because algebraically equal floating-point evaluation orders round differently. The tolerance was changed to 10⁻¹³ with an explicit comment; the analytic Jacobian proof was unchanged. This records a numerical-test precision correction, not a repaired chapter equation.

## Actual manuscript review

### Located review — 2026-12-08

**Verdict: yes after two short proof/premise clarifications. No erroneous main equation, count, sign, density transformation, or printed numerical value was found.** The target reader can follow the independent counting, entropy limit, thermal derivative, conditional frequency scaling, cavity lattice bound, limits and canonical sums. The chapter carefully distinguishes exact finite counts, entropy-density asymptotics and physical hypotheses. The two issues below prevent saying that every required intermediate argument and premise is already explicit under the project's strict contract.

Reviewed artifact: `book/chapters/ch01.html`, initial saved 210-line draft, SHA-256 `678902F203D430FFD43570ACCB8B427FD3A3839E5DE820ABD0ED7C4DFF7895B4`. Later modifications require the recheck below rather than silently inheriting this verdict. Also inspected `book/figures/ch01_figures.py`, `ch01-complexions.svg`, `ch01-spectrum.svg`, the companion spectrum PNG and `book/code/ch01-results.json`.

#### Blocking proof/premise clarification 1 — show the Maxwell mode mechanism

Location: `book/chapters/ch01.html:125`.

Quoted passage: “Vacuum Maxwell equations give ... and require electric polarization perpendicular ... Opposite wave vectors are both counted ...”. The results and factor two are correct, but their mechanism is asserted rather than calculated. Missing science-editor part: the explicit intermediate proof. The baseline includes Maxwell equations, not an exemption from showing a consequential use of them. The following replacement supplies the small calculation without importing quantum field theory:

```html
<p>The wave vector has units inverse length. Write a nonzero-frequency plane wave as electric and magnetic amplitudes \(\boldsymbol e,\boldsymbol b\) multiplying \(e^{i(\boldsymbol k\cdot\boldsymbol r-\omega t)}\). The source-free vacuum equations give \(\boldsymbol k\cdot\boldsymbol e=0\), \(\boldsymbol k\times\boldsymbol e=\omega\boldsymbol b\), and \(\boldsymbol k\times\boldsymbol b=-\omega\boldsymbol e/c^2\). Taking a second cross product gives \(\boldsymbol k(\boldsymbol k\cdot\boldsymbol e)-|\boldsymbol k|^2\boldsymbol e=-\omega^2\boldsymbol e/c^2\). For a nonzero electric amplitude, transversality therefore implies \(\omega=c|\boldsymbol k|\) on the positive-frequency branch. The plane perpendicular to nonzero \(\boldsymbol k\) has two independent polarization vectors.</p>
<p>For one polarization and an unordered pair \(\{\boldsymbol k,-\boldsymbol k\}\), a real spatial field has two coefficients, multiplying \(\cos(\boldsymbol k\cdot\boldsymbol r)\) and \(\sin(\boldsymbol k\cdot\boldsymbol r)\). The Maxwell wave equation makes each coefficient satisfy \(\ddot q+\omega^2q=0\). These are two real harmonic modes for the pair, hence four with two polarizations. Equivalently, counting both opposite lattice points and assigning two modes to each point gives the same four. There is no further doubling for reality. The exceptional zero-frequency sector contributes only a finite count and disappears after division by volume.</p>
```

#### Blocking premise clarification 2 — identify the canonical entropy prescription

Location: `book/chapters/ch01.html:178`.

Quoted passage: “The entropy agrees as well. Since ... direct substitution into ...”. The subsequent entropy algebra is correct, with convergent sums because the energy moment has already been evaluated. However, canonical weights alone do not define the entropy functional. The new functional must be identified as a definition/statistical prescription rather than inferred without comment from the earlier microcanonical entropy. Missing science-editor part: a precise statement of the premise. Replace the opening paragraph with:

```html
<p>For this canonical cross-check, define the ensemble Gibbs entropy by \(S_G=-k_B\sum_{n=0}^{\infty}p_n\ln p_n\). This is an additional statistical entropy prescription. For equal probabilities on a finite set it gives \(S_G=k_B\ln W\), agreeing with the earlier microcanonical convention. Here \(p_n=(1-q)q^n\), and both normalization and the first moment have been proved finite. Substitution therefore gives</p>
```

The finite-uniform check follows immediately from W identical probabilities 1/W. The existing two-line calculation (1.32), with its logarithm substitutions, then completes the claimed agreement at the selected scope. This review does not demand an unconditional theorem deriving thermodynamic entropy from canonical weights.

#### Small clarity repairs

- `book/chapters/ch01.html:43`, “approaches \(aT\) at high \(T\)”: replace with “satisfies \(U/(aT)\to1\) as \(T\to\infty\).” This avoids suggesting \(U-aT\to0\); the exact expression instead has a constant next term. The later chapter already uses ratio asymptotics correctly.
- `book/chapters/ch01.html:88` and `:196` introduce gamma/log-gamma notation without defining it. Add: “For positive integer \(m\), the numerical routine evaluates \(\ln\Gamma(m)=\ln[(m-1)!]\); no noninteger gamma-function identity is needed for this table.” The exact combinatorial object remains (1.7). Alternatively, use a saved sum of logarithms of consecutive integers and avoid gamma notation entirely.
- `book/chapters/ch01.html:30` can make the notation translation explicit: “In the scanned October expression, \(S''=\alpha/[U(\beta+U)]\). Our concave parameterization is \(\alpha=-a\), \(\beta=b\).” The sign used by the chapter is already correct; this is an attribution/convention aid.
- `book/chapters/ch01.html:103` asserts monotonicity in temperature. A one-line check makes it reproducible: \(dU/dT=\epsilon^2 e^{\epsilon/(k_BT)}/[k_BT^2(e^{\epsilon/(k_BT)}-1)^2]>0\). This is an elementary supporting check, not a defect in the formula.

### What was independently checked

| Chapter passage | Independent assessment |
|---|---|
| §§1.2, equations (1.2)–(1.5) | Curvature sign, a/b units, partial fractions, integration constant, imposed high-energy boundary, exponent and thermal result correct. The boundary is stated as an assumption rather than attributed as an independently proved microscopic property. |
| §1.3, equation (1.7) | Exact stars-and-bars bijection, labeled-resonator/identical-element distinction, N=1 and P=0 edges correct. |
| §1.4, equations (1.9)–(1.13) | Integral inequalities, −1 constant in the remainder, logarithmic bound, bounded-ratio argument and y=0 endpoint all correct. No unjustified derivative of finite factorial entropy is used. |
| §1.4, equations (1.14)–(1.17) | Both product derivatives, cancellation, negative curvature, inverse-temperature relation and energy solution correct. |
| §1.5, equations (1.18)–(1.19) | Fixed entropy reference and universal k are stated. Strict increase gives injectivity; the scaling functional equation forces a single positive action constant. This is explicitly conditional, not a classical proof of quantization. |
| §1.6, equations (1.20)–(1.24) | Periodic lattice, enclosing-cube count, O(R²) error, division by volume, limiting measure, density and dimensions correct. Complete the short Maxwell/reality argument above. The thermal assignment to field modes is openly an additional model premise. |
| §1.7, equations (1.25)–(1.29) | Frequency/wavelength Jacobian and units, stationary-point calculation, low/high-x ratio limits, exact approximation errors, ultraviolet divergence, exponential integrability bound and T⁴ scaling correct. No zeta value or Stefan coefficient is smuggled in. |
| §1.8, equations (1.30)–(1.32) | Geometric sum, nonnegative rearrangement, exact mean energy and entropy algebra correct. State the entropy functional premise. Ground-state-offset discussion correctly distinguishes total from excitation energy. |
| §1.9 | The four solutions correctly distinguish labeled elements, include the angular-frequency Jacobian, derive the signed Wien criterion and distinguish entropy-density convergence from multiplicity relative convergence. Define integer gamma notation as noted above. |

### Actual computations and scientific figures

The independent checker was extended to read the actual saved outputs without rerunning or mutating the chapter's generator. It recomputes finite multiplicities with exact integer binomial coefficients, then 50-digit Decimal logarithms, instead of sharing the author's `lgamma` evaluation. All four entropy rows agree; the maximum discrepancy is 1.15×10⁻¹⁵. All twelve dimensionless table numbers and all three historical-row residuals agree with independent 50-digit calculations. Printed roundings in the HTML were compared with the saved values and are correct.

The actual SVG count diagram was parsed as XML: all fifteen tuple labels were decoded independently from the following six dot/bar elements. Every label matches its encoding and the set is exhaustive for N=3, P=4. The SVG was rendered through CairoSVG and visually inspected: no missing row, incorrect ordering, clipped symbol or misleading encoding was found.

The actual spectrum SVG was also rendered and visually inspected, along with the saved PNG. The generator uses the stated functions on 1,800 points from x=0.035 to 12. The logarithmic left axis, common normalization, right-axis limit at one and check-point locations match the caption. Planck exceeds Wien and equipartition exceeds Planck for x>0, as follows analytically from the formulas and is asserted on the sampled grid. The visible agreement of the two high-x curves is the expected limit, not hidden independent rescaling. These are scientific-figure checks; browser-specific mobile/print layout and MathJax rendering were not inspected by this reviewer.

Latest executed independent output added:

```text
Actual saved outputs: all 4 finite entropy rows checked using exact integer binomials and 50-digit logarithms; maximum discrepancy 1.15e-15.
Actual saved outputs: 3 historical residuals and 12 dimensionless numbers independently checked with 50-digit Decimal arithmetic.
Actual SVG: all 15 labels independently decoded from the following six dot/bar elements; all correct and exhaustive.
```

### Expanded primary-source inspection for the actual chapter

The initial external-transcription limitations remain documented above. For this actual-draft review, local primary-source access was better:

- Visually inspected the actual German October reprint, `book/sources/primary/planck1900_oct_de.pdf`, PDF pages 2–3, visible printed pp. 688–689. The curvature has original numerator α, denominator U(β+U); the next page explicitly gives dS/dU=1/T and the spectral expression. Modern sign parameterization and imposed integration boundary in the chapter are sound. This does not certify every historical statement on the first page.
- Read the extracted German text of `planck1901_de.pdf`, PDF pages 3–9, and visually inspected PDF page 9, printed p. 561. The entropy-scaling statement, ε=hν, entropy derivative, mean energy, frequency spectrum and wavelength spectrum agree with the chapter. Extraction alone was not trusted for equation glyphs. The earlier counting and entropy sections were compared with the independently reconstructed mathematics; this is not a full facsimile collation of all eleven pages.
- Visually inspected `rubens_kurlbaum1901_en.pdf`, PDF page 14, printed p. 348, including Table II's 500 °C row and conclusion. The row is observation 64.5, Wien 96, Lummer–Jahnke 65.5 and Planck 63.8, as printed in the chapter. The table identifies λ=51.2 μm. The conclusion supports the chapter's qualification that more than one candidate formula agreed well. The percentages are derived residuals on the paper's detector scale; no statistical significance or absolute radiance inference is being certified. Apparatus calibration, selection effects and the full normalized-data reduction were not independently rederived by this mathematical review.

### Structure and what already works

The chapter's strongest feature is its sequencing: experimental constraint, conditional October ansatz, exact December count, proved macroscopic limit, conditional frequency scaling, separate mode reconstruction, density Jacobian, then modern canonical comparison. The mathematical dependencies are visible and do not force a later quantum framework into Planck's historical reasoning. Definitions, unit checks and limitations are generally local. The physical assumptions are distinguished from deductions more carefully than in many standard introductions.

The two diagrams show mechanisms or asymptotics that prose alone would make harder to inspect. Every displayed numeric table has a saved computation, and the finite-entropy bound is proved rather than inferred from a plot. No proof is assigned to an unsolved exercise.

### Repair recheck

**Final bounded acceptance — 2026-12-08: accepted for the mathematical/scientific scope actually reviewed.** The saved chapter after repairs has SHA-256 `887818218A68B8C43E536985A79DFFB0F058B74A3074DA6A719BA6E93E4EED5A`. I re-read the changed passages in the actual saved file rather than accepting the author's description of the changes.

Both blocking issues are resolved:

- `book/chapters/ch01.html:126` through the real-mode paragraph at `:130` now substitutes a plane wave into the vacuum Maxwell divergence/curl equations, derives transversality and positive-frequency dispersion, and counts the real sine/cosine oscillator coordinates for each unordered ±k pair and polarization. The signs and factor count are correct. Two polarizations times two real oscillator coordinates per pair is the same count as two polarizations times the two signed lattice points. The use of a transverse radiation vector potential is within the declared classical Maxwell setting, for nonzero modes; it does not introduce a quantum premise.
- `book/chapters/ch01.html:184` explicitly defines the canonical Gibbs entropy and identifies its thermodynamic use as an additional statistical prescription. The subsequent convergent-series algebra and its comparison with the limiting microcanonical entropy are therefore correctly scoped.

The smaller repairs are also present: `:30` gives the October α=−a, β=b mapping and distinguishes the later inverse-temperature notation; `:43` now states U/(aT)→1; `:89` defines the integer gamma-function evaluations. The nearby-integer P note at `:47` preserves the distinction between the historical prescription and the exact integer counting theorem. The observed primary-source scaling equations and tabulated data still agree with the reviewed mathematics. No principal formula changed in these repairs.

The independent checker ran again successfully against the actual saved JSON and SVG. Its exact-integer/50-digit checks retain the 1.15×10⁻¹⁵ maximum entropy-table discrepancy; all recorded dimensionless values, historical residuals and fifteen dot/bar encodings pass.

**No unresolved material mathematical defect remains in Chapter 1 within this review's scope.** The acceptance covers the stated conditional arguments, elementary auxiliary proofs, four exercise solutions, saved numerical results, figure construction/data and independently rendered scientific SVG content. It does not claim absolute correctness, prove the physical postulates from classical mechanics, validate the full experimental apparatus and uncertainty model, certify every historical assertion or source page, or inspect browser-specific MathJax/mobile/print behavior. Those latter review tracks remain separate. Nothing in this Chapter 1 acceptance marks the whole book complete or certifies a later uninspected revision.
