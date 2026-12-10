# Chapter 1: fresh current mathematics review

**Bounded PASS**, current `book/chapters/ch01.html` SHA-256 `bbe0ff30df3516621229280b796a8295467be1eecf1695e8e664159dff502469`. This is a fresh review of the current main chapter's mathematical arguments, displayed equations, numerical tables, scientific figures and four worked solutions. It does not assert equality to the earlier reviewed bytes or acceptance of the supplements, all historical claims, experimental calibration, or later chapters. The prior independent report `ch01-mathematics.md` was a roadmap and retains its own earlier hash; no unseen delta has been assumed.

## Current proof audit

- §1.1: reciprocal equilibrium exchange gives e1/a1=e2/a2 under the stated assumptions. Dimensions of frequency density and Wien parameters, and the three signed residuals of the printed experimental row, agree.
- §1.2: partial fractions, boundary constant and inverse-temperature relation give U=b/(exp[b/(aT)]−1); the two-resonator Taylor variation has the stated negative curvature. Both asymptotic curvature regimes and high-T ratio are correct.
- §§1.3–1.4: stars and bars is a bijection including N=1, P=0. The integral bounds produce log(n!)=n log n−n+1+r with 0≤r≤log n. In W=N/(N+P) binomial(N+P,P), the constant −1 and all three factorial remainders give the displayed bound. Bounded P/N makes the remainder/N vanish, including subsequences P=0, and continuity handles y=0. Product differentiation yields k/ε log(1+ε/U), the mean energy and −k/[U(U+ε)]. The ordinary derivative is correctly applied after the limit.
- §1.5: f'(y)=log(1+1/y)>0 makes f injective. Entropy scaling for all positive scale factors implies ε(tν)=tε(ν), so ε=hν after choosing a reference frequency. This is conditional on the stated scaling and common entropy convention.
- §1.6: Maxwell curl signs imply the positive dispersion ω=c|k| and two transverse polarizations; two real sine/cosine coordinates per ±k pair give the same count as the signed lattice. The enclosing-cube bound yields M(R)=4πR³/3+O(R²), and the limiting cumulative count gives 8πν²/c³. The field-mode thermal assignment is explicitly an additional assumption.
- §1.7: wavelength and angular-frequency changes use the absolute Jacobians; differentiating the wavelength density at a frequency-density stationary point leaves −2cρν/λ³. The Rayleigh–Jeans and Wien ratios, relative errors, ultraviolet divergence, exponential integrability bound and T⁴ substitution are correct. The dimensionless integral is not assigned an unproved numerical value.
- §1.8: the geometric sum and the positive-term rearrangement give the mean; substituting canonical probabilities into the explicitly postulated Gibbs entropy gives the same f(y). A constant energy shift leaves probabilities unchanged and adds to total energy.
- §1.9: checked all four solutions: 3 versus 4 labelings; angular-frequency density ℏω³/(π²c³)(e^{ℏω/kT}−1)⁻¹; signed Wien error −e⁻ˣ and x≥5; and the correct distinction between log-density convergence and relative multiplicity convergence.

## Figures and numerical checks

Rendered the actual current `ch01-complexions.svg` and `ch01-spectrum.svg` to `ch01-terra-current-complexions.png` and `ch01-terra-current-spectrum.png` and visually inspected them. The fifteen encoded tuples, plotted shapes, shared normalization, axes and stated sample points agree with the text. Ran the existing independent `ch01_math_check.py`: all 40 composition cases, factorial inequalities, canonical sums, actual saved numerical outputs and 15 actual SVG encodings pass. This script is the earlier reviewer's test, not newly authored independent code; analytic checks above were separately performed against current chapter text.

The prior source review remains bounded to its described primary pages and is not rebound wholesale by this mathematics report. No browser/print or corpus-wide historical verdict is claimed here.
