# Chapter 5 independent mathematical and scientific-figure review

Date: 2026-12-08. Reviewer: gpt-6.1-sol, separately from the chapter drafter.

## Scope and initial verdict

Read the actual full `book/chapters/ch05.html`, sections 5.1–5.12, all 39 numbered equations and six worked solutions; `research/ch05-plan.json`; the full figure generator; saved numerical results; numerical and presentation check scripts/reports; `EDITOR_DOMAIN.md`; the verification protocol; and the science-editor skill. Applied its precise-statement, definition, complete-mechanism, boundary-case and concrete-evidence standard. This is a review of this actual chapter, not the uninspected remainder of the textbook, a complete Rutherford/Soddy/Geiger/Marsden career corpus, or biography certification.

Initial version SHA256: `7ce5eb05d9b0ae80e0bf1382cc7252147d2e2cef10c56eb61d4b8dc864498027`.

**Initial verdict: mathematical derivations and computed numerical results pass within their stated models; acceptance held for one empirical transcription and frame/notation repairs listed below.** The conditional premises—constant hazard, classical elastic point-Coulomb dynamics, independent thin-target encounters and apparatus response—are assumptions, not mathematical consequences of the historical measurements. Independent rederivation and model agreement do not prove those premises describe nature and do not guarantee absolute correctness.

## Located findings and repairs required

1. **Material empirical transcription: §5.10, original line 254, rate 1.6/min.** Rutherford's actual original p. 585 prints `·6 per minute`, hence **0.6/min**, per milligram of activity, on 3.14 mm², for the stated 3.3 cm nitrogen column and 19 cm air-equivalent absorption. Inspected both the full page and a high-resolution crop saved as `ch05-nitrogen-rate-crop.png`. OCR loses the centered decimal point and cannot determine this safely. Replace 1.6 with 0.6; no mathematical formula changes. Notified author and root promptly.
2. **Frame qualification: §5.8, equations (5.32)–(5.33), historical table and Fig. 5.4.** The detector's angle is laboratory Θ, whereas θ has explicitly meant relative/CM angle since §5.5. The historical sine-fourth reweighting uses the heavy-target identification θ≈Θ. State that approximation at the measurement equations and data, label measured historical angles Θ, and retain θ on the theoretical CM panel. For finite target mass use (5.20)'s laboratory cross section and Ecm=M Elab/(m+M) in the detector-acceptance integral. The data need not be numerically changed if the historical approximation is explicit. Figure 5.3 similarly needs the ideal-heavy-target convention explicit if its detector angle remains θ.
3. **Notation: §5.6, original line 143.** `e_{mathrm{orb}}` lacks a backslash; use `e_{\mathrm{orb}}`. This is not a change to the correctly stated eccentricity formula.
4. **Precision of comparison: §5.9, original line 243.** “Algebraic large-angle ... distribution” is loose on the bounded physical angular interval. Refer to the inverse-sine-fourth angular law and its exact threshold integral, rather than suggesting a θ→∞ asymptote. This is an exposition repair; the derived law and Gaussian-core limitation are correct.

No other material mathematical defect was found in the initially read complete chapter. Findings were sent directly to the responsible author; this reviewer did not edit the manuscript.

## Independent reconstruction and proof audit

### Decay, current measurement, branches and chains: §§5.2–5.3, (5.1)–(5.14)

The conditional constant-hazard increment with the stated differentiability gives p′=−λp and the integrating-factor solution uniquely. For λ>0 the survival integral is 1/λ and the half-life is ln2/λ; λ=0 is explicitly excluded from those finite quantities. Population is an expectation, not a continuously declining count of actual indivisible atoms. Independent indicators give both the mean and binomial variance. The current law distinguishes ion pairs from transported circuit charge, efficiency, collection/ionization yield and background; the two-point logarithmic estimator requires positive background-subtracted readings and constant response factors.

The finite-interval detection probability correctly integrates the survival loss. Constant feed and competing partial hazards are separate extensions. Partial hazards add to the loss rate and the branching probabilities are λj/Λ, under the stated mutually exclusive competing-channel model. These are conditional stochastic constructions rather than microscopic nuclear decay proofs.

The daughter solution follows from a positive convolution and integrating factor. I independently differentiated it, checked the zero initial daughter, took the λ2→λ1 limit, solved the peak condition and checked that at the peak A2=b A1. The slower-parent long-time activity ratio bλ2/(λ2−λ1) and its secular limit b are distinguished correctly. No cancellation formula is evaluated literally at a zero denominator.

