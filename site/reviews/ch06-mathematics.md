# Chapter 6 independent mathematical and scientific-figure review

Date: 2026-12-08. Reviewer: gpt-6.1-sol, different from the inherited drafting model.

## Scope and verdict

Read the actual full `book/chapters/ch06.html`, all 51 numbered equations and six complete solutions; `research/ch06-plan.json`, `ch06-image-provenance.json`; the full `figures/ch06_figures.py`; `code/ch06-results.json`; author checks and their script. Applied the project verification protocol and the science-editor five-part standard: precise statement, definitions, complete mechanism, hypothesis/limit and concrete evidence. This is an actual chapter review, not a review of a summary or an uninspected later manuscript.

Initially read manuscript SHA256: `270ad40b6a13d6052c941894e120eda6e0a707b9c3de33fdb9b1ed3f1033dbf3`.

**Mathematical result: all 51 numbered formulas and six solutions pass independent reconstruction within their stated models.** The computations and scientific constructions also pass the checks below. One domain precision in the infrared argument was identified and repaired during review; two minor notation/units changes are awaiting final saved-file recheck. No incorrect main numerical coefficient or substantive derivation defect was found. Final bounded acceptance follows only after that recheck, below.

The central distinction is maintained: these are conditional results of specified classical mechanics plus selected nonclassical restrictions, not a derivation of the stationary-state postulates, a consistent electrodynamic atom or a complete quantum theory. Agreement with a spectral energy does not prove the model's state description. Cross-model review and symbolic/numerical agreement reduce errors; they cannot guarantee absolute correctness.

## Located findings and resolutions

* **§6.10, `#infrared-symmetry`, initially line 316:** the statement that an equally spaced electron ring has zero instantaneous position sum requires p≥2. Earlier model families included p=1, where it is false. Requested explicit hydrogen p=2/p≥2 scope. The saved repair supplies the finite geometric-sum proof and explicitly excludes p=1; independently re-read and checked it.
* **Same saved repair:** the root of unity was temporarily named ζ, already the vertical nuclear-attraction coefficient in (6.39). Requested ξ or ξp to keep the notation contract intact. This is a collision introduced by the repair, not a wrong geometric-sum argument.
* **(6.48):** requested an explicit mc² factor on the big-O remainder of the binding-energy expansion, so its energy units are visible. The dimensionless Taylor argument and coefficients 1/2,1/8 are correct; no physical prediction changes.
* **Fig. 6.4 radial minimum:** requested an explicit global-in-a argument for the plotted fixed-b minimum, since the main Hessian proves a local joint minimum. Independent analysis of the radial derivative confirms the plotted minimum is global for p=2,Z=1. A short sign/uniqueness proof or a weaker branch label resolves the exposition gap; no wrong plotted curve was found.

The reviewer edited only this report and its independent supporting check artifacts, not the manuscript.

## Complete mathematical audit

### Coulomb mechanics and radiation: §§6.2–6.3, (6.1)–(6.14)

Center-of-mass inversion, cancellation of mixed kinetic terms, reduced mass, conserved internal energy and torque are correct. For L>0 and E<0, the Binet solution's physical branch has eccentricity less than one; completing the Cartesian square gives the stated axes. Constant areal speed and ellipse area yield the period, including its mass and 2π factors. The period-integrated virial identity has the correct negative Coulomb-potential sign and explicitly excludes collision orbits. It is not invoked for an arbitrary nonperiodic singular trajectory.

The leading nonrelativistic far-zone transverse radiation field, its relation to the retarded vector potential and Poynting integral yield 8π/3 and e²a²/(6πε0c³). Maxwell/retarded-potential background is part of the declared classical baseline; this paragraph is not a rigorous construction of point-charge self-force. The energy-balance circular sequence is expressly an adiabatic prescription. Independent substitution gives dr/dt=−4κKZ/(3m²c³r²), the cubic radius law, its finite-cutoff time and the fractional change per radian 4(v/c)³/(3Z). Both the small velocity and slow-radius conditions bind. The manuscript correctly calls the zero-radius time an extrapolated scale, not an exact Maxwell–Lorentz collapse prediction or an observed atomic lifetime.

