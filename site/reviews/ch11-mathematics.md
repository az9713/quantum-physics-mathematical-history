# C11 independent mathematical and scientific-figure review

Date: 2026-12-08. Reviewer: gpt-6.1-sol, explicitly a different model from the chapter author. Scope: the actual complete first manuscript in `book/chapters/ch11.html`, all 44 numbered equations, seven complete problem solutions, three generated scientific figures, their generator and saved numerical data. Read-only review apart from this report and uniquely named independent checking/evidence files in this directory.

**Verdict: bounded mathematical acceptance of this saved manuscript. No blocking mathematical defect found.** Reviewed HTML SHA-256: `830cb868ed13f8976a851b6dbfcd3f016af80555da24791048318280a376eb75`. This accepts the claims actually stated with their hypotheses; it does not certify the full planned contribution corpus, all original publications, biography, reproduction rights, an unseen supplement, or the whole book. C11-S01 remains unfinished.

## Independent evidence

`ch11_math_check.py` imports neither the author generator nor its coefficient routines. The final run passed **519 assertions**. It constructs exact nearest-neighbour oscillator paths, solves the formal eigenvector recursion with normalization through second order, and independently contracts coordinate matrix elements between those vectors. It separately solves finite-level linear-response equations, performs the shifted-index rotator substitutions, reconstructs numerical projection matrices from padded nearest-neighbour paths, and checks actual saved SVG paths.

- Exact quartic energy coefficients were checked for labels 0–12; the full first- and second-order eigenvector residuals and norm equations were checked component by component.
- Exact nearest-neighbour amplitudes through first order, third-harmonic amplitudes through second order, and first-order five-step cancellation agree with the manuscript. This is an independent eigenvector calculation, rather than reuse of the chapter's nonlinear-force path argument.
- All 81 saved numerical coupling rows and all three lowest levels agree with independently reconstructed matrices to at most `1.3633538742396922e-13` in energy units ℏω₀. Independent N=60 versus N=100 differences reach `1.028066520802895e-13`; differences at this precision depend on the numerical path. The manuscript correctly does not turn such agreement into a rigorous infinite-operator spectral error bound.
- **605 actual SVG data-path vertices** were checked, including both quartic-energy curves, all three logarithmic error curves and both rotator curves. After the plotting coordinate transformation, the largest discrepancy is `8.989898674371943e-7` SVG points, consistent with serialized-coordinate rounding. This check reads the saved SVGs, not only plotting instructions.
- I actually viewed all three PNG companions and the three saved browser figure/caption screenshots at width 1440. Matrices, axes, signed-direction explanations, legends, log scales and captions agree with the computed quantities; no clipping is visible in those inspected views. These screenshots were produced by the author, not captured by this reviewer. I read the author's rendering-validation JSON as reported evidence; I did not independently rerun the browser/MathJax, mobile or print checks. Visual acceptance is limited accordingly.

## Located mathematical assessment

### §§11.2–11.3: transition algebra and the quantum condition, equations 11.1–11.7

Frequency telescoping and the time factor of a composed transition are correct. The chapter explicitly postulates the product instead of pretending that frequency matching proves its unique physical necessity. The rescaled-product counterexample supports that limited point. On the defined domain of finite-support sequences, finite-band arrays preserve the domain; all sums needed for associativity, conjugate-transpose adjoints and product differentiation are finite. No unsupported boundedness, self-adjointness or closure conclusion is drawn. Phase transformations and the surviving closed-loop phase are correct.

The classical Fourier action and upward-minus-downward sign in the sum rule have the correct factors of 2π and ℏ. With the stated signed frequency, `P_nk = i m ω_nk X_nk` yields the diagonal commutator `2 i m Σ_k ω_kn |X_nk|²`; its sum-rule value is iℏ. That is not the full CCR. The diagonal-addition counterexample is explicitly algebraic and acknowledges that it need not preserve the separate mechanical equations. Its scope is accurate.

### §11.4: harmonic ladder, equations 11.8–11.11

The connected, nondegenerate ladder and lower boundary are declared extra structure. The recurrence gives `b_n = n ℏ/(2mω₀)` with the correct endpoint. All matrix entries of the full commutator and mechanical energy are accounted for, including cancellation of two-step off-diagonal terms. The energy's additive reference is specified through the mechanical Hamiltonian. The ladder-domain representation and the zero-point term are correct; finite exact canonical matrices and a classical radiating zero-point orbit are not asserted. Independent exact finite-path checks stayed safely below the artificial upper boundary.

### §11.5: quadratic-force model, equations 11.12–11.17

The coupling dimensions, diagonal displacement, second-harmonic denominator and first-order absence of an adjacent frequency shift are correct. The minimal-order descending paths give the stated factorial factor and recursion; diagonal insertions or reversals cannot contribute at that leading order. Missing negative labels are correctly excluded. The logarithm estimate proves the displayed fixed-r correspondence bound on its stated domain `n ≥ 2(r−1)`; it is not claimed uniform in arbitrary harmonic number. The cubic potential is correctly identified as globally unbounded below. Formal local perturbation coefficients are not represented as a stable bound-state spectrum or a convergent series.

### §11.6: quartic model, equations 11.18–11.31

The intermediate-normalization recursion has the correct gaps, signs and finite-support property at each fixed order. The complete four-step table, both energy-denominator sums and their low-label zero factors are correct. The first two energy coefficients and their adjacent differences reproduce equations 11.25–11.26. All retained terms have energy or angular-frequency dimensions as appropriate.