The arbitrary finite one-way chain proof has the right denominator signs: direct differentiation cancels one denominator factor, while the leading coefficient in the Lagrange polynomial identity supplies the initial zero for j>1. These arguments establish the stated general j result; checking two or three species alone would not. The convolution supplies continuous dependence and partial-coincident-rate meaning. Equal rates give the factorial polynomial times exp(−λt), also valid at λ=0 with the natural initial-value interpretation. Branches and arbitrary initial populations are accounted for by linearity. The manuscript does not pretend this selected chain family is an arbitrary cyclic reaction network.

### Two-body dynamics and exact Coulomb orbit: §§5.5–5.6, (5.15)–(5.27)

Independent center-of-mass substitution gives the reduced kinetic energy and Ecm=M Elab/(m+M), with no missing factor of two. Transforming the outgoing relative velocity gives the stated projectile laboratory components and recoil energy. Differentiation of the quadrant-correct angle gives (1+ρcosθ)/(1+2ρcosθ+ρ²). The solid-angle Jacobian includes the additional sine ratio; for 0<ρ<1 it is positive. For heavier projectiles it changes sign and both preimages must contribute with absolute Jacobians. The stopped equal-mass endpoint is properly excluded from a direction assignment.

For U=κ/r, the radial force, angular momentum and Binet equation have the correct repulsive sign. The completed-square energy relation fixes C and eccentricity, rather than leaving the orbit's energy unconstrained. The physical positive-u branch is selected. The endpoint/time argument establishes an actual complete scattering trajectory, not merely a polar conic segment: the simple endpoint zero makes ∫r²dφ diverge, the time map is monotone in the interior and the incident speed follows from conserved energy.

The asymptotic velocity directions produce θ=π−2φ∞; the incoming velocity is opposite its incoming radial vector. This yields b=(κ/2E)cot(θ/2). The head-on case is derived separately instead of dividing by L=0. Solving the turning-point quadratic gives rmin=a+√(a²+b²). The dimensions are consistent: κ has units energy×length, a and b are lengths, eorb is dimensionless, L is angular momentum, and dσ/dΩ has units area per solid angle.

### Cross sections, apparatus and statistical inference: §§5.7–5.8, (5.28)–(5.37)

The annulus-to-solid-angle Jacobian gives (κ/4E)²csc⁴(θ/2), and explicit integration gives πa²cot²(θ0/2). The unscreened forward divergence is not misrepresented as a normalized probability distribution. The attractive problem has a different physical orbit/endpoint but the same magnitude law for b>0; this establishes the stated sign ambiguity without asserting an attractive zero-impact collision is regular.

The selected finite-angular cross section supplies a finite Poisson optical depth and P(at least two)=1−(1+τ)e−τ. Its small-τ expansion is correct, and it is qualified as a selected-event model, not a theorem controlling all compounded Coulomb deflections. Measurement normalization, projected detector area and depth/energy/acceptance response are sound subject to the frame correction above and stated first-order thin-target assumptions. The finite acceptance is an approximation when replaced by a central value.

The fixed-k binomial-to-Poisson proof uses valid logarithm bounds; the resulting series is normalized and its moment sums converge. The background estimator's variance correctly squares the exposure ratio. A subtracted signal is not itself Poisson and can be negative; the manuscript preserves that distinction. Charge inversion has the correct angular sine square and square root of the normalization; its differential contains cot(θ/2)dθ, not one-half that term. Count and charge uncertainty formulas are local/ideal contributions, not a full experimental confidence analysis. Dependence on incident fluence, acceptance, energy, target column and efficiency remains visible.

### Screening and limits of nuclear inference: §§5.9–5.10, (5.38)–(5.39)

The screened neutral-sphere potential vanishes at its boundary, its derivative matches the force, the close-force correction is (r/Ra)³ and the constant potential shift is separately controlled by κ/(ERa). The distinct diffuse-positive-sphere impulse model gives κb√(Ra²−b²)/(ERa³) and the maximum κ/(2ERa); it is explicitly weak-deflection and is not presented as a complete Thomson-atom exclusion theorem.

The small-angular Gaussian model yields the Rayleigh radial law and exp[−θ0²/(2s²)] tail by the stated substitution. It does not prove anything about rare tails outside that small-angle model. Closest approach is a model-dependent turning distance, not a measured nuclear radius. Gauss-law external equivalence and finite resolution prevent unqualified tomography. The 1919 discussion distinguishes contamination controls and hydrogen-like long-range events from identification of a complete modern reaction channel. These limitations are scientifically necessary, not optional caveats.

