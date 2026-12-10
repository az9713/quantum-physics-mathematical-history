# C04 independent mathematical and scientific-figure review

Date: 2026-12-08. Reviewer/model: gpt-6.1-sol, independently assigned from the drafting model. Scope: the actual complete `book/chapters/ch04.html`, `book/figures/ch04_figures.py`, both actual SVGs, `book/code/ch04-results.json`, and the inspected technical passages of the Einstein translation described below.

## Verdict

**Accepted within the recorded scope after two scope clarifications. No unresolved material mathematical defect was found.** The accepted saved chapter has SHA-256 `3BAAAEDFD8F776BF01EF12A18226E9A20BC7A035A9C521130BE06C77A8DF4DCB`. The rate model, thermal weights, electromagnetic covariance, momentum-event assumptions and diffusion closure are distinguished rather than conflated. The chapter provides substantially more mathematics than a coefficient-balance summary: finite-state free-energy minimization, exact relaxation, the first-order field calculation, drag, event variance, a conditional directionality theorem, explicit OU solution/convergence and exact two-body recoil.

This is a bounded review of those claims and scientific figures. It does not prove the physical transition premises from an atom–field Hamiltonian, construct the quantum field or a microscopic diffusion-limit theorem, verify every historical assertion, or certify browser/MathJax layout or later chapters.

## Located findings and actual repair recheck

### 1. Thermal Gibbs entropy versus an arbitrary fixed bath — resolved

Initial location: `chapters/ch04.html:72–79`. The initial text moved from “At the Planck density” to “More generally” while continuing to use `uπ1=dπ2` for π previously defined by bath-temperature Gibbs weights. For arbitrary nonthermal ρ this equality need not hold. The entropy calculation itself was correct for stationary π, but its scope needed to be explicit.

The saved text now states that the calculation stays at the Planck density. It then distinguishes the arbitrary fixed-bath stationary vector `π*=(d/κ,u/κ)` from the Gibbs vector. Both stationary distributions satisfy the rate detailed-balance equation in their own settings, so the KL contraction argument is valid at the revised stated scope. The thermal free-energy interpretation is not extended silently to an arbitrary bath. Re-read the actual corrected passages at `:72` and `:79`.

### 2. Exact directionality from approximate thermal balances — resolved

Initial location: `chapters/ch04.html:152–161`. Drag and noise were calculated in the heavy-molecule/small-kick approximation. Exact almost-sure collinearity from saturation of the momentum bound is an exact result in an idealized model, and must not automatically become an exact finite-mass physical conclusion.

The added `:161` explicitly restricts the exact saturation conclusion to the idealized heavy-molecule model. It states that finite-mass corrections or approximate saturation can allow angular spread and do not prove exact collinearity. This closes the inference gap. The subsequent exact recoil formulas show quantitatively why the finite-mass energy gaps differ. No coefficient was changed.

Both repairs were verified from the actual saved manuscript rather than only the author's report. They were the material acceptance conditions identified by this pass.

## Independent reconstruction and proof checks

