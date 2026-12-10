# C07 independent mathematical review — frozen sections 7.1–7.5

Date: 2026-12-08. Reviewer: gpt-6.1-sol, separate from the author model.

## Exact review boundary

Read the actual complete sections 7.1–7.5 of `book/chapters/ch07.html`, numbered equations (7.1)–(7.49), their proofs and numerical example; the actual figure generator, saved results, research ledger and C07 notation entries. Also inspected the introductory source-attribution paragraph and relevant source notes. Applied the science-editor precise-statement/definition/complete-proof/boundary/concrete-evidence standard and project verification protocol.

The chapter file is being extended after this slice. Acceptance therefore uses a **section hash**, not the moving whole-file hash: extract from `<h2 id="actions">` through the end of §7.5, stopping before the next `<h2` after `<h2 id="correspondence">`; normalize line endings by Python text reading and strip trailing whitespace. The independent checker prints the resulting UTF-8 SHA256.

Reviewed slice SHA256: `a5317872becfff81e5419f25947b9d6bf7f982e3fe5e1dac70021e7907e2341d`.

**Bounded verdict: no unresolved material mathematical defect found in this identified slice after the eccentricity-symbol repair.** Its 49 formulas/proofs, numerical example and actual scientific figure pass the independent checks below. This is not acceptance of §§7.6 onward, an unseen problems section, full chapter completion, general action-angle/adiabatic theory, full historical contribution/source coverage or the book. Later changes to the reviewed slice require an affected recheck and new hash.

## Located finding and source improvements

1. **§7.3, proof following (7.22):** `dr=ae sin u du` used an undefined e. Requested `dr=a εorb sin u du`. The saved file now has the explicitly defined eccentricity, and I re-read the actual repair. No integral coefficient changed.
2. **Precise original-result locator:** independently inspected Sommerfeld's original pp. 52–55, beyond the author's earlier pp. 45–51 source access. His actions and exact energy are pp. 52–53, eqs. (13)–(17); weak-coupling coefficients/splitting are pp. 54–55, eqs. (19)–(21). Recommended these precise citations near (7.34)/(7.39). The modern proof and explicit Taylor remainder remain reconstruction.
3. **Source-access precision:** the original p. 9 image actually prints “A. Wilson” in the acknowledgment and footnotes. This is not an OCR substitution. The publisher's William Wilson identification is a separate bibliographical check; this review does not silently correct the original print or deduce priority from the initial. Sommerfeld's p. 54 explicitly credits a W. Lenz field-post letter for the closed spectral expression; this is a documentary lead, not a claim that the full letter was read.
4. **Ledger synchronization:** at initial inspection, the C07 notation ledger stopped at §7.3. Requested extension for the relativistic and Fourier/rate symbols when the whole chapter ledger is finalized. Main-text definitions themselves are present and coherent; this is not an algebraic blocker.

## Independent proof audit

### §7.1: oscillator action and selected canonical invariance

The motion-oriented phase ellipse gives J=2πE/ω=E/ν and I=E/ω, with correct units and period. Its quantization is distinctly an added prescription. The zero-energy point is a limit of areas, not a regular orbit or a proof of zero-point energy.

The canonical statement is deliberately restricted to `p dq−P dQ=dF` with a single-valued F near the whole closed cycle. Its integral vanishes by the endpoint identity. This proves the stated theorem without falsely claiming that preservation of a local symplectic two-form alone fixes all global periods. Multivalued angular generators and choices of independent cycle lattice remain outside this selected result.

### §7.2: the uniform slow-time bound

Independently derived the scaled complex equation `z′=iωz−(a/2) conjugate(z)`, with |z|²=2I. Nonzero initial data and uniqueness of the linear classical ODE keep z nonzero, permitting a continuous unwrapped phase on each physical interval. Real/imaginary parts give `I′/I=−a cos2θ` and `θ′=ω+(a/2)sin2θ` with the correct signs.