### All six solutions

Checked each complete solution independently: coincident-rate daughter peak and activity ratio; total branching-loss slope; dσ/dθ versus dσ/dΩ and their distinct small-angle powers/coefficient; exact finite angular acceptance; heavy-projectile maximum lab angle arcsin(M/m), turning point and double preimage; and the Ninc Z² scaling nonidentifiability. No required derivation is left to an unsolved exercise.

## Reproducible independent computation

Saved and ran `book/reviews/ch05_math_check.py`, importing no author generator. It performs 54 independent symbolic/numerical assertions, with SymPy and 65-decimal mpmath arithmetic. This includes two/three-species ODE residuals and initial data, confluent rates, the lab-angle numerator, Coulomb Jacobian and integral derivative, screening force and turning radius. Direct positive-convolution quadrature independently reproduces the daughter values, avoiding the author's closed difference formula for numerical comparison.

All printed numerical outputs agree within 3×10−14 relative/absolute-scaled tolerance: decay constants, rows, peak time 8/3 days and peak 0.125992104989487; orbit 53.13010235415598 degrees and 3.23606797749979; all six original Table I background/decay corrections and sine-fourth reduced rates; Ke=1.43996454686678 MeV fm, κ=227.514398404952 MeV fm; head-on distance, both differential cross sections, independently quadrature-integrated threshold cross section, predicted 5128.82717553629 events and ideal relative charge error 0.00698169659751513. Unit conversion is 1 fm²=10−30 m². The 197/201 center-of-mass energy ratio is correct for the stated mass-number illustration.

Inspected the author's separate RK4/Simpson/Binet/finite-difference checks and saved outputs. These are useful independent numerical routes but finite samples do not prove the analytic statements. The original 1913 reduced values need not equal the paper's coarsely rounded correction columns; reconstruction correctly starts from the printed foil/blank rates. No row exposure times or uncertainty bars were fabricated.

## Actual scientific figures and rendering

Read the full generator and parsed all four actual SVGs, then actually viewed their rasterized renders and the saved Chrome 1440-pixel figure screenshots. Image emission succeeded in this review despite the earlier reported shared image cap. This report therefore does not substitute a generator inspection for visual inspection. Cairo's Unicode subscript fallback produces some boxes; the Chrome screenshots display those labels correctly, so this is a renderer-specific artifact rather than an unresolved chapter glyph defect.

* **Fig. 5.1:** normalization distinguishes daughter population from activity divided by initial parent activity. Parent starts at 1, daughter at 0, peak/late-time behavior and activity scale are correct. No historical decay measurements are falsely plotted.
* **Fig. 5.2:** equal length scales, repulsive path above the force center, incoming/outgoing arrows, impact length, closest approach and asymptotic-angle arc agree with the derived conic. Independent decoding of all 40 serialized path vertices gives maximum conic residual 4.8639×10−8 in a-units, consistent with SVG coordinate serialization/simplification. The dashed asymptotes' intersection is correctly separate from the charge center. The visible finite segment is not claimed to include the infinite endpoints.
* **Fig. 5.3:** detector center lies at radius 4 and 45 degrees, screen tangent is perpendicular to the central ray and boundary rays delimit its finite width. It is explicitly a schematic, not an original apparatus reconstruction. The heavy-target frame qualification remains required as noted above.
* **Fig. 5.4:** left logarithmic csc-fourth curve is correct; the actual right panel has all six source-data reductions in the proper order and scale, no invented errors. The laboratory-angle labeling repair is required.

The inspected saved Chrome screenshots are evidence of those actual renders; this reviewer did not independently rerun the complete browser suite or claim every viewport/print-page layout was inspected. Later figure changes need affected-figure reinspection.

## Original-source access and result mapping

Inspected actual locally saved original pages, not only the author source ledger. Source access below is bounded; an author's access field is not automatically this reviewer's access.