| Actual passage | Mathematical assessment |
|---|---|
| §§4.1–4.2, equations (4.1)–(4.5) | Rates, density convention, level/substate distinction and narrow-line isotropic assumptions are explicit. Substitution into finite Gibbs free energy gives the KL difference. The elementary logarithm inequality proves nonnegativity, with continuous boundary extension and equality only at the positive Gibbs vector. The thermal ratio has the correct degeneracy factor. |
| §4.3, equations (4.6)–(4.11) | Solving the balance equation gives the stated denominator. Unbounded high-T density forces `g1 B12=g2 B21`; matching both first and second β derivatives at zero gives Δ=hν and `A/B=8πhν³/c³`. Positivity permits the divisions. Radiance and angular-frequency conversions change the coefficients with the correct Jacobians; no two different density conventions are mixed. |
| §4.4, equations (4.12)–(4.15) | Integrating-factor solution, probability preservation, unique stationary vector and exponential relaxation are exact. The KL derivative is `−uπ1(a−b)ln(a/b)`, with the correct sign and equality condition. After the repaired thermal/nonthermal distinction, the claim is scoped correctly. The stationary bound below `g2/(g1+g2)` proves failure of steady inversion for the stated incoherent two-level model; it does not forbid multilevel/coherent mechanisms. |
| §4.5, equations (4.16)–(4.19) | The infinitesimal Lorentz generator follows from interval preservation and the chosen standard boost. Phase inversion gives the Doppler and aberration signs. The angular Jacobian is `1−2bμ'` and frequency Jacobian `1+bμ'`. Independent tensor multiplication verifies the electric/magnetic transforms. The plane-wave quadratic energy factor is `1−2bμ`; combining it with the Jacobians yields the correct `νρ'−3ρ` anisotropy. This argument uses the explicitly adopted classical field covariance, not a hidden photon-momentum postulate. |
| §4.6, equations (4.20)–(4.24) | Population-weighted absorption minus stimulated response is positive and has the factor `1−e^(−x)`. The isotropic average of μ² is 1/3. Force has the drag sign, and the spectral-derivative coefficient is `Δ C(ρ−νρ'/3)/c²`. For a Planck spectrum its derivative cancels to `R=wΔ²/(3c²k_BT)`. Mean rest-frame internal power vanishes at the retained equilibrium order, supporting the stated rest/lab force comparison. Heavy-molecule and nonrelativistic approximations are local. |
| §4.7, equations (4.25)–(4.29) | Stationary conditional rates are properly distinguished from ensemble activities. Expected event counts and conditional zero correlations/second moments give the stated noise coefficient without requiring a state-independent Poisson event stream. Squaring the linear-drag update, with the stated conditional zero noise mean, gives the necessary variance balance. Comparison fixes the spontaneous recoil second moment, not its complete distribution. |
| §4.7, equation (4.30) | For nonnegative component energies totaling Δ, expansion of `Δ²−c²|P|²` gives the nonnegative pair sum. Exact saturation forces zero nonnegative deficit almost surely, and positive-energy component directions coincide. The continuous-measure extension has the same support conclusion. The repaired text confines this exact result to its exact idealized premises; it is not a proof of a unique quantum state or exact finite-recoil event. |
| §4.8, equations (4.31)–(4.35) | The factor 1/2 between variance production and momentum diffusion is correct. The jump Taylor remainder is stated on bounded-third-derivative tests as a small-kick local expansion, not a general homogenization theorem. The OU coordinate/time/density substitution is exact within the adopted diffusion equation; its mean, variance and fluctuation/dissipation normalization give the Maxwell momentum density. The min-density dominated-convergence proof gives L¹ convergence for each point initial momentum; the bounded-by-two mixture argument extends it to any initial probability measure without an unstated finite-moment hypothesis. Entropy dissipation is valid under the explicitly required regularity, integrability and vanishing boundary terms; no unproved rate of entropy convergence is claimed. |
| §4.8, equations (4.36)–(4.37) | Differentiating the adopted proper-time free-particle Lagrangian gives the mass shell. Conservation then gives emission `(M2²−M1²)c²/(2M2)` and absorption `(M2²−M1²)c²/(2M1)`. Their exact rest-gap rewrites and δ ratios are correct. These are single-directed-radiation-quantum kinematic results, not a derivation of emission dynamics. |
| §4.9, all five worked solutions | Removing stimulated emission yields the exponential instead of a Planck denominator; degeneracy resolves the false inversion; zero spontaneous recoil gives `(1+e^(−x))/2`; angular-frequency conversion gives `ℏω³/(π²c³)`; and KL contraction excludes nonstationary periodic trajectories. All factors and hypotheses check. |

For the event-noise calculation, the conditional angular hypotheses are important: unconditional zero mean alone would not remove correlated cross terms. The manuscript explicitly imposes the needed zero-cross-correlation condition and uses type-specific second moments; acceptance concerns that event model, not all emission processes. Likewise small recoil, internal fast mixing and nonrelativistic speeds delimit the OU reconstruction. Its exact kernel is not proof that the finite-kick process equals that PDE.