For Ω positive C² on the fixed slow-time interval, the bounds |a|≤εA1 and |a′|≤ε²A2 are valid. The selected ε0 gives d≤θ′≤L. Differentiation gives |θ″|≤εB with B=K1+ε0A2/2+A1L, so no extra third derivative of Ω is being assumed. Integration by parts against the rapid phase produces the two-endpoint bound εA1/d and integral bound `ε²[A2/(2d)+A1 B/(2d²)]`. Multiplying by S/ε yields precisely the claimed Cε on the entire long interval, uniformly in initial phase and amplitude. Exponentiating gives the displayed relative bound; its lower deviation is smaller than the upper one.

The units also close: A1,d,L are inverse time, A2 and B inverse time squared, and C is dimensionless. Constant Ω gives C=0 and exact action conservation. Positivity of the minimum frequency and the nonzero-solution hypothesis are necessary; the proof is not uniform at a zero-frequency crossing and is not a quantum adiabatic theorem or a general separatrix theorem. The long-time conclusion is earned by oscillatory cancellation, not by integrating a merely O(ε) derivative for time O(1/ε).

### §7.3: Coulomb actions, closure and degeneracy

The reduced-mass Hamiltonian and turning radii have the right reference energy and positive coupling. The signed eccentric-parameter loop traverses the outward/inward radial momentum branches consistently. The rational identity in (7.24) and two-half-interval tangent substitution give the convergent reciprocal integral 2π/√(1−εorb²). The resulting radial action is `2π[μκ/√(−2μE)−L]`; the angular period is 2πL. Solving for E gives dependence on their sum with the correct 2π normalization.

The manuscript correctly separates independent invariant-set cycles from the actual physical trajectory in the full phase space. The explicit physical time map gives the radial period, and the angular advance integral gives exactly 2π. Consequently equal energy derivatives reproduce the actual Kepler angular frequency. No general Liouville–Arnold theorem or global canonical-coordinate existence is smuggled into that calculation.

Two selected old action rules then yield n=nr+ℓ, the inverse-square energy and eccentricity √(1−ℓ²/n²). Circular radial action is a continuous zero-cycle limit. L→0 is a singular collision limit and is not treated as the same limiting regular torus or as proof against quantum zero angular momentum. The labels are expressly old orbital labels, not automatically modern wave-theory ones.

### §7.4: fixed-center relativistic model

The Lagrangian's velocity domain, canonical momenta, positive-root Legendre transform and total-rest-energy reference are coherent. This is an adopted external static Coulomb Hamiltonian, not a fully relativistic two-body theory; replacing m by a reduced mass would not repair that missing structure, as the text states.

For 0<Etotal<mc², L>κ/c and positive radial discriminant, squaring Etotal+κ/r>0 introduces no negative-root branch. A,B_r,C_r and the two positive radial turning points follow correctly. Reusing the proved radial integral gives `Jr=2π[B_r/√A−√C_r]`. Quantization and positive-root inversion produce (7.34). The circular nr=0 case is explicitly a merged-turning-point limit. The conversion `B_r/√A=Etotal κ/[c√(m²c⁴−Etotal²)]` has the required units of action and the printed c factor is correct.

The weak-coupling calculation fixes nr,ℓ and a compact u interval strictly below ℓ². Direct differentiation gives the displayed g″(0), f′(0), f″(0), and the α⁴ term `−mc²ακ⁴[ n/ℓ−3/4 ]/(2n⁴)`. Continuous third derivative gives the actual stated remainder bound; no uniformity at the critical angular momentum is claimed. The rest-energy subtraction and every remainder term retain energy units.

Hamilton's radial/angular velocity ratio gives w′=−pr/L. Its first integral yields the precessing inverse-radius oscillator, positive b=√(1−κ²/(c²L²)), and periapsis spacing 2π/b. Turning-point extension by smoothness is legitimate for the noncolliding orbit. A circle has no distinguished periapsis, and the text limits that language appropriately. Loss of the positive centrifugal coefficient is a boundary of this point-source cycle construction, not a theorem about real high-Z atoms. No spin variable or later Dirac state classification is asserted.

