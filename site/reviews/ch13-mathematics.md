# C13 independent mathematical and scientific-figure review

Date: 2026-12-09. Reviewer: **gpt-6.1-sol**, explicitly a different model from the author. Scope: the actual full `book/chapters/ch13.html`, all **86 numbered equations, 12 propositions, six complete solutions and four scientific figures**, with the supplied equation/source ledgers, generator, saved results and selected original technical passages. No chapter or shared-ledger edits were made by this reviewer.

**Verdict: bounded mathematical acceptance after one local regularity repair. No remaining blocking mathematical defect found.** Reviewed HTML SHA-256: `41684ff02d696e4c1da5c4d7a9bc1ce01f41bb69620cc415b8a46b4f02f0fa17`. Acceptance concerns the exact constructions and stated approximations in this manuscript. It does not certify the full original Schrödinger corpus, unseen later specializations, general representation theory, biography, source rights or whole-book completion.

## Located repair and actual recheck

In §13.14, the existence example originally said to take “any previously constructed Dirichlet solution.” The earlier construction includes arbitrary finite-norm mild states without pointwise derivatives or boundary values, whereas the local gauge proof requires stated time/space regularity. I requested a restriction to a finite sine-mode solution, or a separate weak/mild argument.

The actual saved passage now takes a **finite sine-mode Dirichlet solution**, explicitly noting that it has the derivatives required by the local calculation. Multiplication by the stipulated smooth gauge phase then gives the asserted classical solution, preserves Dirichlet endpoints and the proved domain, and yields zero electric field. I rechecked the saved repair. This closes the finding without claiming a general mild gauge theorem.

## Independent computations and inspected visuals

`book/reviews/ch13_math_check.py` imports neither author calculation script nor its model functions. Its final executed run passes **395 assertions**:

- Independent polynomial construction verifies the Hermite differential equations and Gaussian orthogonality through index eight. Seventy-five-digit integrals give exterior weights `0.157299207050285130658779…`, `0.111610225094712559977029…` and `0.095069434885726309618694…`, matching the printed values.
- The two-mode density and current are reconstructed from the complex wave itself. Symbolic differentiation verifies local continuity, the left-half integral and midpoint flux.
- Independent Gauss–Legendre integrals construct the position and cosine-potential matrices, including selection rules and signs. Actual fixed-point iterations test the existence construction and error estimates at interior couplings and the stated endpoint |g|=3/8.
- A parity-reduced Jacobi realization independently checks the stationary energies. At all four saved high-precision couplings, its ground energies differ from the saved 12-mode values by at most `3.23e-70`. The full omitted-mode residual squares and lower-bound widths agree independently. Enlarging the parity section produces energies inside those numerical residual intervals. These remain floating-point evaluations of the proved estimate, not outward-rounded interval certificates.
- The pulse is independently integrated in the **ordinary Schrödinger picture**, using the separately quadrature-derived position matrix and tighter ODE tolerances. The author used the interaction picture. Across the saved 12/24-mode checks at all three frequencies, the largest second-mode-weight difference is `5.692061405548898e-19`. Direct time quadrature independently checks the first-order amplitude and both frequency contributions.
- Exact finite matrices verify the cutoff commutator and missing-product path. Symbolic product rules check kinetic-momentum gauge covariance, the ordered square and time-phase term. The defined two-level rotating-frame square is also checked exactly.
- **3,853 actual saved SVG curve/band vertices** are checked using the SVG's own axis-tick calibration and clipping rectangles. This includes Hermite densities, all two-mode plots, stationary energy/error/bound curves, the pulse curve and its filled full-model perturbation envelope. Largest reconstructed data discrepancies are about `2.51e-8` for the density plots, `1.62e-9` for the stationary-energy curves, `3.68e-12` for the small stationary-error curve and `1.90e-12` for the pulse band, consistent with serialized plotting-coordinate/tick rounding and finite numerical calculations.

I actually viewed all four saved desktop browser figure/caption images. Mode nodes and tails, turning-point labels, density/current directions, perturbation bounds, pulse resonance, legends and captions agree with the mathematics. No visible clipping or contradictory physical interpretation was found in these views. The screenshots were produced by the author; this reviewer did not run a separate browser capture, mobile, print or MathJax validation. Those author records are not recast as independent rendering tests.

## Located mathematical findings

### §§13.2–13.4: analogy, variation and endpoints, equations 13.1–13.13

The logarithmic classical-action substitution correctly produces a nonlinear first-order equation, not a Laplacian. The new variational problem and local potential extension are declared physical hypotheses. Complex first variation, use of both η and iη, the continuous bump test and the converse energy identity prove the stated stationary equivalence on its actual C² Dirichlet domain. Stationarity is correctly distinguished from minimization.

