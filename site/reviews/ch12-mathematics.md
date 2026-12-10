# C12 independent mathematical and scientific-figure review

Date: 2026-12-09. Reviewer: **gpt-6.1-sol**, explicitly a different model from the author. Scope: actual `book/chapters/ch12.html`, all **63 numbered equations, 13 propositions, nine complete solutions and three scientific figures**, with the calculation script, saved results, chapter ledger and selected original technical pages. This reviewer owns only this report, a uniquely named independent checker and selected research evidence in the reviews directory.

**Verdict: bounded mathematical acceptance after correction of the trace-reversal statement. No remaining substantive mathematical blocker found.** Reviewed HTML SHA-256: `7011e92e78d1f303f8613788f77236a356e97d04f941286430b9182de6eeb926`. This accepts the actual stated polynomial, bounded-kernel and finite-mode constructions. It does not certify all original applications, general unbounded representations, the full original string observable, biography, reproduction rights or whole-book completion.

## Located finding and saved correction

In §12.4 after equation 12.5, the original sentence said that a “cyclic reversal” preserves trace. This is false for arbitrary words in Hermitian letters: reversal gives the adjoint and hence conjugates a finite trace. A concrete counterexample is `P=diag(1,2,3)`, `Q=[[0,1,i],[1,0,1],[-i,1,0]]`, where `Tr(P²Q²PQ)=−2i` and the reversed word has trace `+2i`.

I sent this counterexample and requested a precise distinction. The **actual saved repair** now distinguishes cyclic rotation from Hermitian reversal, explains conjugation of the finite relative trace by its diagonal entries, and constructs real trace actions by word/reversal pairing with conjugated coefficients. It keeps the algebraic variation identity first under unrestricted complex variations and then restricts it consistently to Hermitian data. I read the repaired passage and independently checked the counterexample. The relative finite-supported variation theorem itself was not invalidated by the erroneous explanatory sentence.

Two ancillary items were sent separately. The footer's description of C13 as Dirac's route conflicts with the actual Schrödinger C13 manuscript; that navigation/prose issue needs reconciliation with the book plan. The matrix-field proof's operational differentiation hypothesis is sufficient for its conditional identity; an explicit locally uniform finite row/column-support condition would make it easier to check in a proposed infinite-array model.

## Independent evidence

Executed `book/reviews/ch12_math_check.py`, importing no author algebra or numerical routine. Its final run passes **3,856 assertions**.

- Word checks use the independent **polynomial differential representation**, Q acting by multiplication and P by −i times differentiation, instead of the author's recursive normal-order rewrite. They check canonical derivative identities for words through length seven, the free cyclic telescoping identity, both Born–Jordan averages and their generating equations, and the exact Born–Jordan/Weyl difference.
- An exact doubled-oscillator construction verifies the degenerate counterexample's motion, diagonal commutator and noncentral full commutator below any artificial truncation boundary.
- An independent complex Hermitian five-level example checks eigenvector equations and the third-order energy coefficient exactly. Finite angular ladders through j=7/2 satisfy the commutators and Casimir identities exactly.
- A noncommuting two-by-two matrix Maxwell wave example directly checks the symmetrized energy-flux conservation identity and exhibits the nonsymmetry of an unsymmetrized product.
- A direct three-mode Fock-state action sum uses **unequal occupations and complex Hermitian coefficients**. It gives mean `0.8399999999999997` and variance `2.6647999999999996`, matching the analytic covariance. This test is stronger than checking only a sum of equal-energy mode variances.
- All saved spatial-window traces and their deficit bounds are checked independently, with direct overlap quadratures for selected entries. The largest difference in a saved `Tr Γ²` is `1.7763568394002505e-14`. The Fourier-series identity is also tested against its explicit finite-tail guarantee. Printed coupled-mode values agree.
- **238 actual SVG curve vertices and all 28 actual cutoff bars** are checked using serialized coordinates and the actual axis calibration. The largest curve-coordinate residual is `8.079999815890915e-7` SVG points, consistent with rounding. Cutoff-bar signs, heights and compensating last entries are checked independently.

I actually viewed all three saved desktop browser figure/caption images. The cutoff defect, normal-mode branches/tangents and spatial-window/fluctuation curves agree with the formulas and numerical models; no visible clipping was found in those inspected views. The screenshots were produced by the author. I did not independently capture a browser session or rerun all mobile, print or MathJax checks, and do not recast author records as independent rendering runs.

## Mathematical assessment by location

