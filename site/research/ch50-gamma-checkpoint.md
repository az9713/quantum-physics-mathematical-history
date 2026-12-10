# C50 gamma-response and cascade checkpoint

The gamma-response work is integrated into the chapter candidate. The forward model extends the finite-I=5 spin moments with an executed, explicitly approximate modern-data 60Co→60Ni cascade.

## Artifacts

- `ch50-gamma-calibration.md`: spin-5 Gibbs trace, normalized q2/q4 moments, detector-acceptance integral and sign degeneracy.
- `ch50-gamma-calibration-check.py` and `.json`: executable finite-spin parity and limiting-value checks.
- `ch50-gamma-m3-bound.md`: conditional trace-distance bound for the omitted M3 amplitude, with explicit assumptions and denominator-qualified ratio error.
- `ch50-gamma-cascade-proof.md`: stepwise angular-momentum coupling, partial traces, photon normalization, rank-two/rank-four reduction, model boundaries and numerical evidence.
- `ch50-gamma-cascade.py`, `.csv`, `-check.json`, and `ch50-figure-gamma-cascade.svg/.png`: executed cascade, tabular results, checks and plot.
- `ch50-gamma-cascade-integration.diff`: byte-preserving unified diff from held predecessor `3f68983…`.

## Proved and checked

The 5→4+1 allowed-GT partial trace and the pure-E2 4→2+2 photon trace are calculated from maximal-coupling Clebsch–Gordan coefficients. The remaining 2→0+2 emission has the same ideal line kernel. The direct Wigner-d sum agrees with the derived rank-two/rank-four expression over 61 field-parameter values and 201 polar cosines, to less than 2e-12 absolute error. All gamma densities are nonnegative and normalized within the reported grid-integration tolerance; the exact Legendre expression integrates to one.

The 1173.228-keV line is evaluated as E2(+M3), with δ=−0.0025(22), but the model omits M3. The standalone note proves an absolute unconditioned event-probability error bound of |δ|/sqrt(1+|δ|²), conditional on the conventional amplitude ratio and orthogonal normalized multipole channels; it does not bound a detector ratio without a positive denominator bound. The tiny 0.12% beta branch is also omitted. These limits are prominent in the chapter. The model is not a fit to the historical detector response; P≈0.6 remains the 1957 team’s estimate.

## Current exact candidate and checks

Current successor SHA-256: `55927ece138603fc8022e0af2533229fb0e1f93f0cb7076da5077b547147ea89`; exact cascade-only predecessor ED525 is stored as `ch50-gamma-cascade-predecessor-ed525.html`. Exact author browser run: 1440px and 390px with zero page overflow, 400 MathJax containers, zero MathJax errors or raw delimiters, all local images available, all eight solutions printed, mixed details restored, and white A4 margins. Actual A4 pages 4–7 were visually inspected for the new figure, derivation, tagged equations and scope. Terra36 passed the cascade-only ED525 candidate, standalone M3 note, and integrated 55927 successor; see `book/reviews/ch50-gamma-m3-terra-review.md`. Its integration check independently inspected the inserted proof on A4 page 5 and reports author-reported (not independently repeated) mixed solution-state restoration. The original apparatus calibration and finite-geometry response remain open.

## Remaining source obligations

The original 1953 cobalt-polarization pages, historical gamma-to-spin calibration, transition mixing/cascade transfer as used by the 1957 apparatus, detector angular/energy efficiency, attenuation/background/count record, and source-specific finite-acceptance integration remain open. No historical P value has been independently reconstructed.