The formal normalization and orthogonality arguments are valid coefficientwise. The two first-order adjacent-amplitude paths give −6n in equation 11.27. The first-order five-step terms cancel. The three placements of the first-order coordinate correction in equation 11.29 form the full required net-three-step path sum. Combining that sum with the frequency correction gives `d_n/c_n = −39(n−1)s²/(8ω₀²)`. My independent normalized-eigenvector calculation obtains the same second-order third harmonic, including its sign and coefficient. The cosine versus complex-amplitude factor of two is necessary and is correctly applied. No convergence or analytic unitary-transformation theorem is claimed.

### §11.7: original rotator, equations 11.32–11.38

The difference recurrence, zero-radiation boundary prescription, proposed energy and adjacent energy-frequency consistency are correct within the historical model. The later periodic planar-wave example is specified separately and is not conflated with that original prescription or with a complete modern constrained-rotor quantization.

I independently read the actual p. 892 image and reconstructed every shifted label in the six-term equation (30), equation (31) and the precession equation (32). In the chapter's notation, the required distinction is indeed `b(n,n−1;u,u+1)=B⁻_(n,u+1)`. Literal substitution gives `(2n+3)/(2n+2)` times R² in the printed radius condition, independently of the interior precession label. It gives the exact n=2,u=0 example 7/6 and the six stated amplitude squares. Both terms of the off-diagonal identity have the claimed common radicand, and the precession difference is R²u/n. Replacing every denominator by n(n+1) would preserve the radius normalization but alter that precession test, as Problem 7 shows.

Thus the literal-print mismatch is verified. This review **does not identify its historical cause** or establish a corrected full solution. The chapter appropriately neither silently repairs the original nor claims its author supplied a uniqueness proof.

### §11.8: conservation and causal response, equations 11.39–11.44

The polynomial energy theorem correctly requires the full central commutator and a derivation on a common invariant algebraic domain. Repeated product commutation gives the symmetrized monomial derivative and exact kinetic/potential cancellation. The r=1 endpoint avoids a spurious negative power. It is not advertised as an existence theorem for unbounded dynamics.

The finite-level response model explicitly introduces its Hamiltonian coupling, state-evolution postulate and expectation prescription. Direct solution of the scalar density equations independently confirms both denominators and signs in equation 11.42 and the polarizability in equation 11.43 for Hermitian complex coordinate examples. The upper-half-plane switch-on gives remote-past convergence and the stated unique causal first-order solution. Resonant boundary values and physical linewidths are appropriately excluded from the elementary division argument. The finite-sum high-frequency remainder bound follows from a genuine geometric-denominator estimate, with its stated `|z| > ω_*` restriction. Its free-charge leading term needs the selected-level sum rule; the manuscript explicitly retains the finite trace obstruction against imposing that sum rule at every finite-model level.

### §11.9: all seven complete solutions

The phase choice and loop invariant, two-sided-ladder obstruction, exact truncated-oscillator rank-one defect and operator norm, finite trace argument, ground-state energy denominators, large-label scale `|g|n`, two-level signed response and denominator-alteration test are correct. These solutions supply the requested proofs and do not assign a necessary derivation to the reader. The finite-support convergence statement for a truncated ladder is kept distinct from operator-norm convergence.

## Primary-source inspection and remaining obligations

I actually inspected **original German journal images pp. 882–893**, including the frequency/product passages, quantum condition and antecedent footnote, oscillator recursions, printed quartic coefficients, rotator frequency/energy, all spatial-intensity equations and the closing uniqueness qualification. The images of pp. 882–884, 887–889 and 893 were independently rendered from the local original PDF into uniquely named evidence files in this review directory. Images 885–886 and 890–892 were inspected from the existing research files. Selected PDF text extraction was also used, with image collation controlling the technical factors and indices.

Those pages support the technical original-result mappings used here. In particular, p. 886 credits W. Kuhn and W. Thomas; p. 887 gives the Kramers dispersion/high-frequency comparison; p. 890 prints the retained oscillator coefficients and explicitly qualifies the energy-conservation calculation; pp. 891–893 support the carefully bounded rotator discussion. Modern finite-band domain proofs, normalized-state perturbation reconstruction, full-CCR conservation and the causal density-matrix model are correctly identified as later/modern additions, rather than proofs actually printed in 1925.

I did not independently inspect the originals of the two Kramers notes, full Kramers–Heisenberg inelastic-scattering paper, Thomas/Kuhn arguments, Born/Born–Jordan predecessor papers or disputed aperiodic sequel. I did not transcribe the Pauli letter or verify its rights permissions. Bibliographic metadata and life-history statements outside the inspected technical source passages remain under the separate history/source review. Linking those publications is not equivalent to reconstructing every contribution. The chapter and ledger explicitly keep **C11-S01**, full primary-source collation, the source-critical cause of the rotator discrepancy and a sourced life portrait open. This acceptance cannot close them.

## Science-editor five-part assessment

1. **Precise claim:** formal identities, physical postulates, conditional theorems and literal-source tests are distinguished.
2. **Definitions:** signed angular frequencies, row/output convention, invariant domain, local coupling dimensions, normalization and cutoff models are supplied.
3. **Mechanism:** necessary algebra, perturbation paths, coefficient comparisons, density equations and solved exercises are present and independently checked.
4. **Hypotheses and boundaries:** lower ladder boundary, finite-band/formal domains, fixed-r limit, causal switch-on, full versus diagonal CCR and finite versus infinite models are explicit.
5. **Concrete evidence:** exact independent calculations, selected original images, all saved numerical grid values, actual SVG geometry and inspected saved visual renders support the bounded verdict.

Cross-model verification reduces correlated mistakes and exposes source/derivation gaps; it is not a formal proof assistant, exhaustive primary-source audit or guarantee of absolute correctness. This report records the actual inspected manuscript and computations, not certification of an absent continuation.
