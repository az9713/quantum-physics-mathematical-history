# C67-S01 proof ledger

Bounded independent mathematics PASS at exact manuscript SHA-256 099ef23a818e119e4ef15a758b8ac511700bcc553b9259f03a04990e50456f25; see reviews/ch67-s01-mathematics.md. Named mathematical inputs and scope limits below remain explicit.

| ID | Claim | Proof route in supplement | Hypotheses and boundary |
|---|---|---|---|
| S01-P1 | The second Chern integral is an integer in the stated SU(3) fundamental-trace convention. | §67.S01.2 derives d CS = tr(F²), expands the full gauge-transformation formula including mixed exact terms, and reduces the integral to the transition-map Cartan 3-form. §67.S01.3 fixes the SU(2) period and proves the inclusion induces an isomorphism on π3 using explicit relative lifts through SU(3)→S5. | Smooth SU(3) bundle on S4, or finite-action/pure-gauge boundary compactification. Uses the integer-period consequence of the degree/fundamental-cycle theorem, relative smooth approximation with smooth boundary data/collar fixed, and Sard's theorem; no degree-classification theorem is needed. No singular patches are treated as global potentials. |
| S01-P2 | The normalized Cartan 3-form has unit period on the standard identity map S3→SU(2). | §67.S01.3 calculates the Pauli trace, coframe scale, and Vol(S3)=2π² from the four-dimensional Gaussian integral. | Orientation sign is fixed by the chosen equator convention; integrality is orientation-independent. |
| S01-P3 | π3(SU(2))→π3(SU(3)) is an isomorphism. | §67.S01.3 proves surjectivity and injectivity separately, using Sard's theorem on the smooth projected maps of S3 and D4, a relative smooth collar extension, and an explicit path-lifting ODE for the bundle projection. | Local smooth sections, relative smoothing after a boundary collar is made smooth, and Sard's theorem are stated inputs; path lifting itself is constructed and the base homotopies are explicitly fixed on the relevant boundary. |
| S01-P4 | Flat Laplace-type heat-kernel transport recursion. | §67.S01.4 differentiates the Gaussian ansatz, identifies u0 as straight-segment parallel transport, and integrates the scalar transport ODE to obtain the recursion. | Smooth coefficients. Parametrix existence is a local elliptic-analysis input; the displayed recursion is derived. |
| S01-P5 | Coefficients E²/2, D²E/6, and ΩμνΩμν/12. | §67.S01.5 derives each coefficient on an independent background; dimension, covariance, reflection symmetry, and endomorphism index structure exhaust the local invariants at this order. | Flat space, no boundary. An actual global semigroup additionally requires a semibounded self-adjoint realization and suitable coefficient bounds. Boundary terms and singular backgrounds are excluded. |
| S01-P6 | The stated Euclidean regulated Dirac trace yields +g_s²F F-tilde/(32π²). | §67.S01.6 tracks γ5=−γ1γ2γ3γ4, the negative four-gamma trace, the −ig_s/2 in E, and tr(TaTb)=δab/2. | Gauge-covariant regulator, stated Euclidean orientation, appropriate self-adjoint Dirac realization, and no boundary-index term. This is a local one-loop Jacobian coefficient; no all-orders or nonperturbative theorem is claimed. |

## Executed checks

The exact script ch67-s01-check.py uses SymPy rational/symbolic arithmetic to check the three transport factors, SU(3) tangent right inverse, gamma/color rational factors, and normalized SU(2) period. Its machine-readable output is ch67-s01-computation.json. These checks support the written derivation; they do not replace it.

## Remaining mathematical inputs

- Degree theorem for maps S3→S3, including the fundamental-cycle interpretation.
- Relative smooth approximation for continuous maps of compact smooth manifolds when the prescribed boundary data are already smooth; a collar is prepared explicitly before fixing the boundary data.
- Sard's theorem.
- Existence of the local elliptic heat-kernel parametrix for smooth Laplace-type operators; for a global heat semigroup, semibounded self-adjoint realization and global analytic bounds.
- Standard compactness and local-existence/parameter-dependence facts for the finite-dimensional ODE lift.

No Schur, Chern–Weil integrality, or homotopy lifting theorem is silently used in place of the displayed reductions.