| Original passage actually inspected | Technical claim checked |
|---|---|
| Rutherford–Soddy 1902 Part I, original images pp. 381–382 and extracted text | Approximate exponential decay/recovery, residual-activity baseline and explicit initial-irregularity qualification. The modern exact hazard and two-member examples are not falsely fitted to the entire historical curve. |
| Rutherford–Soddy 1903, original images pp. 580–581 | Exponential ionization current, current-to-particle-rate premise, remaining population integral, dN/dt=−λN and their operational meaning. The modern hazard/binomial proof is reconstruction. |
| Bateman 1910, original images pp. 423–424 and extracted text | Differential chain, transform/partial fractions and product/difference coefficients. The chapter's direct ODE/Lagrange proof, branch factors and coincident-rate treatment are not attributed verbatim to this original. |
| Rutherford–Royds 1909, actual original-page contact sheets pp. 281–286, plus extracted closing text | Thin-wall collection, helium spectrum and leakage controls, lead/tin check; alpha-after-neutralization identity and separate charge evidence. No contemporary proof of modern nuclear composition is inferred. |
| Rutherford 1911, original images pp. 671–674 | Screened central potential, physical hyperbola geometry, original offset/turning-length notation, angle relation and annulus/counting laws, including square/factor conventions. The modern reduced-mass, time-parametrization and lab-Jacobian derivations are explicitly reconstructed. |
| Rutherford 1911, original images pp. 687–688 | Charge-distribution/sign limitations and caution about light-target recoil. This is not an original positive-charge proof or electron-configuration determination. |
| Geiger–Marsden 1913, original p. 609 image/Table I and matching extracted text | All six recorded angles, foil/blank rates, .683 decay factor, rounded reduced values and finite-beam discussion. |
| Geiger–Marsden 1913, original p. 622 image and text | 85 percent screen response, 3.7×10−7 absolute fraction, original geometry/thickness/speed, and charge about half atomic weight with approximately 20 percent estimate. The modern Z=79 calculation is separate. |
| Rutherford 1919, original-page contact sheets pp. 581–587, full p. 585 and enlarged rate crop, plus extracted pp. 585–586 | Source/oxygen/CO2/air/nitrogen/water/dust/pressure controls, the corrected 0.6/min normalization, inconclusive magnetic discrimination, hydrogen-or-mass-two interpretation and incomplete channel inference. |

This review did not independently collate all Rutherford–Soddy 1902 pages, the full 1909 Geiger–Marsden paper, all 1911 beta/compound-scattering sections, or every original charge-counting/calibration contribution cited by those papers. Those are documentary coverage limits, not grounds to fabricate a complete original-publication audit. In particular, broad biography, interpersonal influence, contributor completeness, archival-letter authenticity/rights and requested life-story/image coverage remain with the history/source workflow. Mathematical acceptance below cannot discharge those separate obligations.

## Strengths and remaining boundary

The chapter connects mathematical scattering to measured scintillations and inverse inference rather than treating an angular formula as a self-interpreting experiment. The separation of population from activity, CM from lab kinematics, forward divergence from finite acceptance, and radius bounds from model-dependent closest approach is substantive. Full proofs and the explicit unsuccessful-inference cases serve the intended advanced reader.

Awaiting the listed saved-file repairs and affected rechecks before the final bounded verdict.

## Saved-file recheck and final bounded verdict — 2026-12-08

Re-read the actual saved changed passages. Version SHA256: `f62d47c88cf2435e0a74e46ff6d9f29341f86b8765e0c33ddc806d87b5f7e3ac`.

All four findings are resolved: the original rate is now 0.6/min; the eccentricity subscript is repaired; the angular comparison uses the exact inverse-sine-fourth threshold law; and measured laboratory angles are explicitly separated from relative/CM angles. Equation (5.32) is correctly introduced in the ideal heavy-target limit. Revised (5.33) integrates incident laboratory energy and laboratory solid angle; its cross section is evaluated at local Ecm,z=M Elab,z/(m+M), with all finite-mass angular preimages/Jacobians prescribed through (5.20). This is coherent parameterization of a laboratory differential cross section by relative collision energy, not an illicit identification of the energies. The equation remains explicitly first-order/thin-target, not a multiple-scattering solution.

Actually viewed fresh renders of the saved changed measurement and angular-data SVGs. Detector label and right data panel now use capital Θ; left theoretical panel retains CM θ. Captions/table identify the historical heavy-target approximation. Re-ran the independent checker: all 54 assertions and actual orbit-coordinate checks pass unchanged. The newly appended 1902 Part II reference preserves old numbering and states its limited source use; I did not independently audit all of that additional paper.

**Final verdict: bounded acceptance of the reviewed Chapter 5 mathematics, numerical values, six solutions and scientific figures. No unresolved material defect was found in this identified version.** This does not certify broad biography, archival-letter/image completeness, exhaustive original-publication coverage, all browser/print layouts, or any unseen later content. The source and model boundaries above remain part of acceptance.
