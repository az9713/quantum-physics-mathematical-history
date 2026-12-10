# C26 repair mapping and revised freeze

Initial reviewed hash: 56726bb553a04125e24f58b5e3cf887c4f3ad0d0f1d9daeabab1b4907a007678.

Repaired HTML hash: 5a46c81bf7662dfd37beac7ba1bde5a1cccacdc3b57f617b64b6d37f79fdb9e2.

Controlling report: book/reviews/ch26-mathematics.md. Full report read. Follow-up source and mathematical findings were coordinated directly with reviewer review_ch26_math. No review files were edited. This log records author repairs, not independent recheck acceptance.

| Finding at initial hash | Repair in current HTML | Author verification |
|---|---|---|
| L40 local frame described as global unitary | Coupled-equations proof limits the map to its patch; global transport requires a global frame or compatible patch domains. | Static proof and link checks. |
| L44–49 pointwise eigenvalue selection insufficient | Lemma requires a continuous branch or fixed ordered index on each connected component; Rayleigh-quotient proof gives ordered eigenvalue continuity. Constant diagonal counterexample explains why selection matters. | Proof reconstructed; contour rank tied to selected continuous branch. |
| L131 stationarity called extremum | Explicit stationary-point wording and cubic counterexample; positive Hessian supplies the minimum condition later. | Direct derivative and sign check. |
| L143–165 arbitrary degenerate kernel treated as one product | Eq26.16 contains the full harmonic eigenspace sum. Scalar eq26.17–18 explicitly require a simple vibrational level. New degenerate-solvability proposition derives third-block selection, complete kernel freedom, complement inverse and full fourth effective matrix, including a zero-third-block case. | Two finite examples: zero third block and a nonzero third block with a two-dimensional selected third eigenspace. All coefficient residuals below1.3e-16. |
| Domain/spectrum of placement differential matrices hidden | Explicit common-domain preservation and self-adjoint realization hypotheses. Only compressed B3,C4 become finite with finite placement; harmonic operators remain infinite. Inverses are restrictions extended by zero. | Reviewer follow-up wording incorporated before freeze. |
| L181 radial origin boundary implied by derivation | Dirichlet origin condition specified as a model choice; normalized nonzero-trace counterexample and continuous H1 trace bound supplied. | Trace inequality derived from fundamental theorem, Cauchy–Schwarz and averaging. |
| L222 quartic shift universally positive | Shift sign now depends explicitly on b. | Existing analytic coefficient and symbolic check unchanged. |
| L245 unbounded angular generator lacks domain | Finite Hermitian matrix or self-adjoint generator with initial state in D(J²). Strong first/second derivatives justified by spectral dominated convergence. | Domain argument read against C14 calculus. |
| L263 bounded reduced dipole used to justify Fubini | Full dipole multiplication-operator domain or weighted electronic absolute-moment condition stated and proved sufficient. Reduced bounded element distinguished from full operator/form integral. | Explicit normalized zero-reduced-element example has electronic absolute moment sqrt2 R²/pi and divergent full absolute integral. Finite truncations numerically checked. |
| L272 signed displacement majorant and complex Gaussian shift | Majorant uses absolute displacement. Gaussian identity first proved for real parameter, then extended to entire functions with a uniform integrable majorant. | 36 signed-displacement overlap comparisons, maximum absolute error3.34e-16. |
| L418 matrix loop described as gauge invariant | Matrix transporter ODE constructed by convergent iterated integrals; gauge differentiation gives conjugation. Only conjugacy class, eigenvalues and trace invariant; scalar factor invariant. | Non-Abelian transporter residual below8e-16; trace preserved while entries change. |
| L364 visible literal backslash-n | Replaced by a real paragraph newline. | Literal sequence absent; rendered DOM checked. |
| Original grouped signs (54b),(55),(63),(66) conflict | New source-signs note preserves literal minus/plus discrepancies and derives positive restoring sign from recurrence35 and identity44. Expanded notation in69 distinguished from original shorthand68. | Whole original pages470/472 and enlarged b466,b470,c470,c472,c473 viewed. |
| Original (86) missing visible energy subtraction; frequency prefactor conflict | Recomputed frequency is based on87 and following oscillator equation, cross-checked against45/109. Missing subtraction in86 recorded separately. Printed1/(4pi) versus consistent1/(2pi) retained as a literal discrepancy. | Independent technical reviewer confirmed conventions from actual images; no cause, erratum or novelty inferred. Historical gate remains separate. |
| Original (99) prints κ², inconsistent with its second equality | New source-kappa-power note derives κ⁴ from J in95 and checks98/106; literalκ² preserved. | Actual p481 and enlarged k,c481 viewed. |
| Original (97) separation treated too generally | Exact scalar/electronic-sector assumption stated; inserting Yjm and projecting proves separation in that model. Orientation-dependent clamped Coulomb Hamiltonians require angular couplings instead. | Actual97/98 and92 compared. |
| Original p480 classical averages abbreviated | Explicit sine/cosine averages and both squared-component averages reconstructed; classical symbols separated from derivative coefficients and quantum substitution remains heuristic. Axial opposite-angular-momentum degeneracy omission identified. | Actual p480 and p476 context inspected. |
| Wide printed formulas clipped | Equations26.21,26.27,26.28 split into readable multi-line displays; print-only inline math overhang kept visible. | A4-width check reports no overflowing display; six solution open/closed states restore exactly. |

## Executed checks

- code/ch26_repair_checks.py → research/ch26-repair-checks.json.
- code/ch26_check.py → research/ch26-validation.json: exact repaired hash,1053 rendered math containers,56 unique IDs,38 consecutive numbered equations,60 local links, no math/page errors or document overflow at1440/390, no A4 display-equation overflow.
- code/ch26_validate_figures.py → research/ch26-scientific-svg-checks.json: unchanged four figures retain their quantitative vertex checks.
- research/ch26-repair-checkers.json records all12 legacy checkers, each exit0, and their actual scope limits.
- New print output has31pages; selected repaired proof, dipole, source and solution pages visually inspected. Final print image inspection is recorded in the handoff.

## Recheck

The exact revised hash was sent to review_ch26_math for actual new-text recheck. Do not change the manuscript during that recheck. Separate historical/source review and unresolved precursor-corpus obligations are not certified by this repair.


## Independent repaired-hash recheck received

Reviewer review_ch26_math reports a bounded mathematical pass on exact HTML hash5a46c81bf7662dfd37beac7ba1bde5a1cccacdc3b57f617b64b6d37f79fdb9e2. The final report at book/reviews/ch26-mathematics.md and independent evidence book/research/ch26-review-5a46c81b.json were read. The reviewer checked the actual new text, complementary-domain restrictions, full degenerate equations, dipole integrability, holonomy, source qualifications and original figures; the final independent run exited zero with matching hash before and after. All initial repair findings are resolved within that scope. Separate historical acceptance, original-publication completeness, biography and an unrestricted Coulomb approximation are not certified. HTML remains unchanged after this pass.