The Robin endpoint variation has the correct opposite-end signs and dimensions. The Green identity proves symmetry under common real endpoint conditions; the text does not infer self-adjointness from it alone. The distinction between a boundary model and a literal potential taking an infinite real value is maintained.

### §§13.5–13.7: completion, sine completeness and the Dirichlet domain, equations 13.14–13.31

The completion construction is valid. Cauchy–Schwarz and the triangle inequality control representative limits. Approximation of classes by compactly supported representatives proves completeness; a subsequence with summable norm differences gives an almost-everywhere function representative through local L¹ summability and a global L² Fatou bound. No unproved identification with every measurable L² function is needed for the subsequent constructions.

The full free interval spectrum has correct positive/zero/negative-energy endpoint cases. The positive Fejér kernel is explicitly normalized; its near/far estimate establishes uniform approximation of the odd compact-support extension by sine polynomials. Finite orthogonal projection then supplies Parseval, completeness, uniqueness and the onto ℓ² map without presuming a projection or spectral theorem. The energy inequality uses only a finite cosine projection, as the text correctly explains.

The weighted square-sum Hamiltonian is dense, closed and self-adjoint by direct coefficient and adjoint-domain tests. The differential-domain equivalence is justified: weighted coefficients give uniformly convergent function and first-derivative series; norm convergence of second derivatives gives an absolutely continuous first derivative by an integral estimate. Conversely, two valid integrations by parts and Parseval recover precisely the weighted domain. The larger finite-mean-energy form domain is distinguished from the operator domain by an explicit sequence. Subtracting the bounded real multiplication term in the adjoint identity proves the stated bounded-potential theorem on the same domain; its lower bound is correct. No complete spectral theorem for every bounded potential is silently imported.

### §§13.8–13.9: Hermite completeness and the oscillator realization, equations 13.32–13.45

Rescaling, normalization, ladder actions, commutators, polynomial recurrence, Rodrigues relation and energies have the correct factors and units. The positive-Gaussian orthogonality sign argument proves all n zeros real, simple and sign-changing; it is not merely inferred from plotted examples. Turning points are correctly distinguished from wave boundaries.

The completeness proof closes the usual ladder-exhaustion gap. Orthogonality to every Hermite mode annihilates all Gaussian-weighted moments. Absolute domination justifies the exponential generating integral for each complex parameter. Its vanishing Fourier transform, convolved with the explicitly derived Gaussian Fourier kernel, gives zero Gaussian convolutions. Translation continuity in L¹ is established from compact-support approximants, so the approximate-identity limit forces the original function to vanish. Finite projections then give the full expansion and norm identity.

The oscillator is a **specified self-adjoint diagonal realization** with its stated weighted domain. The distributional differential identity follows by taking limits against compact smooth tests. The chapter does not assert an unproved maximal differential-domain characterization or pointwise second derivatives for arbitrary initial states. Explicit bounded inverses outside the diverging energy list establish spectral exhaustion of the two constructed realizations. The product-space proof supplies the needed section membership and contractions before applying one-coordinate completeness inductively; the degeneracy count concerns independent coordinates, not particle statistics.

### §§13.10–13.11: evolution, current and interpretation, equations 13.46–13.56

Mode phases give unitary strongly continuous evolution. The finite-part/tail proof gives norm differentiation exactly on the weighted operator domain; conversely, the derivative's scalar coefficients force that domain. Invariance and uniqueness follow within the declared setting. Mild evolution is kept distinct from pointwise or norm-valued differentiation.

The two-mode beat density, left-half weight and signed current agree. Subtracting conjugate equations yields the local conservation law, with the correct imaginary-potential source term. The Dirichlet graph-domain weak extension has adequate uniform first-derivative and norm time-derivative control for its product limits. The text does not invent a pointwise current for an arbitrary mild state. Position and energy measurement rules remain additional postulates; norm conservation and Fourier completeness alone are not claimed to derive them.

### §13.12: bounded perturbation and full residual, equations 13.57–13.66

The projected inverse has the correct denominator, operator norm and domain range. The fixed-point ball is complete; the self-map estimate 9/32 and contraction constant 3/8 are correct at a≤1/8. Iteration therefore constructs an actual eigenvector, not just formal coefficients. Its reality, normalization, bounds `||η||≤2a` and `||η+εR₀QWu||≤5a²`, and the cubic energy remainder follow with the printed constants.

The complement estimate genuinely proves the ground-state assertion: orthogonality to u+η controls the unperturbed-ground component, leaving the stated gap below the complement. Cross terms vanish by self-adjointness and the eigenvalue equation. The cosine perturbation couples the ground state to mode three, giving the actual denominator 8E₁, second-order coefficient −g²/32 and printed controlled regime.

