# C70-S01 proof ledger

Scope: free critical open bosonic string, flat target metric `(+−…−)`, `D=26`, intercept `a=1`, Neumann boundary condition, fixed mass-shell momentum with `p⁺≠0`, finite oscillator level, and the ghost-number-one relative BRST complex (`b₀=0`, `L₀^tot=0`). The proof does not claim the `p⁺=0` sector, absolute cohomology, closed/superstrings, interactions, or nonperturbative existence.

| Claim | Proof location | Required hypotheses | Evidence/status |
|---|---|---|---|
| Covariant mode algebra and mass shell | S01.1–S01.2 | `η=(+−…−)`, `[α_m,α_n]=−mηδ`, `α₀=√(2α′)p`, normal ordering as displayed | Derived from the selected C70 mode expansion/OPE. `N_cov=−Σ α_-n·α_n`; on transverse states it equals `N=Σ_i,n α_-n^i α_n^i`. |
| Ghost vacuum, relative space and `{Q,b₀}` | S01.3–S01.9 | `bc` modes, `|↓>=c₁|0>`, ghost number one, finite-particle algebraic Fock domain | Definitions plus direct anticommutator; check explicit zero-mode decomposition below. |
| Nilpotency iff `D=26,a=1` | Proposition S01.1, equations S01.7–S01.8 | Same Virasoro representation and ghost stress tensor; SL(2) and down-vacuum normal orders stated | The manuscript now derives the BRST-current self-OPE by explicit ordered ghost contractions, including the four BB double pairings, all single contractions, the improvement term, and the SL(2)-to-down-vacuum `−c₀` boundary. Root's standalone derivation received a bounded independent mathematical PASS from Terra36 before integration; the full integrated chapter still awaits exact-hash review. Polchinski is a comparison source, not a proof input. |
| Longitudinal/ghost quartet contraction | S01.10–S01.15 | Fixed level, `α₀⁺=√(2α′)p⁺≠0`, algebraic Fock space | Signed one-mode polynomial differential/homotopy; explicit finite recursive lifting, surjectivity and injectivity argument. Supplement exact check covers 100 one-mode monomials; it supplements, not replaces, the all-level proof. |
| DDF current is primary and commutes with Virasoro | S01.16–S01.19 | Doubled chiral OPE `XX=+2α′η log`, `T=+:∂X²:/(4α′)`, `q²=qⁱ=0` | Local OPE calculation. |
| DDF oscillator algebra and norm | S01.20–S01.24 | Same OPE; `q·p=−1/(2α′)`; radial adjoint and nested-contour orientation | The held author derivation now shows the zero-mode residue, ordinary nested-contour sign, explicit radial-adjoint change of variables, momentum-shift convention, and tachyonic reference momentum as one chain. Exact algebra checks pass; independent Terra review of this exact manuscript hash is pending. |
| Positivity and completeness | S01.15, S01.21–S01.26 | Relative sesquilinear Hermitian form with `c₀` insertion; chosen ghost normalization; fixed real momentum fibers and positive-energy wave packets | `Q̃†=Q̃`, `{Q̃,c₀}=0` give exact-closed orthogonality. DDF occupation states have norms `∏ n^{k_{n,i}}k_{n,i}!`; count equals the finite-lift cohomology dimension. Independent Terra review pending at the current hash. |
| Zero-momentum exclusion | §1 and Problem 5 | Old-covariant subsidiary conditions at `p=0,N=1` | Direct counterexample: timelike `α_-1^0|0,0>` has norm `−1`, while `L_-1|0,0>=0`. This demonstrates why the theorem is patch-restricted; it is not asserted as a classification of zero-momentum BRST cohomology. |

## Computation boundary

The saved exact check tests finite one-quartet polynomial signs, the displayed DDF zero-mode residue arithmetic, and initial partition coefficients. It is supplementary. It cannot prove the unbounded filtered-complex theorem, DDF contour identities, or positivity for all levels; those are analytic/algebraic arguments in the manuscript.

## Review status and remaining scope

Terra36 independently reviewed the integrated mathematics and reader presentation at the hash recorded in `ch70-s01-checkpoint.md` and `book/reviews/ch70-s01-mathematics-terra.md`. The zero-mode/intercept algebra, CAR contractions, DDF contour signs and adjoints, finite lifting, relative sesquilinear form, positivity and exact-hash reader/print behavior passed within the theorem's stated hypotheses. The review does not claim complete original-paper page-image collation or extend the theorem to `p⁺=0`, absolute cohomology, interactions, closed/superstrings or nonperturbative theory.
