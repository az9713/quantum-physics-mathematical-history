# C02 independent mathematical and scientific-figure review

Date: 2026-12-08. Reviewer/model: gpt-6.1-sol, independently assigned from the drafting model. Reviewed the actual complete `book/chapters/ch02.html`, the source/result plan, `book/figures/ch02_figures.py`, all three actual scientific SVGs, `book/code/ch02-results.json`, and the original-source passages specified below. Read all sections, all 42 numbered equations and all five worked solutions rather than relying on a summary.

## Verdict

**Accepted for the mathematical and scientific-figure scope recorded here. No unresolved material mathematical defect was found.** The reviewed saved chapter has SHA-256 `851BCF868EC062E11751E5FBA7C8EE6ACB106B1F61CF8FBD105C4E4DEB861EEA`. The chapter derives the Wien entropy/volume law, makes the probability premises explicit, quantifies the correction from the full Planck entropy and distinguishes a photoelectric energy bound from an accessible measured endpoint. Experimental nuisance variables and the limitations of the historical inference are explicit.

This applies the science-editor standard: precise statement, defined terms, full mechanism at the stated scope, assumptions/limits and a concrete check. It does not certify every original paper underlying every inherited attribution, a new reanalysis of Millikan's raw measurements, broad historical relationships, browser testing or the rest of the book. The new book-wide requirement to include original publications is a separate source-coverage obligation; selected chapter source inspection is not a claim that the entire corpus is reconciled.

## Located precision repair and recheck

At `chapters/ch02.html:140`, “effective fixed band count” was ambiguous because `M=gVΔν` explicitly varies with volume. The actual saved replacement now says **“fixed effective quantum count N_eff=E/(hν), not a fixed number of available modes.”** This preserves the correct variable dependence in (2.24) and clarifies why it is not an unrestricted equilibrium-radiation pressure derivative.

The parent's Hamiltonian typography repair is also present at `:19` and `:22`: `H_{\mathrm{osc}}`. It changes notation rendering, not the derivation. No principal coefficient or formula required correction by this review.

## Independent proof and model checks

