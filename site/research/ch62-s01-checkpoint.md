# C62-S01 work checkpoint

Current supplement: book/chapters/ch62-s01.html

Exact HTML SHA-256: c710db3977cbf75978955634ae2050276bfe5312e8a1c867ae6a601c0b3efa1d

Exact flow SVG SHA-256: 35400f0b524ad7dc301616ff4cc11aa1e26448dd882883b08cb89e9166876d84

Status: bounded independent mathematics/source PASS is restored for the exact HTML/SVG pair above. Terra39s final-hash correction and verification are recorded in book/reviews/ch62-s01-mathematics.md. Limits remain the one-loop, single-invariant model and the explicitly stated source boundaries.

## Mathematical scope and repairs

- Reconstructs Gross–Wilczek PRL Eqs. (9)–(11) in a specified model: one complex fundamental of SU(N), integer N≥2, one quartic invariant, and n_f massless Dirac fundamentals without Yukawa interactions.
- Separates original statements from the modern specialization. Visually inspected the original PRL pages 1–3. States the source scale t_GW=ln ℓ through P_i=ℓq_i, and maps it to t=ln(Q/Q0) when Q=Q0ℓ.
- Gives a conditional normalization crosswalk: φ_GW=√2 φ, λ_can=4λ_GW, Γ_can=4Γ_GW. The induced polynomial coefficients obey A_GW=4A_can, B_GW=B_can, C_GW=C_can/4. The source leaves A,B,C symbolic.
- Correctly transcribes Eq. (11) with running barred Γ and g on the right-hand side, and states the initial conditions.
- Qualifies the one-eighth real-scalar screening term to real representations; a single real fundamental multiplet of SU(N≥3) is not defined.
- Adds the determinant/Feynman-rule expansion and explicit d=4−2ε UV integrals for the scalar polarization, including tensor signs and counterterm/Ward-identity steps; adds the Landau-gauge scalar wavefunction pole, angular average, and inverse-propagator counterterm convention.
- Corrects the three flow arrows so they stay within the sign intervals of P(Γ), with no arrow crossing a fixed point. Coordinate-to-root checks and figure hash are recorded in book/research/ch62-s01-flow-provenance.md; independent assertions now test all three arrow intervals and orientations.
- The quartic determinant, SU(N) vector mass spectrum/trace, quotient flow, SU(6), n_f=31 roots, basin and limits remain model-bounded. Higher-loop coefficients, multi-invariant flows, Yukawa effects, and nonperturbative stability are not claimed.

## Independent algebraic checks

- Script: book/research/ch62-s01-independent-check.py
- Results: book/research/ch62-s01-independent-check-results.json
- Checks include 1/4 and 1/8 screening ratios, parameter moments, transverse-projector factor, vector-mass trace versus direct spectrum for N=2,3,6, SU(2) gauge quartic coefficient, exact SU(6) coefficients/discriminant/roots, flow signs, and two RK4 trajectories approaching the lower root.
- Results JSON binds to the exact HTML hash above. It is an algebraic/numerical check, not an independent proof of every displayed loop result.

## Reader and print evidence

- Reader script: book/research/ch62-s01-reader-check.py
- Results: book/research/ch62-s01-reader-results.json
- Result HTML start/end hashes both equal the current HTML hash above.
- Chromium checked 1440 px and 390 px widths: document widths match viewports; 242 MathJax nodes, zero MathJax errors, broken images, browser errors, or broken anchors. Some MathJax SVG children are 398–410 px wide on mobile; their equation containers scroll horizontally and the document itself stays 390 px wide.
- Print generated an A4 ten-page PDF. No blank or out-of-bounds pages; all worked-check headings appear in extracted PDF text. Mixed details states were expanded for printing and restored after print and PDF export. Page corners sample white; equation (S01.14) was split into aligned lines and visually inspected to confirm its tag no longer overlaps.
- Visuals: ch62-s01-reader-1440.png, ch62-s01-reader-390.png, ch62-s01-print-page-01.png, ch62-s01-print-page-last.png, and ch62-s01-print-audit-page-03.png through ch62-s01-print-audit-page-07.png.

## Source boundaries

The checked original material is the four-page Gross–Wilczek PRL scan, with rendered pages 1–3 visually inspected for the scale definition, Eqs. (9)–(11), field normalization, and scalar/vector stability discussion. The supplement does not claim to reconstruct the authors' forthcoming detailed calculation. Comparison of the modern model's A/B/C to source variables remains conditional on the stated field, invariant, group-trace, and t conventions.