The residual inequality uses the full H-action, including omitted modes. Its proof expands a nonnegative squared norm plus a positive complement form, requiring no application of H² or unstated spectral-measure theorem. When μ<B, it yields the stated two-sided ground-energy bound. The numerical caveat about floating-point residual evaluation is necessary and correct.

### §13.13: driven evolution and graph-domain control, equations 13.67–13.74

The interaction operator is bounded, self-adjoint and strongly continuous. Vector Riemann integration suffices; no operator-norm continuity of the free unitary group is presumed. Ordered-simplex volume yields the factorial norm bound, uniformly summable Dyson series, strong equation, uniqueness and exact first-order tail. Backward construction supplies the inverse, so norm preservation is strengthened to unitarity.

For original strong evolution, the graph norm is complete because H₀ is closed. Integration by parts and the arithmetic–geometric mean inequality give the printed derivative constant. The multiplication identity and W/W′/W″ bounds give the stated graph operator bound, domain invariance and graph continuity. Repeating the ordered construction there validates the product differentiation with U₀(t). Thus the unbounded free part is controlled rather than formally cancelled without a domain argument.

The finite pulse retains both frequency terms, the sinc value at zero and a genuine finite-time remainder. The modal-weight error follows by expanding a perturbed squared modulus. The dipole matrix element has the correct negative x-element and charge-dependent potential sign. Neither indefinite first-order resonant growth nor a two-level reduction is claimed as exact for the full cosine-driven interval.

### §§13.14–13.15 and all six solutions, equations 13.75–13.86

Minimal coupling is an additional model premise. The ordered kinetic square, gauge phase sign, scalar-potential time term, covariant current and continuity correction are correct under the stated smoothness assumptions. The repaired existence example stays in that regularity class.

The coefficient map intertwines coordinate/momentum expressions and all finite ordered polynomials on the invariant finite Hermite domain. Every product is well-defined there with finite paths. The chapter does not silently upgrade this algebraic correspondence to a theorem about all maximal unbounded domains or all canonical representations. Heisenberg phases, oscillator equations and the finite-cutoff defect have the correct signs and indexing.

The six complete solutions correctly establish the Neumann modes and their completeness; the p-series thresholds for state/form/operator/second-time-derivative domains; exact rotated coupled-oscillator spectrum and first-order degenerate splitting; cancellation of a spurious free current under a pure gauge; the exact defined two-level solution including detuning; and the deleted cutoff path in Q². No necessary main-text proof is assigned to the reader.

## Original technical sources actually inspected

I inspected **23 actual original German page images**, not merely the source ledger:

- Part I: 361, 362, 376 — logarithmic/variational proposal, coefficient choice and normalized correction note.
- Part II: 489, 515, 516, 518, 519 — explicit qualification of the provisional substitution, Hermite conventions/energies/turning scale, products/degeneracy, completeness proviso and Fues acknowledgment.
- Part III: 440–442, 448–449 — differential setting, discrete/completeness assumptions, formal perturbation and degenerate starting-basis discussion.
- Part IV: 112–113, 124, 133, 137–139 — complex first-order time equation, harmonic electric perturbation, continuous-spectrum caution, separate relativistic-magnetic proposal, configuration-space continuity and charge marginals, current ambiguity and interpretative reservation.
- Equivalence paper: 737–739 — ordered expressions, assumed complete system, decay/integration-by-parts condition and matrix construction.

These passages support the technical mappings used here. The complete original papers contain substantial applications not reconstructed by this manuscript, as its scope map states. I did not collate every page, independently check every receipt/publication metadata claim, transcribe a historical translation or certify the human-life narrative. Modern completeness/domain, contraction, graph-evolution and remainder proofs must remain identified as modern constructions rather than results printed with those hypotheses in 1926.

## Science-editor contract and remaining corpus scope

The five-part standard is satisfied within this bounded scope: precise model versus theorem claims; explicit definitions and domains; full mechanisms rather than symbolic analogies alone; stated hypotheses and failure boundaries; and concrete independent computations, source images and visual evidence. The single detected regularity overreach was repaired and actually rechecked.

Keep the **C15 Coulomb/angular/rotator and Stark obligations, C14/C16 continuous-spectrum and measurement bridges, C20 relativistic specialization and C14/C17 general representation/domain work** open. The additional micro–macro, Compton, matter-wave energy–momentum and energy-exchange papers remain corpus work. This report accepts none of that absent material. Cross-model verification is useful independent scrutiny, not a formal proof-assistant certificate or guarantee of absolute correctness.
