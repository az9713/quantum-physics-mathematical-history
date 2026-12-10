# C10 independent mathematical and scientific-figure review

Date: 2026-12-09. Reviewer: **gpt-6.1-sol**, explicitly a different model from the author. Scope: actual `book/chapters/ch10.html`, all 44 numbered equations, all seven complete solutions, all five scientific figures, actual numerical data and source passages relevant to the chapter's arguments. Read-only apart from this report and the unique independent checker in this directory.

**Verdict: bounded mathematical acceptance of the inspected manuscript after the local normalization clarification. No remaining blocking mathematical defect found.** Accepted HTML SHA-256: `3b9cd53a02f305b83afdcb7b65f3fa95ead730b23c31847895a161ec8615d751`. The acceptance covers the stated model, proofs and computed figures. It does not mean every scientific argument in these original publications, every contribution of Bose/Einstein, their biographies, image rights or the whole book has been completed or certified.

## Located finding and actual recheck

After equation 10.44, factorization and normalizability prove an exponential with negative slope, but do not by themselves fix that slope to −1 in an already specified thermodynamic temperature convention. I requested an explicit additional normalization. The actual saved repair now supplies two permissible inputs: the previously derived classical entropy `s_cl=f−f ln f`, or the classical equation-of-state calibration. It explicitly computes `E/N=−3/(2c₁β)` and `P=−nk_BT/c₁`, so requiring `P=nk_BT` gives `c₁=−1`. Those relations are correct. The repaired passage accurately retains the logical boundary between factorization and calibration.

A separate **coverage finding**, rather than an erroneous equation: the first gas paper's final p. 267 raises the mixing/near-identical-species entropy paradox. The second paper, p. 10, returns to it with a de Broglie interference argument and additive entropy for distinct molecular masses. The inspected chapter does not reconstruct that specific original argument or its limits. I notified the author/root to record or address it as a distinct remaining obligation. The current mathematical pass cannot certify all arguments of the original papers exhausted. Likewise, a short source-aware discussion of transport or the historical electron proposal is not a complete modern calculation of those programs.

## Independent checks and actual visual evidence

Executed `book/reviews/ch10_math_check.py`, which imports neither author calculation script. The final run passed **1,903 assertions**:

- Weak-composition and histogram enumeration independently checks the finite counts and labeled weights across 63 small integer cases, with histogram multiplicities checked individually. Exact rational partition coefficients verify the canonical recurrence and conditioning identity through N=11.
- Symbolic differentiation verifies all displayed geometric cumulants and the centered fourth-moment relation. Independent small-integer factorial and critical-shell checks supplement the analytic proofs.
- The **entire saved bulk curve** is reconstructed by direct Bose-integral quadrature after a square-root substitution, rather than the author's polylogarithm evaluation. The largest difference in the four plotted thermodynamic quantities is `3.1086244689504383e-15`. The fugacity constraints also pass separately.
- All **110 dilute points** are recomputed by an explicit power series with a controlled tail; the largest pressure-ratio difference is `2.220446049250313e-16`. Inversion, pressure and entropy inequalities pass across these points.
- All **54 finite-box number equations** are checked using independent one-dimensional squared-integer histogram convolutions and a larger cube, instead of the author's three-dimensional enumeration. The largest relative number residual is `1.2732925824820995e-15`. Ground fractions, cutoff tail bounds and their domains agree.
- A separate 60-digit finite-mode implicit-density calculation agrees with the covariance heat-capacity formula to about `1.56e-61` in the selected dimensionless example. This supports the finite response identity; it is not used as proof of a thermodynamic limit.
- The illustrative SI calculation gives `T_c=3.9833093907942820626638134284654495885…e-7 K`, consistent with the printed rounding.
- **1,143 actual SVG curve vertices** were checked against the numerical/analytic curves, including vertices retained after SVG simplification. The largest residual is `9.652265475779132e-7` SVG points. I separately checked the actual counting-bar widths and the rigorous pressure-envelope polygon, including its SVG coordinate translation.

I actually viewed all five saved desktop browser figure/caption images. Counts, plotted models, axes, legends, critical limits, pressure envelope and fluctuation enhancement agree with the mathematical quantities. No visible clipping or contradictory visual convention was found in those inspected views. Those screenshots were produced by the author; I did not capture a separate browser session or independently rerun all mobile, print or MathJax checks. The author validation records are evidence of the author's run, not an independent rendering run by this reviewer.

## Mathematical reconstruction by location

