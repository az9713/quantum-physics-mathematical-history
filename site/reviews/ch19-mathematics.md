# C19 independent mathematical review

Date: 2026-12-09. Reviewer: review_ch19_math, requested gpt-6.1-sol in orchestration; runtime model identity is not independently observable here. Scope: every section of `book/chapters/ch19.html`, equations (19.1)–(19.27), all seven worked solutions, both scientific figures, the chapter result/notation/figure/remaining-obligation ledgers, and selected controlling original pages.

Frozen manuscript SHA256: `01f295eecd1a1020b786df7a1a715463866972a5390cb8f930537dbf149f263b`, independently checked at the beginning and end. No author manuscript or shared ledger was edited. The report and uniquely prefixed reviewer artifacts are the only additions.

## Verdict

**Bounded mathematical pass for the actual frozen chapter.** No unresolved material mathematical error was found in the stated finite spin theory, sufficient Pauli-operator realization, displayed measurement models, antisymmetric tensor construction, classical core calculation, or seven solutions. This is an independent derivation and finite numerical/figure inspection, not formal verification. It does not accept the full Pauli/Landé/Thomas corpus or establish book-wide completeness. Separate historical review and integration are still required.

The scope boundaries are substantive: Thomas boost composition and the 1927 dynamics, full Landé II term analysis, complex-atom tables, off-diagonal general vector-intensity theory, the full original anomalous-Zeeman chain, and a relativistic spin–statistics theorem remain open or separately assigned in `ch19-obligations.json`. This review does not silently close any of them. The chapter makes those limits explicit, so they do not invalidate its narrower mathematical statements.

## Analytic review by result

### R01–R03: two-state algebra and rotations

I independently multiplied the Pauli matrices, formed their anticommutator and commutator, and checked the signs against sigma_y=(0,-i;i,0). The pure Bloch components give |r|²=(|a|²+|b|²)²; the mixed-state eigenvalues (1±|r|)/2 follow from the same square identity. The projector probabilities and their units are correct.

For U=aI−ib·sigma, direct expansion gives (a²−b²)v+2b(b·v)+2a b×v. The plus cross-product sign agrees with the active rotation and the manuscript's U-dagger sigma_i U=R_ij sigma_j. Orthonormal columns and determinant one give the asserted real sphere parameters. Trace preservation proves orthogonality, connectedness fixes the determinant, the invariant-axis argument gives surjectivity, and commuting with sigma_z and sigma_x fixes the kernel. Near identity, tr R=4a²−1 and R_32−R_23=4ab_x give exactly the stated inverse. Restricting to tr R near 3 keeps a positive and bounded away from zero; the positive and negative lifts are disjoint. Left translations give local inverse branches at every point. The cover proof is therefore genuinely local, rather than only counting two inverse images.

The 2pi common sign, 4pi return, and coherent-reference qualification are correct. Spatial pullbacks have unit Jacobian. The manuscript correctly avoids asserting that every rotation preserves D(L_z).

### R04: complete orbital times spin decomposition

In units hbar=1, L·sigma has diagonal entries M−1/2 and −M−1/2, with off-diagonal sqrt((ell+1/2)²−M²). The two coefficient columns diagonalize this matrix with eigenvalues ell and −ell−1. Their orthogonality plus endpoint counts supplies completeness, including ell=0. Adding ell(ell+1)+3/4 gives both J² eigenvalues.

I also checked the actual ladder phases, not just their squared norms. Put u=ell+M+1/2, v=ell−M+1/2. Raising a_M has coefficient sqrt(uv); raising b_M has coefficients 1 and sqrt((v−1)(u+1)). The upper a coefficient is B(u+1), and the lower a coefficient is −A(v−1), so both asserted multiplet raising coefficients are positive in the displayed convention. The endpoint instructions avoid nonexistent product vectors.

The current C15 three-dimensional Fourier bridge and finite spherical-harmonic construction were read directly. The former now supplies maximal H² self-adjoint domain and compact smooth core through multiplier identification, cutoffs and smoothing. The latter supplies the finite orbital blocks and positive ladder convention. I also read its domain correction and the earlier mathematical review. C19 does not rely on the previously rejected global D(L_z) invariance or general off-diagonal vector proof.

### R05–R07: magnetic dynamics, domain and current

Minimal coupling gives [pi_i,pi_j]=iq hbar epsilon_ijk B_k; contraction of the ordered matrix products gives (sigma·pi)²=pi²−q hbar sigma·B. Thus g=2 follows from the additional factorization postulate. It does not follow from two-dimensionality alone. Electron signs and SI dimensions agree.

