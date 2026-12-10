# C54 independent mathematics review

## Verdict

Bounded mathematical PASS for the reviewed chapter bytes, SHA-256 `D0A1D8D1B6BB0357AF368CC289969B4D865BF96AB6957BDA5988C1CA92880A68`. The derivations actually presented—from the effective phase-density action through the specified microscopic BCS limits, static screening, and the separate fixed-frequency Coulomb argument—are internally consistent under their stated assumptions. The chapter does not complete Anderson’s original full 1958 RPA calculation, and this PASS does not imply that the uninspected original pages or a full dynamic spectrum have been reconstructed.

## Independent checks

- Varied (54.1) directly. The density equation, phase continuity equation, charge/current definitions, and gauge-invariant combinations agree. Solving the longitudinal equations reproduces (54.6)–(54.7); self-consistent electrostatics gives the stated longitudinal and transverse plasmon dispersions. The response to a prescribed total potential is correctly distinguished from response after solving Gauss’s law.
- Re-derived the London half-space solution, sheet current, static transverse projector, and static screening length. The stated relation `ω_p λ_L = c_m` requires the same local constitutive parameters, as the chapter says. The positive-frequency charge-response residue is `q²Dk²/(2ω_L)` and tends to zero as `k²` at fixed model parameters.
- Checked the pseudospin commutators and the finite-mode mean-field spectrum. Solving the linearized equations (54.17) gives the displayed `y_k,z_k`; substituting the gap self-consistency condition gives (54.19). The uniform nonzero-frequency density response vanishes at fixed total particle number, while the static limit gives the stated compressibility.
- Re-derived the Nambu coherence trace in (54.21), the `a²` and `ω²` expansions, the two convergent integrals, and `⟨a²⟩=v_F²k²/12`. These produce the coefficient in (54.23) and the neutral velocity `v_F/√3` only in the stated particle-hole-symmetric, constant-density-of-states, spherical, weak-coupling, low-frequency/low-momentum limit. Finite-shell and higher-order terms are not bounded quantitatively and are identified as omitted.
- Checked the phase-density response determinant and RPA denominator. In the separate full-frequency argument, continuity plus the momentum equation yields `χ₀ = −nk²/[m(ω+i0)²] + O(k⁴)` at fixed nonzero frequency only under the stated regular-stress and analyticity assumptions. Inversion symmetry is now explicit for the spectral pairing in the sum-rule proof. Coulomb RPA then gives the long-wavelength plasma frequency without requiring `ℏω_p < 2Δ`; the text correctly limits this to a leading pole statement under regularity and isolated-pole assumptions. It does not claim the full Anderson vertex calculation or the complete spectral response.
- Checked the relativistic Abelian quadratic expansion, vector and radial masses, divergence constraint, and three on-shell vector polarizations. These are classical local-model results, not a quantum existence or renormalizability claim.
- Re-solved all four worked problems; their conclusions follow from the equations and assumptions supplied in the chapter.

The independent symbolic check at `book/research/ch54-luna-math-check.py` passes for the pseudospin linear solution, phase-bubble expansion, gap integrals, response-matrix determinant, and Coulomb RPA denominator.

## Presentation verification

At 1440 px and 390 px, the current chapter rendered 361 MathJax expressions with zero MathJax errors, browser errors, missing images, or missing fragments. The document width matched each viewport. At 390 px, 25 display equations use local horizontal scrolling; the page itself does not overflow. The independent A4 PDF has 16 pages; extracted text bounds remain within every page, with x from 45.0 to 550.49 pt and y from 45.08 to 784.67 pt on a 595.92 by 842.88 pt page. I inspected the print contact sheet and pages containing the full-frequency proof. The chapter’s mobile figures and equation scrolling remain readable with the supplied viewport captures.

## Remaining obligations

1. Full original Anderson 1958 papers, especially the RPA paper’s pp. 1900–1916 and the coherent-states paper’s pp. 828–835, remain uninspected. The chapter’s model derivations must not be represented as a reconstruction of those original derivations.
2. The small-`k`/small-`ω` neutral BCS kernel and the fixed-nonzero-frequency full-frequency density coefficient answer different limits. The latter does not derive the original microscopic vertex or full response function. Those source and derivation obligations remain open.
3. No quantitative error bound is provided for the constant-density-of-states shell extension or omitted higher-order terms in (54.23); the chapter appropriately marks them as neglected terms.

This is an independent AI review of the stated mathematical scope, not a human editorial certification or full-chapter acceptance.