### §§12.2–12.6: words, legitimate variation and the quantum condition

Finite-band arrays and their adjoints preserve the stated finite-support domain; finite products are well-defined there. Signed transition phases telescope through polynomial products. Infinite trace existence/cyclicity is correctly withheld.

The free cyclic derivative has the correct rotation/delete convention and reversed variation indices. The word-level telescoping proof is exact without any trace. Relative-action differences have finite support after multiplication by the specified finite-band factors, uniformly for the finitely supported variation and finite polynomial. Finite trace cyclicity, time integration by parts and independent matrix-unit test functions therefore justify the local Euler equations. The chapter explicitly does not turn this into a convergent absolute canonical action or derive the quantum condition from stationarity.

The commutator is conserved by cyclic dynamics. Distinct stationary energies then eliminate its off-diagonal entries, leaving the separately assumed diagonal relation. The nondegeneracy requirement is essential. The doubled oscillator with the stated two-by-two A genuinely satisfies the oscillator equations and diagonal condition while retaining a nontrivial equal-energy commutator block, so it is an appropriate counterexample rather than one that quietly breaks the mechanical assumptions.

Finite trace obstruction, cutoff boundary flux and the exact top-state defect are correct. The low-label finite-polynomial margin is a fixed-vector/domain statement and is properly distinguished from operator-norm convergence. The bounded-operator factorial contradiction is complete and correctly identified as a modern argument. No self-adjoint closure theorem for the unbounded array is inferred from these algebraic identities.

### §§12.7–12.9: canonical derivatives, ordering and energy

Scalar-shift/Leibniz derivatives descend to the canonical quotient, whereas the exhibited cyclic-derivative counterexample does not. The ordered polynomial normal form has a terminating spanning construction and an independent faithful differential-representation argument for uniqueness; the formal exponential is used coefficientwise, not as a purported normalizable state.

The double expansion of the power commutator proves equality of the two Born–Jordan averages and their cyclic generating equations, including r=0 or s=0. Adjoint reversal pairs the averaged terms correctly. Both displayed lower-order expansions for p²q² and the difference `B₂₂−W₂₂=−ℏ²I/6` are correct. The existence of two orderings with one classical limit is not confused with choosing a universal physical quantization rule.

The constructive extension to a fixed written free polynomial is valid in the one-pair polynomial canonical algebra. The cyclic Euler identity gives the compatibility condition; ordinary derivatives commute; integration of the unique normal form produces the Hamiltonian, unique up to a scalar inside that abstract algebra. This does not prove that a reducible operator representation has only scalar operators in its commutant.

Energy conservation follows from generated polynomial dynamics. Equality of transition-generator and mechanical-energy differences uses the separately stated nondegenerate and connected-graph hypotheses. The commutant proof and disconnected-offset example show why an unrestricted identification of W and H would be too strong. Explicit time-dependent coefficients give the stated external-energy balance instead of conservation.

### §§12.10–12.14: multiple pairs, transformations, perturbation and angular momentum

Cross-pair canonical relations are additional postulates; the tensor ladder constructs them on its actual invariant domain. The manuscript correctly does not transfer a fixed numerical bandwidth through arbitrary multi-index enumeration. The polynomial virial identity is valid with the stated stationary product-domain requirement and is not automatically extended to singular Coulomb potentials.

Real linear transformations satisfy the correctly ordered symplectic condition. Similarities preserve algebra only on the stated bijectively transported domain, and general similarity is distinguished from unitarity. The nonlinear phase shear is explicitly implemented on compact smooth wave functions rather than by an unproved exponential preserving the finite oscillator domain; its ordering term and dimensions check.

Formal conjugation has the correct commutator signs, anti-Hermitian first transformation and second-order diagonal correction. The finite-band fixed-order qualification is adequate. The third-order recursion includes both the length-three path sum and normalization-dependent subtraction, with the correct gaps; explicit H₂/H₃ terms of the more general source problem are not falsely included in this restricted H₀+λV model. Degenerate perturbation is first diagonalized inside its finite equal-energy block. Basis invariance of summed squared amplitudes is an exact finite identity; measurement interpretation and common line prefactors are identified separately.

The coupled oscillator rotation, strict stability interval, exact normal-mode spectrum and first-excited splitting are correct in the constructed representation. Taylor comparison is uniform only away from the instability, as stated.