For static C¹ bounded A with bounded first derivatives and bounded real scalar potential, the perturbation of T has first-order bound a||grad f||+C||f||. Plancherel gives ||grad f||²≤||f||||Delta f||, hence arbitrarily small T-relative bound. Symmetry on the compact smooth core extends in H². Both graph inequalities imply closedness and the inherited core. For sufficiently large positive y, the two free resolvents satisfy the stated bounds, and the Neumann inverses make H±iy onto. The final adjoint argument uses ker(H*−iy)=ran(H+iy)-perp with the correct sign. This is enough to prove the declared self-adjoint realization. Uniform B is explicitly excluded from this bounded-potential theorem; the finite compressed uniform-field calculation does not misuse it.

Density differentiation cancels Hermitian local potentials; the kinetic cross terms have the required +(q/m) div(A rho) sign. The convective current, curl improvement, and gauge phase e^(iq chi/hbar) agree. Varying −gq hbar integral(s·curl A)/(4m) indeed gives charge current q times the improved probability-current convention. The g=2 factorization calculation gives the same curl coefficient. Continuity by itself leaves that coefficient undetermined, as the chapter says. Local smooth covariance is distinguished from Sobolev-domain preservation. The precession spinor has r=(cos omega t,−sin omega t,0), with the correct electron charge reversal.

The free-dispersion Taylor remainder is positive and bounded by p^6/(16m^5c^4). The relative kinetic error epsilon²/4 follows by comparing x²/8 with x/2 on momentum support x≤epsilon². This is correctly confined to the free comparison.

### R08–R11: projection, weak fields and strengths

The vector double commutator is +2hbar²T_z. Its diagonal recurrence has the correct two signs. Starting at m=j determines each next entry because the lower ladder coefficient is nonzero, and t_m proportional to m satisfies the recurrence. The transverse components then follow from the commutators; j=0 is treated separately. Compression of S to one irreducible copy therefore gives the stated Landé coefficient. The proof does not purport to classify off-diagonal vectors or arbitrary mixed configurations.

The finite Hamiltonian has center E0−a/4+bM and traceless diagonal aM+db. Its discriminant, zero-field energies, derivatives and weak-field bound all agree. In particular f''=d²a²C²/f³, f≥D−|db|, and |db|≤D/2 give f''≤8d²/D. The extra factor one half in the energy and Taylor's remainder give 2d²b²/D. The discarded branch at the endpoint is necessary and is explicitly discarded.

The spherical dipole integral has phase (−1)^k delta(k,−m)/sqrt(3). It gives all ten tabulated sticks with the shown frequencies gi Mi−2Mf and strengths. A fixed upper state sums to one; the two multiplet totals are two and four. Shared radial functions and dipole identity on spin are stated hypotheses. The transverse projection formula, coherent versus incoherent sums, and population/radiation qualifications prevent promoting these squared amplitudes into universal observed brightnesses. Landé's original p240 equation (14) was viewed: its circular and axial effective-amplitude model is correctly distinguished from this normalized quantum calculation.

### R12–R13: inverse measurement and the published table

The weighted normal equations, rank condition, linear covariance propagation, wavelength-position cross covariance, reciprocal-difference signs and exact scalar remainder all check. The first-moment centroid requires the stated zero response moment; the absorbing-layer exponential solves the displayed transfer equation. The discussion does not infer atomic g factors from reversal or molecular band edges.

I read the Bose–Mukherjee reprint image at PDF p147 directly and independently transcribed its five pairs. Exact rational recomputation produces 2.531915172343..., 2.534844283846..., 2.654041188666..., 2.836841862577..., 2.660701607031... cm^-1. The displayed interval endpoints are conservative outward decimal bounds. For the 2056 feature, the exact minimum is 2.600438373675... and maximum 3.073245351579... under independent wavelength rounding by 0.005 angstrom. The printed separation rounded to 0.01 permits [2.595,2.605], with a nonempty intersection. The solution's compatibility statement is correct and does not establish actual measurement accuracy or a historical cause.

The visible-accuracy statement was checked at higher resolution because OCR renders the raised decimal point badly. It reads .1 angstrom, so the manuscript's 0.1 angstrom is correct. The reviewer crop is `ch19-review-bose-accuracy.png`. The four stars, hazy-line standards qualification, tentative attribution, all ten band edges and five fine-structure marks match the directly viewed pages. The measured covariance and true unresolved carrier remain unknown.

### R14–R16: antisymmetry, Gram normalization and capacity

The inverse permutation convention gives P_sigma P_tau=P_(sigma tau). Finite reindexing proves self-adjointness, idempotence and the range condition; duplicate-factor cancellation and multilinearity prove dependence gives zero. Expanding N!<F,A_N F> gives det G in the declared inner-product convention. The coordinate determinant and sqrt(N!) normalization agree. The singlet/triplet ladder argument, finite-region qualification on coincident positions, exchange-density cross term, and sector-preserving observable argument are sound.