### §§10.2–10.3: exact counting, entropy and original histogram variation

Equations 10.1–10.2 are exact bijections with the correct N=0/G=1 endpoints. The chapter correctly distinguishes equal weights on occupation arrangements from the multinomial weights induced by independently labeled particles. The stars-and-bars count and Bose histogram multinomial are exactly related by regrouping, not competing factorial formulas.

The elementary factorial inequalities yield the conservative equation 10.3 remainder on its stated positive-N domain. The compact positive-occupation-ratio limit and the distinction from an exact one-mode fixed-N entropy are accurate. Concavity, thermodynamic multiplier dimensions and the tangent-line global maximum proof are correct, with existence of an interior stationary point appropriately conditional. The fixed-R histogram limit, integer approximation and subsequent geometric-tail limit avoid asserting a uniform Stirling approximation for an unrestricted growing number of histogram bins. Bose's energy-valued β and the chapter's inverse-energy β are explicitly distinguished.

### §10.4: finite sums, countable products and canonical partition functions

The geometric polynomial, tails, normalized moments and variance in equations 10.6–10.8 are correct. Unlimited occupancy requires μ below the minimum specified mode energy. The radiation exception retains positive-frequency energies and no artificial zero-energy oscillator.

The heat-sum bound in equation 10.9 makes the infinite product finite at subunit fugacity. The countable finite-support probability construction is valid: nested configuration sets have increasing positive weight sums, and their limit normalizes the stated marginals. It does not quietly assume an unprovided infinite-product probability theorem. Heat sums at half the compact temperature bound control all required polynomial energy moments and derivative tails. The energy derivative is correctly taken at fixed fugacity, not fixed μ.

The canonical recurrence is an exact coefficient identity. Its passage to infinitely many modes follows from positive partial sums and the labeled-particle upper bound. The positive-temperature analyticity argument uses an absolute Taylor majorant at fixed finite N; it establishes the claimed absence of a finite-volume singularity without presuming a thermodynamic theorem.

### §§10.5–10.7: state measure, uniform Riemann limit and Bose functions

Photon shell factors, two polarizations, the frequency Jacobian and Planck density have the correct factors and units. Their physical momentum/cell/polarization premises are declared. The periodic massive-gas spectrum has the correct grid spacing h/L, unique zero mode and nonrelativistic energy reference.

The critical state-sum proof is valid. The Gaussian cube comparison controls tails uniformly in sufficiently fine meshes. In the small ball, `F_z(p)≤1/(ap²)` and the max-norm shell count `24j²+2≤26j²` produce precisely equation 10.17. A Euclidean ball is safely bounded by the corresponding max-norm shells, and the Rδ<1 endpoint is explicitly empty. The continuum small-ball bound is integrable in three dimensions. Uniform convergence on each fixed annulus plus those two bounds proves equation 10.18 for arbitrary sequences z_L→1, not only fixed fugacity. The ground mode is excluded consistently.

The Bose series tails, derivative identity, gamma-integral conversion and endpoint criterion are correct. The proof controls the integral of the geometric remainder at z<1 and uses separate endpoint bounds at z=1. Gaussian integration gives the thermal wavelength normalization and `n_c=λ_T⁻³ζ(3/2)`. The dimension threshold is correctly limited to the homogeneous quadratic-dispersion model.

### §10.8: grand means and strict-condensed canonical concentration

The fixed-density bracket proof gives the unique normal fugacity and the z_L→1 alternative, including equality at the density threshold. Subtracting the uniform excited density limit yields the macroscopic ground mean; the asymptotic chemical-potential scale follows from the exact ground occupation and logarithm inequality.

The canonical construction is exact: each excited list with M≤N has one compatible ground occupation and unchanged Boltzmann weight. Equation 10.24 is therefore a genuine conditional-measure identity. Removing the ground mode makes the z=1 product well-defined at each finite L. The `Σ|n|⁻⁴≤52` bound yields `Var M=O(V)+O(L⁴)`, sufficient for concentration on the V scale. When n>n_c, the conditioning event has probability tending to one, so canonical condensate-density concentration follows without invoking general ensemble equivalence. No sharp critical-window or fluctuation-constant assertion follows, and none is claimed.

The explicit Gaussian cutoff bound for the finite-box plots is conservative and correct: apply the one-dimensional tail bound, the full one-dimensional heat-sum bound and a union bound over the three omitted coordinates. Its comparison with expanded cutoffs is independent of the continuum condensation proof.