| Actual passage | Independent assessment |
|---|---|
| §2.1, equations (2.1)–(2.3) | Constants A and B have the correct dimensions and classical ratio. The Gaussian integration-by-parts argument gives each quadratic mean without requiring the normalization constant. Integrability and vanishing endpoint terms are justified. The classical continuum divergence is correctly distinguished from Planck's earlier long-wave historical problem. |
| §2.2, equations (2.4)–(2.6) | Spectral additivity, extensivity, positive-density variations, continuity and equilibrium-family differentiation assumptions are stated. Equal-energy localized variations give a frequency-independent entropy derivative; the reversible thermodynamic identity identifies it with 1/T. This is conditional on that state model rather than a theorem about coherent fields with omitted phase data. |
| §2.2, equations (2.7)–(2.11) | Wien inversion, its positive-temperature domain, entropy integration, zero-density reference and negative curvature all check. Narrow-band substitution at fixed E,ν,Δν gives `ΔS=(k_BE/hν) ln(V2/V1)`. The logarithmic bandwidth conditions and the distinction from an adiabatic moving-wall process prevent an unstated physical trajectory assumption. |
| §2.3, equations (2.12)–(2.18) | The continuous multiplicative-to-additive functional equation is solved by a rational approximation argument. It does not determine the physical constant by mathematics alone. The independent uniform-position product measure gives exactly pⁿ, and the correlated-equal-position counterexample correctly shows why uniform marginals do not suffice. Applying the separate Boltzmann prescription to the radiation entropy gives a real exponent E/(hν), not an integrality theorem or a unique microscopic light dynamics. Binomial normalization, mean and variance are derived from the stronger independent-position model. |
| §2.4, equations (2.19)–(2.25) | Continuum mode measure, energy occupation ratio and finite-cavity limitation are explicit. The Planck inversion gives `k_B g f(nbar)` with the correct derivative and curvature. `R(z)=(1+z)ln(1+z)−z` is the stated integral, bounded between `z²/[2(1+z)]` and z²/2. Endpoint entropy-difference bounds and the exact fixed-energy logarithmic-volume slope `k_B N_eff ln(1+nbar)/nbar` are correct. The model variables, continuum and dilute limits are not conflated. |
| §2.5, equations (2.26)–(2.30) | The Stokes and stronger sum bounds follow from nonnegative energy budgets, with the needed single-input/no-extra-energy premise. The linear-rate expression includes absorbed fraction and channel yield and is limited to fixed conditions. Ionization has a necessary rather than sufficient energetic threshold, with recoil and additional excitation included in the budget. The extended Wien mean is exactly 3k_BT in that model; the text explicitly notes that extending Wien across all frequencies is not a controlled approximation to the full Planck mean. All integration-by-parts endpoint terms are supplied. |
| §2.6, equations (2.31)–(2.35) | The inequality K≤hν−Φ requires only the event budget; the equality for its supremum additionally requires jointly accessible full transfer and vanishing loss. The proof supplies both parts and handles the threshold boundary. The electron's negative charge and retarding-potential sign give a positive eU barrier. The h/e slope, work-function intercept and rate-only intensity effect are correctly conditional rather than a claim that every emitted electron has the endpoint energy. |
| §2.7, equations (2.36)–(2.42) | The planar analyzer selects normal kinetic energy; accessibility to the full endpoint is separately stated. The current tail integral, derivative sign and extra factor of e are correct. The uniform illustrative distribution produces the stated linear current curve. Contact-potential definition fixes its sign. First-order two-point error propagation and exact voltage-only weighted-regression variance are correct under their stated independent-error/fixed-frequency models. Frequency calibration error, background, bandwidth, drift and finite detection thresholds are explicitly outside the simplest formula. |
| §2.9, all five solutions | The correlated-position counterexample, local Wien-slope error bound, attenuation/detection-threshold distinction, frequency-correlated contact bias and binomial-to-Poisson limit all check. The fixed-j product/logarithm limit and normalization of the limiting distribution are correct. The text does not turn that mathematical limit into an unconditional photon-count prediction. |

The proofs close under declared physical/statistical premises and the advanced classical/calculus baseline. A measured spectrum does not determine phase, trajectories, transfer probabilities, loss distributions or a unique theory; the chapter repeatedly states these limits. Modern Planck-entropy corrections and regression arguments are explicitly additions, not retroactive attributions to Einstein's 1905 paper.

## Independent executed checks

Read-only checker: `book/reviews/ch02_math_check.py`. SymPy verifies the Wien entropy derivative, Planck entropy derivative, correction derivative and volume slope. An exact rational weighted-regression case checks the variance coefficient. Fractions independently verify all nine n=8,p=1/4 binomial probabilities, normalization and moments. Sixty-digit mpmath computations independently recompute the five entropy rows, packet energy/probability/entropy, h/e and thresholds, all photoelectric rows, fluorescence and ionization examples, extended Wien integrals and the historical h conversion.

Actual output:

```text
PASS: Wien/Planck entropy derivatives, fixed-energy volume slope and correction derivative symbolically; weighted-regression variance identity exactly.
PASS: 5 entropy rows, all 9 exact binomial probabilities and moments, packet probabilities/energies, photoelectric/fluorescence/ionization examples, Wien integrals and historical h conversion independently.
```

Printed numbers agree with the saved JSON at their displayed precision. A below-threshold numerical placeholder of zero stopping voltage in the JSON is accompanied by `emission_allowed: false`; the chapter correctly prints “No emission through this channel,” rather than depicting it as an observed zero-energy emitted beam. No experiment is validated merely by reusing the constants that generated its illustrative model.

## Actual scientific figures

Inspected the full generator and rendered the actual `ch02-probability.svg`, `ch02-entropy.svg` and `ch02-photoelectric.svg`. Also inspected the saved Chrome figure screenshots where the renderer's font fallback differed.