### Original restrictions, levels, spectra and correspondence: §§6.4–6.6, (6.15)–(6.22)

The original half-frequency capture premise is separate from its later reinterpretation. For a circular relative orbit W=πLf, so W=nhf/2 is equivalent to L=nℏ in that mechanical family. The finite-mass relative-angular-momentum extension is declared as a reconstruction. Force balance gives the displayed radius, signed energy and ordinary revolution frequency. In particular f=μKZ²/(2πℏ³n³), not its angular-frequency counterpart. The nonrelativistic parameter is Zα/n.

The transition law is an added postulate. Its subtraction gives the positive vacuum wave number and finite-mass coefficient. Series limits, binding thresholds and continuum energies use a consistent separated-particles reference. Internal reduced mass and external photon recoil are properly distinguished. One-electron helium is an ion, and its even-member comparison with hydrogen uses a factor μα/μp after the factor four cancels against doubled quantum numbers. The mass-shift sign and exact remainder bound for 1/(1+δ) are correct.

For the temporary scaling L=snℏ, the adjacent ratio tends to s; the large-number condition fixes that coefficient after other structural assumptions, not the entire theory. For k<n, the exact ratio (1−u/2)/(1−u)² and nonnegative error bound on u≤q<1 are correct. The distinction between frequency values and harmonic intensities is necessary: circular electric-dipole motion has only the fundamental, whereas the finite-step frequency comparison alone supplies no transition coupling or line strength.

### Polygons, perpendicular modes and averaged lithium: §§6.7–6.8, (6.23)–(6.33)

The radial force projection gives the one-quarter factor in Sp. The pair potential uses p/2 to avoid double counting and produces the same force coefficient Fp=Z−Sp. The fixed-angular-momentum energy difference is an exact common-radius square; it proves only that constrained minimum.

Independently expanded the heights and reconstructed the weighted graph Laplacian. Each unordered pair contributes −κ(zj−zk)²/(2djk³); d=2a sin supplies the factor 1/8 inside (6.27)'s bracket. Finite Fourier orthogonality, the paired imaginary-part cancellation and the complete mode spectrum yield qp,ℓ=(1/4)Σsin²(πℓs/p)/sin³(πs/p). The positivity criterion Z>qp is exact for this quadratic subspace. A negative eigenvalue yields a real direction lowering full energy after quartic remainder control. Equality is correctly left inconclusive. These statements do not assert stability under all in-plane or unrestricted dynamical perturbations.

The relaxed helium ionization subtraction is 49R/8−4R=17R/8, and the two-electron hydrogen ring's affinity is R/8. Neither is falsely identified with the measured correlated atom. Uniform-ring averaging is explicitly a model; differentiation is justified away from equal radii by a positive separation lower bound. The averaged kernel is even in its small radius ratio, giving the controlled potential and derivative expansions. Outer-ring inward force and inner-ring screening have opposite signs.

For lithium I independently evaluated the kernel through the complete elliptic integral
`I(q)=2 K(4q/(1+q)^2)/[π(1+q)]`, rather than importing the author's angular quadrature. Differentiating that route and solving q=F2/F1 reproduces q=0.305894054504060565376280124783252857623970243. The virial binding 2F1²+F2² and relaxed-core subtraction 121/8 give the printed ionization prediction. This verifies the exhibited radial self-consistent root, not uniqueness of every possible ring assignment, numerical-iteration convergence, full stability or actual lithium's ground state.

The inner impact inequality is a necessary fixed-nucleus unscreened energy bound, not a sufficient collision-ionization rule. The α and β charge-displacement bookkeeping follows from explicit charge conservation, without establishing a microscopic decay process or preexisting nuclear electrons.

### Two nuclei, molecular Hessian, vibration and formation: §§6.9–6.10, (6.34)–(6.45)