## Executed independent checks

Script: `book/reviews/ch04_math_check.py`. It reads actual saved results and does not alter the author's calculations. SymPy independently verifies the Planck spectral derivative used in drag, the exact two-state ODE solution, the full OU Gaussian against its forward PDE, the infinitesimal field-tensor transformation and both exact recoil mass-shell identities. At 60 decimal digits, mpmath recomputes all seven rate/population outputs, six trajectory/KL values, twelve thermal-recoil entries and six exact-recoil ratios. In particular the small late-time relative entropies are recalculated at high precision instead of relying on double-precision subtraction near equilibrium.

Actual output:

```text
PASS: spectral drag derivative, two-state ODE, full OU kernel PDE, exact emission/absorption mass shells, infinitesimal field tensor transform (symbolic).
PASS: all 7 primary rate/population outputs, 6 history outputs, 12 thermal-recoil outputs and 6 exact-recoil outputs independently at 60 digits.
```

The HTML's printed numerical values agree with the saved values at the displayed precision. These computations supplement the independently reconstructed arguments and do not by themselves prove physical validity of a model.

## Actual scientific figures

Read the full `ch04_figures.py` generator and JSON; rendered and inspected the actual `ch04-populations.svg` and `ch04-recoil-balance.svg` using CairoSVG.

- Figure 4.1 has the correct stationary fraction `3/(e+3)=0.52463311358...`, the two stated initial populations, the nondimensional time κt and the KL curves on a logarithmic axis. The upper population above one half is correctly interpreted through degeneracy, not claimed as gain. Both curves relax to the proper common stationary value.
- Figure 4.2 correctly shows the constant required-recoil ratio one and the hypothetical zero-recoil ratio `(1+e^(−x))/2`. Its domain and heavy-molecule/small-kick assumptions are captioned; the large-x limit one half is not presented as an unconditional physical zero-temperature prediction at fixed mass. These are model-comparison curves rather than historical observations.

No material scientific error, independent rescaling, unit mismatch or hidden experimental-data implication was found. This reviewer did not perform browser-specific responsive, print or MathJax checks.

## Technical source inspection and limits

Visually inspected the actual local English source scan `book/sources/primary/einstein1917_radiation_translation.pdf`:

- PDF pages 2–4, printed pp. 64–69: momentum and thermal-motion motivation, statistical state weights, spontaneous/induced rate hypotheses, coefficient balance and spectrum, and the explicit restriction of the original motion test to average kinetic energy rather than a proof of the full Maxwell distribution.
- PDF pages 6–7, printed pp. 72–75: Doppler/aberration Jacobians, directional spectral density, spectral-derivative friction expression, independent-event second-moment calculation, and the thermal consistency comparison.

Those inspected formulas agree with the chapter's coefficient normalization, signs and factors. The source assumes directed events in its transition discussion and then tests kinetic consistency; the chapter's separate second-moment/triangle-bound directionality theorem is properly a modern conditional reconstruction rather than a literal claim that the original text supplied that proof. The finite Markov, KL, OU/L¹ and exact finite-mass recoil treatments are also identified as additions.

This was technical comparison with an English edition, not a complete collation with the German journal originals. Publication relationships, broad attribution and interpersonal claims are reserved to the independently assigned historical reviewer. No raw historical kinetic data are newly analyzed or plotted here.

## Structure, strengths and final boundary

The chapter makes the distinction between equilibrium compatibility and dynamics concrete: the same spectrum can conceal a wrong momentum model, while a stationary ratio alone does not establish relaxation. The canonical variational argument and Markov solution establish the selected results rather than invoking theorem names. The first-order relativistic bridge contains the actual algebra needed for drag, and the exact recoil section exposes where the leading thermal transition idealization fails. The L¹ proof avoids falsely implying that pointwise convergence alone is enough.

Both identified scope gaps were repaired and inspected. No unresolved material mathematical defect remains within the complete Chapter 4 content reviewed here. Acceptance is neither a guarantee of absolute correctness nor certification of an unseen later chapter or a claim that the book is finished.