### §7.5: Fourier reconstruction, power and correspondence

Four integrations by parts for a C⁴ periodic real dipole give the vector coefficient bound M4/|k|⁴. Hence the series and its first two differentiated series converge uniformly. The positive Fejér kernel has the correctly counted finite coefficients, unit mass and off-origin bound. The two-part modulus-of-continuity estimate establishes uniform Cesàro reconstruction; convergence of the original partial sums then identifies their limit with the dipole. The fundamental-theorem-of-calculus identities justify termwise differentiation, rather than invoking an unrestricted Fourier differentiation theorem.

Finite exponential orthogonality and uniform convergence of the second derivatives justify passage to the squared-norm average. The Hermitian vector norm and reality pairing give the factor two between all signed harmonics and positive harmonics, producing the coefficient in (7.43). The electric-dipole far-field law itself remains an adopted physical approximation. The proof does not bound higher multipoles, relativistic terms or the long-wavelength validity of arbitrary high harmonics of an extended source.

The frequency-gap Taylor theorem has the exact curvature-error coefficient k²ℏ/(4π), with the entire action interval inside the domain. A large label alone supplies no such relative error control. The proposed rate relation A hν≈Pk is clearly an additional correspondence hypothesis, not a consequence of Parseval or the energy-gap bound. Its oscillator specialization gives `q_e²ω² n/(6πε0 μc³)`, with units inverse time and correct harmonic-amplitude normalization. No finite-n emission mechanism, vacuum-field state or unjustified zero-point replacement is inferred.

## Independent numerical and actual-figure evidence

Saved and ran `book/reviews/ch07_math_check.py`, importing no author generator. It performs 42 independent symbolic/numerical assertions with SymPy and 65-decimal mpmath where applicable. Direct r-space quadratures check several nonrelativistic and relativistic radial actions, separate from the manuscript's eccentric-parameter evaluation. Relativistic orbit first integrals and the energy derivatives at zero coupling check independently. A concrete smooth vector dipole checks the signed-harmonic/positive-harmonic Parseval normalization.

For the linearly increasing oscillator frequency I used a separate special-function solution, not the author's DOP853 method. With x=ω/√rate, the equation is qxx+x²q=0; its two functions √x J±1/4(x²/2) were independently checked against this ODE. Solving their two initial-value equations and evaluating all 10,001 sample times gives largest logarithmic action errors:

| ε | Independent reference | Saved author result |
|---|---|---|
| 0.1 | 0.009839912355826536 | 0.009839912355827657 |
| 0.05 | 0.0049594773628620845 | 0.0049594773628620845 |
| 0.025 | 0.0024897706553577387 | 0.002489770655357516 |

The endpoint energies/actions and explicit constants also agree. C=0.6111621263136415 and all three proved bounds are reproduced. This checks the numerical values by an independent route; the analytic theorem supplies the all-time bound. The author's refinement comparison is correctly labeled a consistency check rather than certified ODE error.

Actually viewed the rasterization of the saved `ch07-adiabatic.svg`: left energy changes approximately with frequency; right logarithmic action stays well within ±C. Labels distinguish slow time, normalized energy and action scaling. Parsed the actual SVG and independently decoded/recomputed all 461,692,1069 vertices of the three right-panel curves. Maximum differences from the Bessel reference are respectively 1.81×10−8,3.06×10−8,6.93×10−8 in scaled logarithmic action, consistent with serialized coordinate precision. This is actual-asset geometry/data inspection, not merely reading generator code. The curves remain sampled illustrations; their smooth-looking polyline is not a numerical proof between samples.

## Exact source access and limits