Canonical orbital angular commutators and their signs are correct. Finite Hermitian angular generators admit the proved top/bottom ladder: positivity, finite termination, j(j+1), 2j integral, no internal breaks and orthogonal-complement decomposition are all supplied. A half-integer abstract ladder is not equated with a half-integer orbital wave function. The vector projection rule is necessary, not a substitute for full j-to-j′ selection/intensity theory. Minimal coupling gives the correct Larmor sign and diamagnetic term; dropping B² is properly not uniform over unbounded spatially extended states.

### §§12.15–12.17: continuum kernels, ordered fields and spatial covariance

The continuous-label example is genuinely bounded on its finite energy interval. Cauchy–Schwarz bounds the kernel; absolute integrability justifies composition and differentiation. Exact energy multiplication has no normalizable point eigenvectors. Its kernel observables may nevertheless have ordinary eigenvectors, as the solved rank-one example shows. None of this is advertised as the general unbounded spectral theorem.

The matrix Poynting identity preserves every product order. Symmetry/positive energy and the symmetrized flux are justified on their common product domains; the entrywise divergence proof is correct under the stated differentiability/control assumption. The conditional retarded dipole field yields the correct angular integral and diagonal power coefficient. The positive ground-state diagonal exposes why this ansatz is not already a physical spontaneous-emission law. Pair rearrangement of a total label sum cannot assign power to individual initial states, and the chapter does not make that inference.

The finite-mode weighted expectation converges for all fixed polynomial moments. The fourth-product pairings, single commutation and subtraction of the mean square prove the full Hermitian quadratic-observable covariance, including unequal occupations. The comparison with independent commuting complex Gaussian amplitudes has a precisely stated probability law and correctly omits the linear term.

The finite spatial-window overlap is positive and bounded by identity. Its diagonal, off-diagonal magnitude, separation multiplicity, mean and variance are correct. The Abel-regulated logarithmic Fourier argument justifies the required sine-square series including its limit interchange. The finite tail and harmonic sum give the stated nonnegative logarithmic deficit bound. Consequently the variance ratio tends to one at fixed positive window fraction and occupation; the displayed variance itself diverges with the mode count. The detector-shrinking problem correctly gives the opposite order-of-limits result. This is a controlled theorem about the defined number-conserving narrow-band model, not the complete original instantaneous string energy or a proof of its zero-point cancellation.

### All nine complete solutions

The cyclic-action versus conserved-energy example, four-label commutator expectation, disconnected energy origins, nonlinear shear, numerical oscillator comparison, j=3/2 matrices, rank-one continuum kernel, two-mode noise and finite-window correction, and shrinking-detector asymptotics are correct. Core proofs are provided in the main text; no required argument is assigned unsolved to the reader.

## Original technical pages inspected and remaining coverage

I actually inspected **22 original German page images**:

- Born–Jordan: 864, 867, 869–871, 874, 885–888.
- Born–Heisenberg–Jordan: 562, 565, 574, 588, 590, 596, 600–601, 606, 610, 614–615.

These support the technical source mappings for cyclic and scalar-shift derivatives, nondegeneracy, the divergent diagonal sum, canonical completion, block ordering, similarity conjecture, third-order perturbation, unbounded-spectrum extrapolation, angular sign/conventions, resonators, energy fluctuations and explicit zero-point cross-term cancellation. Selected additional pages were independently rendered from the local originals into uniquely named review evidence files. This is not an all-page collation or certification of every source claim, receipt/issue date, retrospective recollection or biographical assertion.

A specific further source obligation was sent to the root: **Born–Jordan p. 886 equations (97)–(99)** give ordered Maxwell stress, radiation momentum density and local momentum balance; equations **(100)–(102)** develop the Hertz-vector/spherical-wave route. Current C12 proves the energy/Poynting identity and assumes the retarded dipole field, so those original arguments are not yet reconstructed by it. They need explicit later field coverage rather than being counted complete under a general “matrix electrodynamics” label.

Retain the already listed C14 unbounded/continuous framework, B05/C19 full vector selection and intensities, C17 general transformations, C29 full original string/zero-point/radiation program, earlier Born/aperiodic scattering originals and later Weyl group/Fourier obligations. No mathematical pass of this modern finite-window model closes the original string calculation by substitution.

## Science-editor standard

Within the bounded verdict, the manuscript states precise claims, defines the domains and two derivatives, supplies the mechanisms and proofs, separates postulates/conditional theorems/formal approximations, and gives concrete numerical, source-image and visual evidence. The false trace explanation was detected, corrected and actually rechecked. Independent cross-model review reduces correlated errors; it cannot guarantee absolute correctness, replace formal verification or certify absent later book content.
