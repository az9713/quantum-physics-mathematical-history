# C08 independent mathematical and scientific-figure review

Date: 2026-12-08. Reviewer/model: gpt-6.1-sol, independently assigned from the drafting model. Reviewed the actual complete `book/chapters/ch08.html`, result/source plan, `book/code/ch08_compute.py`, saved JSON and both actual SVGs, with selected original German source pages specified below. Read all ten sections, all 46 numbered equations and all six worked solutions rather than reviewing an outline.

## Verdict

**Accepted within this mathematical and scientific-figure scope after the recorded source-locator repair. No unresolved material mathematical defect was found.** The final reviewed chapter has SHA-256 `E24F9CB0662B5EFD81FD4A8A6D60A1048993764381B9D9ACCAAC0F9E3E2DCAA0`. Operational clock assumptions, spacetime symmetries, ideal-clock behavior, dynamical action, current/field transformation and quantum identifications are distinguished. The actual proofs connect the selected classical/relativistic prerequisites without presupposing quantum theory or general relativity.

This applies the science-editor five-part standard: exact statements, defined objects, complete mechanisms at the selected generality, limits/hypothesis checks and concrete calculations. Acceptance is not a classification theorem for all possible spacetime models, proof of a microscopic clock or mass mechanism, complete original-publication reconciliation, browser test or certification of later quantum chapters.

## Located finding and repair recheck

The initial source locator at `chapters/ch08.html:152` directed the reader to original p. 921 for the kinetic-energy expression. Visual inspection of the actual German original puts the work integral and formula on **p. 920**. The actual saved paragraph now correctly reads “especially p. 920.” The p. 921 citations for Besso and the receipt line remain separate and are not implicated. This is a precise source-location repair; the manuscript's reconstructed integral and kinetic formula were mathematically correct throughout.

A notation point was also communicated: the `A_i` used for a component of the three-vector potential must be understood as a Cartesian spatial label, not the lowered four-vector component, which would carry a metric minus sign. The final saved `:309` now explicitly gives this distinction, including `A_i^(four)=−A^i`. The displayed field and gauge signs are correct. This clarification has been inspected and leaves no unresolved notation defect.

## Independent derivation and proof checks