Increasing index wedges form an orthonormal basis of the finite antisymmetric sector. Thus its dimension is binomial(d,N) and zero above d. The Coulomb shell telescoping count gives 2n², with the stated restriction that filling order and interacting atomic energies require dynamics. Changing one-particle basis cannot create a duplicate occupied mode. None of this is a nonrelativistic proof of spin–statistics; the chapter explicitly calls electron antisymmetry a postulate.

### R17: original relativistic magnetic-core calculation

For a smooth noncollisional orbit under the stated bounded virial and averaging assumptions, d(r·p)/dt=p·v−kappa/r. The time boundary term tends to zero. Subtracting the averaged potential from mc²<gamma> leaves mc²<gamma(1−v²/c²)>=mc²<1/gamma>. This proves y=E/(mc²)=1+W/(mc²). The orbital magnetic moment is −e y L/(2m), with conserved L pulled outside the average. C07 Proposition 7.5 was directly checked: its positive-root action formula gives (19.27), and the circular n=k=1 reduction is sqrt(1−zeta²).

Original German p377 equation (14), p378 (15)–(15a), p379 numerical values, and p382 (20)–(23b) were viewed. They support precisely the manuscript's y, 2y versus 1+y alternatives and affine projection form. At alpha_model=1/137, effective charges 55,79,80 give 0.915876621393..., 0.816996705380..., 0.811795664542.... The original Ba literal is genuinely 0.924; Hg/Tl literals are 0.817/0.812. No cause is inferred. Original p383 states about one-percent agreement with the unmodified factors and attributes the measurement/accuracy evidence; the chapter does not treat this as a new raw-data statistical analysis.

## Solutions

All seven solutions were checked against their actual questions. The analyzer probabilities, d-state coefficients and spin means, radial curl direction (y/r,−x/r,0), wedge near-duplicate normalization, common-error residual, exact ell=1 field eigenvalues and strong positive-field limits, and three-number rounding intersection agree. The field solution's constant lower asymptote E0−a/2 and upper asymptote E0+b follow by expanding the same exact square root. No required core proof is deferred to these exercises.

## Executed independent numerical and figure checks

Run `python book/reviews/ch19-review-independent.py`; actual output is `ch19-review-results.json`. Python 3.13.5, NumPy 2.2.6, deterministic seed 190019. No author computation module or author result data was imported. Dimensionless matrix tests set hbar=1; finite-field tests set a=1. Spectroscopic calculations use exact Fraction arithmetic and angstrom-to-cm reciprocal factor 10^8.

- 100 independent normalized real quaternion parameters: conjugation residual at most 2.22e-16; positive-a inverse branches checked away from their singular chart boundary.
- All 338 coupled states through ell=12: complete orthonormal basis, K eigenvectors and actual J-plus phase coefficients, residual at most 2.67e-15.
- Ten sticks derived independently from the product coefficients. Inverse-mapped SVG coordinates agree within 2.23e-16 data units. These checks inspect actual SVG element coordinates.
- Both rotation SVG polylines: all 1602 vertices compared with independently evaluated cos(theta/2) and cos(theta), maximum vertical discrepancy 4.97e-7 SVG pixels.
- Five rational reciprocal differences and rounding intersections; original core numbers; full d=3,N=3 antisymmetrizer and random Gram norm identity (residual 5.94e-15).
- Direct finite Hamiltonian diagonalization through ell=11, all common M, d=-2,-0.1,1,3, 31 fields per block in the bounded interval. No remainder-bound violation; maximum nontrivial error/bound ratio about 0.125.

The numerical sample supports the written analytic arguments; it is not a universal proof of them. The checker records the manuscript hash it actually tests.

## Visual/source read limits and disposition

I actually viewed both final full scientific figure renders (`ch19-svg-ch19-rotation.svg.png`, `ch19-svg-ch19-zeeman.svg.png`) and representative mobile left/right crops. Labels, axes, colors, relative heights, zero centers and the locally scrolling mobile presentation agree with the equations. I inspected the SVG coordinates independently as described above. This does not rerun the author's full browser/print/link suite or certify every browser. No figure is treated as experimental data.

Actually viewed source images: Pauli 1925 Zeeman pp377,378,379,382,383; Pauli 1925 exclusion pp776–777; Pauli 1927 pp608,614,618,623; Landé I p240; Uhlenbeck–Goudsmit 1925 p954 and 1926 p265; Thomas 1926 p514; Bose collection PDF pp146,147,150. The Bose accuracy crop was rendered directly from the archived PDF at 4x. This is a targeted technical-page inspection. It is not a statement that every source page, the entire original journal issue, the plates as experimental data, or a complete publication trail was independently audited by this reviewer.

No mathematical manuscript repair is requested for this frozen scope. Preserve all remaining-corpus obligations and empirical limitations when integrating the independent history review. Any substantive later revision requires review of the affected arguments and a new hash, rather than carrying this verdict forward automatically.