Actually inspected original saved Sommerfeld page images pp. 9,44–46,49–55. These support the Wilson acknowledgment, Epstein/Schwarzschild comparison, fixed nucleus and old variable-mass notation, critical-angular-momentum warning, radial/azimuthal action rules, closed energy formula and its expansion. The map is old azimuthal n→ℓ, old radial n′→nr, old W→Etotal−mc², and old E/e→nuclear charge Z. The displayed original formula (17) agrees with the reconstructed (7.34); eq. (21) agrees with the α⁴ splitting coefficient. This reviewer did not inspect all 94 pages, the continuation on X-rays or the full Wilson original.

Actually inspected Ehrenfest's original English pp. 576–579, including the communicated meeting date on p. 576 and the distinction between the adiabatic hypothesis, mechanical invariant, and difficulties at singular motions. The 1917 KNAW catalogue year is distinct from the June 1916 meeting date. Proposition 7.2's explicit finite-rate constants and proof are modern reconstruction, not claimed as a verbatim original theorem. The related German paper and Ehrenfest's full original corpus were not collated in this pass.

Read the supplied Bohr 1918 retypesetting's introduction and general-principles passages. It visibly contains a faulty energy-difference equation and must not control modern formulas. The chapter correctly marks it as a later edition, not an untouched original facsimile. No original-page collation of that paper, full precise historical rate correspondence, biographical completeness, original letters or image reuse rights is certified here.

## Acceptance meaning and work still outside this slice

The mathematical standard is strong: it proves the selected finite-rate and Fourier claims, distinguishes cycles from trajectories, and exposes the physical postulates where the mathematics cannot supply them. Classical and quantum adiabatic claims, exact functional identities, approximation errors and empirical correspondence hypotheses remain separate.

Independent review is bounded evidence, not formal verification or infallibility. Later sections, problems/solutions, BKS and its experimental discrimination, additional source publications, documentary human-life material and full-chapter presentation remain unreviewed by this slice verdict. This report must be extended after their actual drafts freeze; no global “C07 complete” flag follows from it.

## Full mathematical manuscript extension: §§7.6–7.8 and all eight solutions

Date: 2026-12-08. Actually read the complete saved extension, equations (7.50)–(7.60), all eight solutions, changed generator/output and actual new SVG. Rechecked compatibility with the first slice, whose later changes add the requested original-result citations without changing the accepted arguments. Its current normalized section hash is `756d4d67b58399d26ad4785f62da368cc0d9decc3d4136ac8c112f96c53d6507`.

**Located repair:** Problem 4 initially called mγc² the “free kinetic energy.” This is total free-particle energy including rest; kinetic energy is (γ−1)mc². Requested the terminology repair, then actually read the saved “free-particle total energy, including rest energy” correction. The calculation and its positive circular root were already correct. Problem 2's frequency-slope units are now explicitly s−2, also correctly rechecked.

### New proof checks

* **Integer cycles:** the lifted phases close by integer windings, so integrating the canonical one-form gives the stated integer combination of actions. A full primitive cycle-basis change has integer matrix and inverse, hence determinant ±1; the cofactor formula proves the converse and preservation of the integer action lattice. The doubled-cycle counterexample correctly exhibits the enlarged admissible action set when a nonprimitive sublattice is substituted. This is conditional on the specified invariant torus, not a global integrability theorem. The interacting-coordinate mixed derivative is −2κe/(q1−q2)³, which obstructs that additive Cartesian separation and does not prove general nonintegrability.
* **Mean balance:** the independent emission/absorption example has zero mean imbalance and variance 2εγ²rT; its relative RMS is √(2/(rT)). Nonzero variance excludes almost-sure balance, without assuming this example equals the full BKS model or includes field/unobserved-channel energy.
* **Marked source and backgrounds:** the four mark probabilities satisfy the stated Fréchet bounds. Directly summing the one-event generating polynomial and Poisson series gives (7.54). Its marginals, mixed derivative and covariance rcχT are correct. Correlated marks within an event are distinguished from independence between events, and common-disturbance alternatives are not excluded by covariance alone.
* **Finite window:** the accepted square-band area is 2δT−δ². Source distinct-origin factorial moments plus independent-background terms give λAλB Hδ; same-origin marks add rcχT. This is exact for the specified ideal tags and all-pairs counting rule, not for arbitrary dead-time/first-partner electronics.
* **Null variance:** independently reconstructed the four index-coincidence classes of Cδ². The both-distinct term cancels the squared mean; both-equal gives λAλB Hδ, and the two single-index-overlap terms give λAλB(λA+λB)∫l(t)²dt. Piecewise integration for δ≤T/2 gives Qδ=4Tδ²−10δ³/3. The units are time² for H and time³ for Q, making the count moments dimensionless. Extra variance therefore does not imply correlated incoming streams. The text properly avoids promoting a small relative variance correction into a proved Poisson distributional approximation.
* **Tail/timing bounds:** the nonnegative-square argument gives the stated conservative Chebyshev upper-tail bound for a threshold above the null mean. A Gaussian lag integrates to erf[δ/(√2σt)]. Guard intervals/boundary response are explicit additional conditions for rcχT pδ; the ideal-tag null variance is not asserted for arbitrary delayed instruments. No full likelihood, historical raw-record fit or significance estimate is manufactured.