| Actual passage | Independent assessment |
|---|---|
| §8.1, equation (8.1) | Midpoint synchronization, radar distance and the distinction between a round-trip measurement and distant one-way convention are explicit. The alternative κ synchronization speeds follow by differentiating the stated time coordinate. Clock-lattice consistency, inertial-frame existence and spatial symmetry are physical premises rather than hidden deductions. |
| §8.2, equations (8.2)–(8.7) | Homogeneous increments plus continuity give additivity, rational homogeneity and then linearity. Rotational symmetry eliminates longitudinal/transverse mixing. The transverse commuting matrix and no-rotation convention are calculated. Two longitudinal rays give f=a,g=−ab; a transverse ray gives d²=a²(1−b²); reciprocity plus reversal isotropy and connected orientation fix a=γ,d=1. The original synchronization/auxiliary-coordinate chain rule yields the stated time mixing and remaining scale. The assumptions removing the scale are exhibited instead of attributing them to cone preservation alone. |
| §8.3, equations (8.8)–(8.13) | Rapidity conversion and hyperbolic product law, subluminal composition, identity/inverse and velocity fractions are correct. The arbitrary velocity identity has the correct denominator and transverse factor and preserves the massive/null classifications. Noncollinear group behavior is not falsely inferred from collinear addition. |
| §8.4, equations (8.14)–(8.16) | Interval invariance is directly expanded; equivalence to ΛᵀηΛ=η uses a valid symmetric quadratic-form argument. Group inverse, determinant and affine composition formulas check. Future-cone preservation and the explicit timelike-rest/spacelike-simultaneity boosts are correct, including negative initial time separation. Null differences cannot become zero-time or zero-space without becoming the zero difference. Physical signal causality remains an additional premise. |
| §8.5, equations (8.17)–(8.19) | Proper-time positivity/invariance and parameter independence are correct. The ideal-clock hypothesis is distinct from geometry. The endpoint rest-frame argument proves straight-path maximality in the stated flat, future-timelike piecewise smooth class, with its equality case. Reunion values and four-velocity/four-acceleration normalization and orthogonality are correct. No gravitational or arbitrary physical accelerated-clock theorem is asserted. |
| §8.6, equations (8.20)–(8.27) | Differentiating the explicitly adopted invariant action gives spatial momentum and the Legendre energy. Fixed-endpoint variation gives free momentum conservation with the stated regularity, and E dot follows. Mass shell, positive sheet and boost signs are correct. Taylor coefficients and the explicit third-order bound are correct and uniformly scoped away from c. Massless null momentum is appropriately separated from setting m=0 in a timelike mU expression. Conservation/additivity for interacting systems is adopted separately; invariant composite mass is not replaced by a sum of rest masses. |
| §8.7, equations (8.28)–(8.30) | Scalar wave phase gives the wave covector/four-vector rule using the metric. Vacuum Maxwell substitution gives null dispersion. Doppler, aberration, transverse components, first-order terms and detector-frequency contraction all have the correct signs and conventions. The angle-shift expansion is restricted to the open angle interval, while denominators are uniformly controlled on compact boost domains. Quantum energy/frequency identifications have not been smuggled into this classical calculation. |
| §8.8, equations (8.31)–(8.39) | All field-tensor units, signs, upper/lower index rules, derivative chain rules and current units check. Component equivalence yields all Maxwell equations. Tensor/inverse-index contraction proves covariance for constant inertial transformations. The charge-continuity cancellation has the required differentiability. Exact electric/magnetic boost formulas and intermediate tensor entries agree. Smooth local fields and singular/distributional extensions are kept separate. |
| §8.8, equations (8.40)–(8.42) | Covariant Lorentz force gives both spatial force and electric power; antisymmetry preserves constant mass shell. The original-work reconstruction correctly differentiates transformed velocity at fixed instantaneous boost, giving longitudinal acceleration γ³a, then integrates local rest-frame Newton dynamics and electric work with radiation neglected. Potential sufficiency and gauge cancellation are correct; no global potential existence is asserted without topology. |
| §8.9, equations (8.43)–(8.46) | Scalar/vector/tensor representation examples, invariant d'Alembertian and Maxwell wave equation are correct. The massive scalar model is labeled a model; quantum identifications are separate assumptions. Commuting derivatives force the symmetric matrix anticommutator, with necessity testable on quadratic functions and sufficiency by substitution. A spinor representation and quantum interpretation are explicitly deferred, not claimed proved by this factorization condition. |
| §8.10, all six solutions | Timelike event rest frame, triple rapidity, finite collision/composite mass in two frames, transformed wave amplitudes versus density, gauge signs/units and the infinitesimal boost commutator all check. The commutator is −Jz under the stated rotation convention; reversing the boost-product order gives the stated +Jz discrepancy. No finite Wigner-angle formula is claimed. |

The physical laws used in the free action, electromagnetic covariance, charge invariance, force law and scattering conservation are explicitly adopted. Their algebraic consequences are proved. A covariant equation is not treated as a unique physical law selected by geometry; this is the correct boundary for the supporting relativity chapter.

## Independent executed checks

Read-only script: `book/reviews/ch08_math_check.py`. SymPy checks the exact metric/inverse identities, arbitrary velocity norm relation, all six normalized field transformations, boost-generator commutator and kinetic Taylor coefficients. Sixty-digit mpmath calculations independently check the radar distance, transformed events, rapidities, velocity values, reunion times, kinetic values/errors/bound, Doppler quantities and collision values against the actual saved JSON.

The script also decodes actual SVG coordinates rather than only trusting the figure generator: all 321 hyperbola vertices and reunion path vertices are inspected. Four-decimal pixel serialization gives maximum hyperbola invariant residual 3.782736842428136×10⁻⁶ in the decoded normalized interval, consistent with the finite serialization of the stated curve.

Actual output:

```text
PASS: Lorentz metric/inverse, arbitrary velocity identity, all six field transforms, noncollinear commutator and kinetic Taylor coefficients symbolically.
PASS: all printed C08 numerical examples independently; actual SVG321-point hyperbola and reunion vertices decoded.
Maximum actual SVG hyperbola invariant residual from four-decimal pixel serialization: 3.782736842428136e-06
```

These independent tests supplement the complete analytic calculations. The author's 600 finite random cases are appropriately described as checks rather than proofs; this review does not rely on their sampled success for a universal identity.

## Actual scientific figures

Read the full `ch08_compute.py`, inspected its saved outputs and rendered the actual `ch08-frames.svg` and `ch08-clocks.svg` through CairoSVG.