### §§10.9–10.11: thermodynamics, dilute bounds and finite-response limits

Energy Gaussian moments, pressure `2E/(3V)`, the grand entropy identity and chemical-potential term are correct. The finite-volume canonical pressure identity uses the same spectral scaling. In the strict condensed regime, the ground entropy is only logarithmic. The conditioning argument for canonical mean energy uses a bounded second moment of E/V, correctly controlling the discarded contribution.

Both bulk heat-capacity formulas, the implicit density derivative and their continuous meeting are correct. The text then independently checks their response interpretation rather than relying solely on derivatives of limiting functions. Finite-volume covariance differentiation gives equation 10.39 with the correct Schur-complement sign. In the normal regime, compact subunit-fugacity Gaussian bounds justify the covariance state-sum limits. In the strict condensed regime, C has a ground contribution of order V², B=O(V) follows from the same integrable critical bound as the number density, and A/V has a regular integrand limit. Thus `B²/(CV)→0` as required.

The canonical heat-capacity proof has the needed extra control. For the excited z=1 reference ensemble, the fourth energy cumulant integrand has finite zero-momentum limit `6(k_BT)⁴` and exponential tails. Hence κ₄=O(V), and the fourth centered moment is `3A_L²+κ₄=O(V²)`. Cauchy–Schwarz bounds the discarded centered second moment by `O(V)√q_L`; the conditional mean shift squared divided by V also vanishes. This proves conditional variance density convergence and the canonical heat-capacity limit at each fixed strictly condensed temperature. It does not supply the critical canonical limit, and the manuscript says so.

All constants and directions in equations 10.33–10.36 check: the inversion remainder, pressure-envelope coefficient `1/8+1/(3√3)`, and entropy error follow from positive series coefficients and their explicitly bounded tails on 0<η<1. The exact grand group fluctuation has the correct two terms. Its relation to Einstein's entropy-curvature Gaussian approximation is explained without presenting the latter as an exact probability law. Grand ground fluctuations are correctly distinguished from canonical fixed-total-number concentration.

### §10.12 and all seven solutions

The moving-wall calculation is correctly scoped as a reversible slow-wall limit. Invariant cell measure, the local entropy ansatz and independent-group invariance are distinct premises; total entropy invariance of one distribution alone is not substituted for the pointwise argument. Strictly concave Bose and classical entropy densities provide explicit nonuniqueness examples. Dimensional restrictions specify the absence of further scales. The stationary external-potential argument is valid locally for the declared differentiable isotropic ansatz and does not exclude general collisionless distributions with additional integrals of motion.

The density-shape functional equation implies a log-affine function on the connected accessible domain. The repaired normalization paragraph now handles its free slope accurately. All seven complete solutions—finite exchange term, geometric zero-mode example, illustrative scale, guaranteed versus actual dilute error, general-dispersion infrared threshold and sphere factor, number-susceptibility divergence, and entropy-law nonuniqueness—are correct with their stated boundaries. No required core proof is assigned to the reader.

## Original-source and science-editor scope

I actually inspected **all four original Bose page images (178–181), all seven images of Einstein's first gas paper (261–267), all twelve of the second (3–14), and all eight of the third (18–25)**. These are the local research images of the source PDFs identified in the ledger; PDF text was used selectively where available. This inspection covers the printed technical formulas and source/result mappings relevant here. It is not an independent archival transcription, translation edition, issue-colophon audit or verification of every biographical/correspondence claim.

Bose's histogram variation, polarization factor and energy-scale β agree with the chapter's conversion. Einstein's first pressure/energy relation and series, the second paper's exact count, saturation, criticism, fluctuation equations, de Broglie connection and Grommer credit are present in the inspected originals. The third paper explicitly assumes entropy additivity by energy groups, uses adiabatic/external-field restrictions and ends with distinct Maxwell and Bose functions; the chapter's conditional reconstruction respects that structure. Modern uniform limits, countable probability construction, explicit errors and canonical fourth-moment proof are additions, correctly not attributed to the original papers.

Under the science-editor five-part standard, the chapter states precise claims, defines the statistical measures and parameters, supplies the mechanisms and proofs, retains domains and limits, and gives independent numerical/visual/source evidence. The remaining coverage finding above must remain visible in the corpus ledger. Separate biography, source-rights and historical review continue to govern their own claims. Cross-model review reduces correlated errors; it cannot guarantee absolute correctness, formalize every theorem or certify unseen book content.