The energy counts all interactions correctly. Differentiating b moves both nuclei; the factor two in its force equation is correct. The nuclear stationarity equation fixes b/a, and the radial equation gives a=a0/F provided 4p/Z>1 and F>0. Common scaling then yields energy −pRF² relative to free separated charges. It is not already a neutral-atom association energy.

I differentiated the original two-variable energy independently to reproduce all Hessian entries and determinant 6ZF/(1+u²)^(5/2). The completed-square positive-definiteness argument and smooth remainder prove a local minimum in a,b. The independent fixed-nucleus electron-height test has coefficient ζ=2Z(1−2u²)/(1+u²)^(5/2), which can fail despite that minimum. The one-electron negative direction, two/three-electron positive height tests and four-electron failure all agree with independent geometric matrices and high-precision sums. No unrestricted molecular stability conclusion is inferred.

Subtracting two hydrogen bindings gives the association energy; the proof F²>1 and reference energy are correct. The relaxed electronic branch exists locally because Haa>0; monotonicity and opposite signs of its radius derivative give the local root mechanism, rather than merely naming an implicit-function theorem. Differentiation gives the Schur complement Hbb−Hab²/Haa. The b coordinate's kinetic mass is 2MN, not MN or the nuclear reduced mass used for physical separation 2b. The resulting stretch frequency and its analytic H2 coefficients are correct. Electronic radial inertia and time-scale separation are stated as additional approximation requirements.

The repaired hydrogen dipole argument is valid for p≥2 and symmetric equal nuclei; it excludes p=1 and does not exclude higher-multipole or collision-assisted processes. The heteronuclear mass scaling additionally assumes equal stiffness, as explicitly stated. The enlarged approach energy has the correct pair distances, reduces to the shared-ring energy at z=0 and tends to two atomic energies along z≈b at large b. Endpoint energies do not establish a global stable path or formation probability. The common-ring graph is expressly not a dissociation path.

### Optional later-model comparisons and solutions: §6.11–6.12, (6.46)–(6.51)

The relativistic expression is an additional external-source effective Hamiltonian, not a two-body Lorentz-covariant field theory. Its stationary circle gives Lv=KZ, the contracted radius and rest-energy-inclusive mc²√(1−b²), with 0<b<1. The binding expansion and bounded Taylor remainder follow on b²≤y0<1. The high-charge endpoint and absence of a complete fine-structure/spin account are explicit.

The separately postulated wave model does not inherit validity from Bohr's circle. The normalized radial exponential has the stated Laplacian, zero angular momentum and energy. Its 1/r singularity is locally square-integrable in 3D; the shrinking-sphere flux vanishes, so there is no omitted origin delta term. Expanding the nonnegative gradient square gives the exact lower-energy bound on tests supported away from zero. Origin and infinity cutoffs approximate the exponential, including gradient and Coulomb energy, and continuity in the declared positive norm extends the bound to that form closure. The claim is deliberately about that specified quadratic-form model, not every unspecified self-adjoint realization. Equality of its ground energy with the circular calculation coexists with L=0 versus L=ℏ; the manuscript does not falsely infer equal state descriptions.

All six complete solutions pass: angular-momentum partition about the center of mass; radiative cutoff and ξ≫α²; exact isotope ratio; normalized two-height modes and frequencies; the relaxed quadratic Schur complement and determinant criterion; and homogeneous −Kr−s scaling with s<2 stability, s=2 scale degeneracy and s>2 failure. No required proof is deferred to an unsolved exercise.

## Independent executable evidence

`book/reviews/ch06_math_check.py` imports no author generator. It ran successfully with 65-decimal mpmath arithmetic and SymPy: 134 symbolic/numerical assertions, plus independently assembled real pair-distance Hessians for p=2,…,16. The latter check the maximum geometric vertical eigenvalue against the Fourier thresholds without reusing the Fourier construction. Molecular Hessian numbers are also checked by direct high-precision numerical differentiation of the original energy, rather than only substituting the final printed matrix. The additional derivative identity checks the radial-branch minimum argument discussed above.