All eight complete solutions pass independent reconstruction: primitive matrices and doubled-cycle counterexample; zero-frequency action divergence with nonzero endpoint momentum; n=3 actions/eccentricities; the relativistic circular limit; identical Poisson singles with different joint laws; δ=T/2 mean/variance and Fano correction; valid source-efficiency nonidentifiability; and why a constant spectral offset preserves line gaps but cannot simply be assigned a radiating lowest classical orbit. These solutions are additions/checks, not substitutes for the main proofs.

### Executable and actual figure checks

Extended `ch07_math_check.py`: **64 independent assertions now pass**, with the earlier Bessel/action/Fourier checks retained. Added symbolic PGF moments/covariance, mixed interaction derivative and squared gate-length integral; independent numerical quadratures of H,Q at three gate widths; all recorded half-window means, variances and Fano factors; and primitive matrix checks. The sample numbers 0.75/1.9166666667, 75/1241.6666667 and 7500/1174166.6666667 agree with the exact formulas for expected singles 1,10,100.

Actually viewed a rasterization of the saved `ch07-coincidences.svg`. The accepted band lies along the diagonal, the axes use separate detector times, and the logarithmic Fano curves grow above one with rate/gate width as predicted. Independently decoded its six actual polygon vertices: area 0.27750000174414335 versus exact 0.2775, with every boundary obeying |u−v|≤0.15 to serialization precision. The generator's right panel uses the exact finite-window null formula over its valid δ/T≤1/2 range. Neither panel is mislabeled as historical detector data.

### New source access and remaining boundary

Actually inspected original BKS images pp. 786,792–793,799: they support the Slater/Kramers attribution, the distinct treatment of distant transitions and collisions, and the statistical-conservation/scattering discussion. The modern Poisson model is not attributed as their literal equation. Independently opened the publisher's original [Bothe–Geiger author abstract](https://link.springer.com/article/10.1007/BF01331702), confirming the detected-pulse fraction and variable-delay/resolution statements, and [Compton–Simon abstract](https://journals.aps.org/pr/abstract/10.1103/PhysRev.26.289), confirming the projected-angle description and 38/850/18/20-degree numbers. These abstracts do not independently expose the full apparatus likelihood or raw experimental records. I did not collate the entire BKS/Slater/experimental/Solvay corpus or certify all biographical material.

**Final bounded mathematical verdict:** accepted complete mathematical manuscript through §7.8, all 60 numbered equations, eight solutions, computed values and both scientific figures, after the actual saved repair. Reviewed whole-file SHA256: `2a50ed9793f18cb20499fd80a1f3521ca69a8ea75ecc8c54b211f9d9561d176d`. No unresolved material mathematical defect was found within that identified content. This supersedes the earlier slice-only boundary for the content actually reviewed here, while preserving its source/model caveats. It is not exhaustive historical-corpus/life-story/image-rights/browser/print certification, formal verification, absolute-correctness guarantee or book completion.