- Figure 2.1 correctly plots pⁿ for three integer counts and the exact normalized binomial distribution. The small all-in endpoint is correctly identified as rare, not equal to the mean count.
- Figure 2.2 uses the actual full Planck expression at nbar0=0.02 and the same analytic normalization as ln r. Entropy signs, endpoints and compression/expansion behavior match (2.25) and the table. It is explicitly a comparison of constrained models rather than an adiabatic compression experiment.
- Figure 2.3 plots parallel above-threshold endpoint lines for the two chosen work functions, and separate current curves with a fixed support endpoint and doubled rate. The selected uniform axial-energy distribution is captioned as illustrative. No below-threshold branch is falsely plotted as an emitted-electron endpoint.

CairoSVG's local font substitution did not render some Unicode subscript zeros; the actual saved Chrome chapter screenshots show V₀ and n₀ correctly. The mathematical curve definitions and scientific target-HTML figures are accepted; a fresh browser-layout/print audit was not performed by this reviewer. Neither plots nor formula samples replace the analytic error bounds.

## Original-publication mapping and access

The core historical result is mapped to Einstein's actual 1905 light-quantum paper, not solely to a modern textbook. I visually inspected these printed original German pages in `sources/primary/einstein1905_light_de.pdf`:

| Original page(s) actually inspected | Corresponding chapter claims |
|---|---|
| p. 137 | Classical/spectral constant comparison and the opening entropy-state prescription. Einstein explicitly credits Wien and explicitly labels sufficiency of spectral density an assumption. |
| p. 140 | Entropy/probability discussion and multiplication for independent systems. The chapter's continuity-based functional-equation proof is a modern completion. |
| p. 143 | Radiation confinement exponent, qualified independent-quanta thermodynamic conclusion and the Wien-model mean-energy integral. Not an original proof of integrality or an exact Planck-spectrum mean. |
| pp. 144–145 | Stokes bound, single-event linearity and the original qualifications, including cooperative incident quanta and the separate non-Wien speculation. The chapter does not silently replace the latter historical qualification with a modern universal rule. |
| pp. 146–147 | Work cost, greatest normal-velocity endpoint, positive-emitter stopping convention, inequality without full transfer, intensity statement and reverse-conversion bound. |
| p. 148 | Gas-ionization inequality and molar-count formula, historical wavelength comparison, and manuscript/receipt dates. The modern SI conversion is labeled separately. |

Also compared the local English transcription as a reading aid. This is selected original-page inspection, not this reviewer's independent collation of every page in the paper. The chapter's finite bandwidth, measure-theoretic probability, correction bounds, supremum accessibility, detailed analyzer and regression derivations are explicitly modern reconstructions.

For Millikan, visually inspected the saved original p. 388 image: the summary reports h=6.57×10⁻²⁷ with precision about 0.5 percent. Its SI conversion and difference from the modern value check independently. I did not independently reconstruct the paper's full charge standard, contact-potential calibration or raw datasets. The manuscript correctly refrains from calling the reported historical precision a modern accuracy statement.

**Remaining source-coverage boundary:** Einstein's p. 137 calls the entropy construction a famous work of Wien without identifying its publication there. The attribution “Einstein credited Wien” is directly supported; this reviewer did not inspect Wien's separate original construction, the original Lenard/Stark experiments or all Boltzmann originals. Their book-wide original-publication coverage must remain explicit source work rather than being inferred from this mathematical acceptance. The academy nomination and professional-reception claims belong to the separate historical review. No blanket original-publication completeness verdict is given here.

## Structure, strengths and acceptance boundary

The argument separates three steps often collapsed in introductions: thermodynamic inversion, probabilistic interpretation, and a microscopic interaction hypothesis. The endpoint measurement section is unusually careful about full versus normal energy, accessibility and contact potentials. Each major mathematical claim has its proof, limiting countercase and worked numerical connection. The modern comparison exposes where the original dilute analogy fails rather than merely repeating it as a universal law.

No unresolved material mathematical defect remains in the identified version. This is bounded chapter acceptance, not formal verification, a proof of all physical premises, certification of every historical source, or completion of the book.