- Figure 8.1 correctly places A and Q, the null rays, unit timelike hyperbola, primed axes and inverse-boosted calibration marks. The first diagram uses equal coordinate scales. Primed unit marks are properly Lorentz calibrated rather than marked by Euclidean distance from O. The numerical sidebar and invariant intervals agree with the chapter. Coordinates, units and the two-dimensional restriction are explicit.
- Figure 8.2 correctly encodes reunion endpoints, turnaround (x,ct)=(3,5), two four-second proper-time segments and the adjacent τ=t, τ=0.8t curves. The two axes of the worldline panel have their own explicit tick scales; no inference that its visual tilt alone measures causality is required. The corner is labeled an idealized velocity change, and the figure does not claim a modeled acceleration protocol or gravitational clock effect.

No material scientific diagram or normalization error was found. Actual geometric data were checked as well as rendered appearance. Browser-specific responsive, print and MathJax checks remain a separate acceptance track.

## Original-publication mapping and access

The Einstein and Minkowski historical results have actual original-publication routes in the chapter. This reviewer visually inspected the following pages in the actual local original scans:

| Original source/page actually inspected | Technical mapping |
|---|---|
| Einstein 1905, printed p. 894 (PDF page 4) | Synchronism equation, its consistency assumption and universal round-trip speed. The chapter preserves the distinction between definition and physical assumption. |
| Einstein 1905, p. 901 (PDF page 11) | Spherical-wave consistency and remaining scale φ(v), with inverse composition. The complete modern matrix/isotropy proof is reconstructed in the manuscript, not copied into the historical author's notation. |
| Einstein 1905, p. 911 (PDF page 21) | Transformed electric/magnetic amplitudes, phase, Doppler and directional coefficients. The chapter's SI/tensor convention is a stated translation of the older notation, not an assertion of identical original units. |
| Einstein 1905, p. 920 (PDF page 30) | Slow-acceleration/no-radiation work argument and the explicit kinetic-energy integral. This source supports the corrected locator and the body reconstruction. |
| Einstein's separate 1905 mass–energy note, printed pp. 639–641 (all three local PDF pages) | The original note transforms the total energy of two opposite light pulses, subtracts the rest/moving-frame energy balances, obtains `K0−K1=L(γ−1)`, and identifies the leading low-speed inertial-mass change. This supports the newly added distinct original-publication reference; it is not the free-action proof used in the manuscript. |
| Minkowski, printed p. 83 (PDF page 10) | Timelike/spacelike vector language, bilinear orthogonality and the proper-time line element/integral. |
| Minkowski, p. 84 (PDF page 11) | Proper-time derivatives, velocity–acceleration orthogonality and the reference to Planck's relativistic dynamics. |

The rest of the actual manuscript was evaluated by independent mathematics; the table is not a claim that this reviewer collated every original German page or every English translation page. Source-page access assertions in the author plan remain distinguishable from this reviewer's own inspection.

**Important original-result boundary:** Einstein's June 1905 work expression is kinetic energy, not by itself the original derivation of every historical rest-energy/mass-energy claim. The manuscript correctly introduces `E=mγc²` from a separately adopted modern action and derives system mass under separate additivity assumptions. At final recheck, the author added a distinct reference to the original mass–energy publication and I inspected its actual three German pages in `einstein1905_massenergy_de.pdf`. The reference's technical description matches the source, including the leading low-speed step. No new main-text formula was added by that reference, and the original pulse argument is not falsely labeled the manuscript's free-action proof. The paper's stated receipt date is visible on its last page; publication-date bibliography was not independently re-audited by this mathematical pass. Planck's original mechanics paper and the original massive-scalar/Dirac contributions still belong in their appropriate source/contribution records rather than being assumed covered by June 1905 or a citation in Minkowski. The quantum bridge here is a modern mathematical preparation, not certification of unwritten contribution chapters.

The institutional teacher–student material, Besso acknowledgment, broad priority and documentary influence claims are reserved to the separate historical review. The acceptance does not claim complete original-publication coverage for the whole book.

## Structure, strengths and final boundary

The chapter supplies the mathematics that a quantum course often imports without explanation: clock construction, the undetermined boost scale and its removal, causal geometry, action-versus-kinematics distinction, phase/covector behavior, SI field signs and the algebraic factorization constraint. It does so without turning relativity support into an unbounded general-relativity digression. The classical/modern and original/reconstructed routes are visible beside the claims they qualify.

No unresolved material mathematical defect remains within the identified Chapter 8 content. The final citation/notation-only changes were inspected in the saved file and the independent checker reran successfully. This is bounded chapter acceptance, not formal certification or a guarantee of absolute correctness, and it accepts no unseen later book content or new life-story profiles.