Reproduced all recorded spectral rows; a0, R, α and reduced-mass scales; the formal Larmor time; both ring-ionization/affinity numbers; all 16 ring sums/thresholds; every listed molecular model coefficient, Hessian and Schur complement; H2 geometry, binding and vibration; correspondence examples; and the lithium root, radii, binding, ionization and frequency ratio. Relative comparison tolerance is ordinarily 5×10−14, 8×10−14 for molecular coefficients; the small helium difference-from-unity permits 5×10−13 relative because the author's binary64 subtraction loses relative digits there. Its absolute difference is below 9×10−17, not a physical/formula error.

Representative independent results: H binding 13.59828726425946 eV; H 3→2 vacuum wavelength 656.4696063343946 nm; H2 association 2.73422586357344 eV and stretch 2.03096966825077×10^14 Hz. The stipulated modern constants are central inputs, not a propagated uncertainty result or precision claim about the physical adequacy of the model.

Also checked the H2 approximation conditions numerically: a*′(b)=0.8340266319, neglected electronic radial inertia divided by nuclear inertia is 0.0003788358304, and stretch/revolution frequency ratio is 0.02804890286. These support the stated mechanical separation for this example; they are not a rigorous error bound or a quantum adiabatic theorem.

Also independently opened the actual NIST handbook [lithium](https://physics.nist.gov/PhysRefData/Handbook/Tables/lithiumtable1.htm) and [helium](https://physics.nist.gov/PhysRefData/Handbook/Tables/heliumtable1.htm) pages: their stated first-ionization benchmarks and reference labels match the manuscript. This is a handbook-value check, not a fresh reduction of the original experiments or a claim that those are newly evaluated measurements.

## Scientific figures and actual original pages

Read all generator code, parsed all three actual SVGs, viewed their SVG rasterizations and generator previews. Scientific geometry, curve values, labels and captions agree. The Cairo renderer has Unicode-subscript fallback boxes, whereas the generator previews display the intended glyphs; browser screenshot inspection is recorded separately below. The code/output inspection is not being mislabeled as image inspection.

Subsequently actually inspected the saved Chrome 1440-pixel screenshots of all three scientific figures. The mathematical labels display without Cairo's fallback boxes. This is bounded inspection of those actual screenshots, not an independent rerun of the whole responsive/print suite. Independently regenerated the publication crop from the stated source page and crop rectangle: pixel comparison with the inserted asset gives no differing bounding box. That verifies this faithful pixel transformation, not the source's legal reuse status.

* **Fig. 6.1:** actually viewed the saved printed-page crop. It contains Bohr's published opening and Rutherford communication credit, with no private-letter handwriting. The claim that this is a publication rather than a private letter is essential. This mathematical review does not certify worldwide copyright or an original archival-letter facsimile.
* **Fig. 6.2:** signed energy zero is separated charges, lower levels and downward Balmer energy arrows are correct; the right ratio starts at 3 for n=2 and tends to 1 on a logarithmic principal-number axis. Arrows represent energy gaps, not classical electron paths or intensities.
* **Fig. 6.3:** actual regular polygon coordinates and charges are consistent; the threshold graph and neutral Z=p crossing agree with the independent sums/matrices. The caption does not promote these two tests to complete stability.
* **Fig. 6.4:** the axial section has electron positions ±a and nuclei ±b with equal coordinate scales. It is not a straight electron trajectory. Independent decoding/recomputation of 54 in-view serialized energy-curve vertices gives maximum discrepancy 1.3871×10−7 R, consistent with coordinate serialization. The branch remains a common-ring minimum; it does not incorrectly approach the separate-atom reference.

Original formula images actually inspected include:

| Original printed pages | Technical result/source distinction checked |
|---|---|
| Part I pp. 2–7 | Mechanical energy/frequency, radiation difficulty, preliminary half-frequency capture and explicit stationary/transition distinction. Modern finite-mass mechanics and inspiral derivation remain reconstructions. |
| Part I pp. 10–19 | One-electron helium assignment, reinterpretation, large-number coefficient, harmonic-frequency qualification, absorption and bound-free energy bookkeeping. |
| Part II pp. 478–487 | Per-electron angular-momentum rule, force sum with 1/4, relativistic correction, radial square, height quadratic/table, averaged-ring force/stability framework and averaging limitations. |
| Part II pp. 488–489 | Negative-hydrogen and neutral-helium ring energies and relaxed ionization subtraction, distinct from the later measured atomic benchmarks. |
| Part II pp. 490–491 | Printed lithium radii/binding compared with the independently solved model, not experimental data. |
| Part III pp. 858–875 | Symmetric geometry, missing 1/4 in the printed sum versus hydrogen computation, limited stability, association energy, radius-relaxed vibration, molecular-ion difficulty, formation conditions and speculative complex molecules. |
| Separate October 1913 Nature note, original p. 232 | Finite-nuclear-mass coefficient ratio, near-noncoincidence and distinct Fowler response. The original uses a wavelength coefficient; the chapter translates to vacuum wave number. |

Original PDFs are mostly image-only; the source assertions in this table were checked by actual page images, not empty PDF text extraction or OCR alone. The visible p. 859 omission of 1/4 is confirmed by Part II p. 479 and Part III p. 863's F=(3√3−1)/4. No uninspected historical experimental errors or intensities were invented. All remaining broad biography/correspondence/influence/rights claims belong to the independent history/source workflow.

## Coverage boundary and editorial assessment

This chapter gives detailed proofs for the mechanisms it selects from the trilogy. It is **not** a complete technical reconstruction of every calculation in all three originals: for example, the general inter-ring perpendicular stability coefficients and Part III's unequal-charge/asymmetric molecular configurations are not fully derived here. Their presence in a read original or a brief contextual mention does not discharge any book-wide obligation to cover them. Likewise, the later differential wave-model comparison is expressly a local preview, not completion of the original wave-mechanics contributions or their full source corpus. These are coverage boundaries, not hidden algebraic passes.

The strongest editorial feature is the separation of equilibrium, constrained energetic minimum, height stability, adiabatic frequency and full physical stability. Their different hypotheses remain visible beside the results. The limitations are concrete countercases and inference boundaries, not generic disclaimers. Every main displayed result has an argument and a numerical or original-source connection; none is left to the reader as a core proof exercise.

Awaiting final saved-file notation recheck before bounded acceptance.

## Final saved-file recheck and bounded acceptance — 2026-12-08

Reviewed final mathematical version SHA256: `5ebc51bc85163be1a5e63edf7b8567283c8db7b895129290df66434e0d046232`.

Actually re-read the saved repairs: p≥2 dipole scope and finite geometric-sum proof; distinct root-of-unity symbol ξp, preserving ζ for (6.39); explicit mc² on the energy remainder; and the new global fixed-B radius-minimum proof. The latter uses dimensionless A=a/a0,B=b/a0, obtains ∂A Ehat=4gB/A³ and gB′=2fr(A/B)−1/4. Independent differentiation gives fr′=3t²(4−t²)/(1+t²)^(7/2). Its monotonicity and limit establish one turning point of gB, then exactly one positive zero and the negative-to-positive energy-derivative crossing. This closes the plotted-global-minimum proof without changing the curve, Schur complement or numerical outputs.

Re-ran the independent checker on that saved version: all 134 symbolic/numerical assertions, geometric vertical-eigenvalue checks and actual SVG energy-vertex comparisons pass. All six solutions remain unchanged and correct. The scientific figures did not change after their actual image inspections; no new visual pass is inferred for any other future figure or changed manuscript.

**Final verdict: bounded acceptance of the reviewed Chapter 6 mathematical statements/proofs, six solutions, numerical computations and scientific figures. No unresolved material defect was found in the identified version.** The additional postulates, approximation regimes and source/coverage boundaries in this report remain part of acceptance. This is not a full-trilogy contribution-completeness certificate, a complete original-publication/biographical/archival-rights audit, an independently rerun browser/print certification, formal verification, absolute-correctness guarantee or book-completion claim.
