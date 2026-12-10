# C70-S03 source and claim ledger

## Scope

S03 derives the free light-cone heterotic genus-one integrand, the RNS GSO spin-character combination, its modular transformations, the GSO-projected level-matching mass formula and the flat-background massless spectrum. It does not derive interacting amplitudes, all-genus consistency, spacetime anomaly cancellation, or a nonperturbative theory.

## Candidate and bounded review

The current raw HTML SHA-256 is `9f4b1f3905d4d6357ed096bf3c9a1d48b41e6d1d7601b471e652ee0c0970e58f`. Terra36 recorded a bounded mathematics/source/reader PASS against these exact bytes in `book/reviews/ch70-s03-mathematics-terra.md`. This is a raw-file verdict only; no navigation-stripped hash is asserted while root coordinates the C70 navigation blocks.

## Primary sources and access record

| Source | Version/access actually inspected | Claims used and limits |
|---|---|---|
| D. J. Gross, J. A. Harvey, E. Martinec and R. Rohm, “Heterotic String,” *Phys. Rev. Lett.* 54 (1985) 502–505, DOI 10.1103/PhysRevLett.54.502. | Coauthor-hosted full four-page scan at `book/research/ch70-heterotic1985-prl.pdf`, SHA-256 `c00d69656ffbb9d3ec9647fe578af9e285b4c307604d2e14248a57333a7bb00f`; inspected page images `ch70-heterotic1985-prl-page-02.png` and `...page-03.png` (printed 503 and 504) for this supplement. | p.503 Eqs. (4)–(10) gives the torus compactification momenta, lattice conditions, source normalization and mass equation. p.504 gives level matching, the 16 neutral plus 480 charged massless-vector count and the then-uncomputed hexagon qualification. This original letter uses a Green–Schwarz formulation; the RNS character and modular derivations in S03 are a modern reconstruction, not a verbatim attribution to the letter. All-four-page inspection is documented in the broader `ch70-source-ledger.md`. |
| D. J. Gross, J. A. Harvey, E. Martinec and R. Rohm, “Heterotic String Theory I: The Free Heterotic String,” *Nucl. Phys. B* 256 (1985) 253–284, DOI 10.1016/0550-3213(85)90394-3. | Coauthor-hosted scan `book/research/ch70-heterotic1985-I.pdf`, SHA-256 `fb02ad92498c05356851808c544eb4f881827dabe18b6d97273a403f42b26175`; prior page-specific inspection of pp.262, 264–266 and 269–271 is documented in C70-S02's source ledger. | S03 uses the S02 reviewed theorem for even unimodular rank-16 lattice facts, especially 480 norm-two vectors. The cited selected pages do not prove the RNS modular identities in S03. |
| F. Gliozzi, J. Scherk and D. Olive, “Supersymmetry, supergravity theories and the dual spinor model,” *Nucl. Phys. B* 122 (1977) 253–290, DOI 10.1016/0550-3213(77)90206-1. | Publisher metadata and abstract accessed at ScienceDirect: https://www.sciencedirect.com/science/article/abs/pii/0550321377902061 . Full article pages were not available in the ordinary access channel; no bypass attempted and no page image was inspected. | Bibliographic existence/title/authorship/date/pages and publisher abstract only. No equation, derivation, precise historical priority or page-specific GSO prescription in S03 is attributed to inspected pages of this article. |
| F. Gliozzi, J. Scherk and D. Olive, “Supergravity and the spinor dual model,” *Phys. Lett. B* 65 (1976) 282–286, DOI 10.1016/0370-2693(76)90183-0. | Publisher record and abstract accessed at ScienceDirect: https://www.sciencedirect.com/science/article/abs/pii/0370269376901830 . No article page images inspected. | Metadata/abstract only; omitted from the mathematical proof. |

## Mathematical inputs stated rather than hidden

- The rank-16 even unimodular lattice classification, root count 480 and current-algebra result are the separately reviewed C70-S02 dependency at raw HTML SHA-256 `4024837ad6ea1c747418e859f84c2d423c765fbf05b96da98373eb6b249de424`. Navigation reconciliation remains outside this supplement; no normalized hash is asserted.
- Poisson summation for Schwartz functions on Euclidean space and the Gaussian Fourier transform are used to derive theta S transforms. Absolute convergence is stated where double sums are rearranged.
- The Jacobi triple-product product formulas are used to obtain the eta-theta product identity needed to fix the Dedekind eta S multiplier. The abstruse theta identity itself is proved in the chapter by direct double-sum variable changes.
- The modular measure transformation follows by differentiating the fractional-linear map. Light-cone gauge is the chosen free-theory gauge; covariant ghost determinant cancellation is not reproved.

## Claims-to-evidence map

| Chapter claim | Evidence |
|---|---|
| Jacobi `theta3^4-theta4^4=theta2^4` and `V8-S8=0` | S03.3–S03.6; double-sum parity partition proof in HTML and `ch70-s03-proof-notes.md`. |
| Theta/eta modular multipliers and character S,T table | S03.7–S03.9; Poisson summation, direct T phases and declared triple-product input for eta. |
| Free torus trace | S03.10, derived from the declared light-cone oscillator and momentum traces. |
| No tachyon and level-matched massless alternatives | S03.11, from GSO-retained nonnegative right levels and positive even lattice. |
| 496 internal currents and massless multiplet counts | Reviewed S02 root/current theorem plus displayed tensor-dimension decompositions. |
| Historical GMR source-scope statements | Original PRL p.503–504 page images and broader source ledger. |

## Executed checks

`ch70-s03-check.py` is an independent numerical/convention cross-check, not a proof substitute. It evaluates the Jacobi identity and S/T transformation formulas at interior upper-half-plane samples using convergent truncated theta sums, and asserts the arithmetic of the massless cases and state counts. Results are emitted to `ch70-s03-check.json`. Browser/print and static checks are recorded in `ch70-s03-checkpoint.md` only after they are run on a held exact HTML hash.
