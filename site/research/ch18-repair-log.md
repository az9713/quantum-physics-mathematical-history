# C18 repairs after independent mathematical review

Reviewed initial HTML SHA256: `a5ca178c6d0de2ce729b3fa257f5fb92050981f9da672ad20aef4f8b1d375a53`.

Read the complete actual report `book/reviews/ch18-mathematics.md` and the reviewer's follow-up messages. The initial verdict was revision required. The reviewer subsequently actually rechecked the saved repaired freeze `ca8906a775d787583c4d17a9436d358108a65bba8b0a75465747702bda5bd699` and recorded a bounded mathematical pass for R01–R12, the five solutions and both figures. These remain author repairs assessed by a separately recorded independent recheck, not self-acceptance. Historical acceptance and source access remain separate.

| Finding | Repaired argument | Location |
|---|---|---|
| Conditional state cannot follow from marginal position density | Concrete product-space isometry/density proof; finite-tensor joint arbitrary-particle-projection identity; bounded quadratic-form norm continuity; calibrated vector field v_m; all conditional projection probabilities yield its normalized ray almost everywhere where0<p<infinity | §18.7, `#measurement`, `#conditional-projection-proof` |
| Output wave was called product | Explicitly identified as generally entangled | §18.7 `#readout-law` |
| Core commutator does not establish strong commutation | Separate-factor bounded spectral projections commute by finite-tensor calculation and norm extension; simultaneous unitary conjugation; direct joint PVM on all Borel subsets via particle partial Fourier multiplication, with strong countable-additivity proof | §18.7 after(18.21) |
| Self-adjointness of unbounded differences unsupported | State dense invariant common-domain hypotheses; differences only symmetric there; prove centered-vector commutator bound directly by Cauchy–Schwarz and bound centered by uncentered norm without invoking difference spectral measures | Theorem18.3 proof |
| Sheared observable only symmetric restriction | Construct W_lambda phase unitary, B=W P W* on W H1; local weak product rule puts every H1 intersect D(X) vector in that domain; retain commutator on Schwartz | Problem18.1 full solution |
| Heisenberg source phase sign | Show negative original phase and positive original Fourier kernel; conjugate both with normalized probability identities | §18.10 `#original-gaussian` |
| Kennard source subscript, phase and width conventions | q_i/p_i, twice-variance widths; introduce actual phase coefficient beta_K; derive conjugated chirp/mean/width product; distinguish literal b² phase, prose b, product b² mismatch without cause/erratum/novelty inference | §18.10 `#kennard-weyl` |
| Real Gaussian with nonzero mean momentum | State deboost needed to remove the linear phase | §18.10 |
| Normalized solution set not linear space | One-dimensional complex solution space whose normalized vectors represent one ray | End§18.5 |
| Record density widths do not fix overlap | Give explicit real positive unchirped record wave functions and normalization, then derive overlap; identify phase dependence | §18.11 `#coherence` |
| Interrupted probabilities can coincide | Change to “can differ” | §18.11 |
| Pupil K>0 and smooth apodization claim | Positive wavelength/nonzero collection half-angle; normalized compact smooth pupil, integrate derivative and apply Plancherel; raw second moment separate from nonexistent mean; explicit repeated-interval proof of absolute first-moment divergence | §18.9 |
| Historical duration scale not reconstructed | Force E1/d, impulse, small deflection E1t1/(dp), diffraction lambda/d and deBroglie lambda=h/p, yielding order E1t1~h; no universal duration theorem | §18.11 `#time-energy` |
| Zero derivative wording | Denominator is zero; no finite time scale defined | §18.11 |
| Condon printed commutator convention | Direct local coordinate test shows printed sign discrepancy; Robertson's minus sign checked; absolute bound unchanged | §18.10 source normalization note |
| Author computation comment overstated quadrature | Label pointer block as closed-form substitutions; no bivariate integration claim | `code/ch18_compute.py` |

Additional executed author checks: `code/ch18-repair-check.py`, output `research/ch18-repair-checks.json`. Checks complex conditional states at three outcomes, momentum means/variances and a non-position rank-one projection, calibrated/physical-coordinate joint projection integrals, the sheared observable on a non-Schwartz rational-tail preparation, and Kennard's phase-coefficient width relation. These supplement full displayed proofs; independent review remains separate.

Original Weyl1928 and Schrödinger1930 German controlling-page inspections remain explicit source-access gaps. The reviewer's scoped mathematical review does not close those historical obligations.
