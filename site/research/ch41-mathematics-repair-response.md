# C41 substantive mathematical repair response

Independent reviewer: `/root/review_ch26_math`, initial reviewed history-repaired HTML SHA256 `6c86010c5bb83d814ca83080d33224e776981df69c4a4bfcc11ac619b4a3ea2f`.

New author freeze: **`58eb3a03d66145c884e7e81961aadbe8e60e9a341aae7f2aa0cd5d089ab9c2e3`**.

The independent historian's prior wording is preserved: the first paper is based on the first half of a course; Lecture1 p8 credits Bergmann's primary terminology while p14 introduces secondary terminology. These are not reversed by the author repairs. New source-sign explanation was checked against the actual enlarged original p138, supplied by the reviewer and viewed by the author; the historian is asked to review that documentary delta.

1. **Legendre chart and terminated algorithm.** Theorem41.1 now expressly requires a phase point on the primary graph and a reconstructed velocity in the chosen connected velocity chart. Its proof defines the admissible open `(q,p_A,u)` chart. Theorem41.2 requires spatial `d_zPhi` independence, not merely spacetime regularity, and admissible solved multipliers. It proves invariance for the coefficient vector field `V=X_Hc+u^alpha X_chi`. Substitution into a phase-space Hamiltonian gives the additional `chi_alpha X_u^alpha`, shown to vanish only on the primary graph. The local counterexample L=0 on v>0, u=-1 excludes an inadmissible Hamiltonian lift explicitly.

2. **Rank-deficient full bracket matrix.** The first/second-class split now names the selected invertible block `B={chi,chi}`, extends it smoothly to a smaller neighborhood and inverts only B. It explicitly does not invert full rank-deficient C. Coefficient derivative terms in corrected constraints carry chi and vanish weakly.

3. **Harmonic decomposition and density details.** The primitive uses exponent s+1 and the exact divisor `2(s+1)(2m+2s+3)`. Twenty symbolic harmonic-degree/power cases have exact zero residual in the refreshed computation. The approximate kernel tail proof now requires 0<delta<2. Continuous indicator approximants separately handle empty K and O=S2; the distance denominator is used only when both closed sets are nonempty. Each case has the same area error bound.

4. **Closed embedded rotor Hamiltonian.** The model is now defined as the graph closure of the sum of squared differential momenta on C-infinity. It agrees there with A=H_rot+constant. Its closure is contained in closed A and contains A because finite harmonics, contained in the smooth core, are a graph core for A. Hence equality and the stated exact self-adjoint domain follow by this sandwich. No maximal squared-momentum domain intersection claim remains.

5. **Averaging and multiplier hypotheses.** The group is described as finite-dimensional and noncompact. Hamiltonian intertwining uses the canonical Hamiltonian with the primary term absent, or primary coefficients prescribed externally as time-only functions. Each integration-by-parts coefficient independence is stated. State-dependent solved multipliers are excluded from that operator identity, with the exact counterexample eta(y pi_y f)=i hbar eta(f), versus eta(pi_y f)=0. Classical surface equivalence is explicitly separated from quantum descent through a fixed physical inner product.

6. **Zero-mode Hamiltonian domain.** Eq41.43 explicitly requires membership in the physical Hilbert tensor product in addition to E-squared integrability. The permitted K={0}, M=0 model is explained, with Fock({0})=C. Psi=r^-2 on 0<r<1 has a finite energy-square integral but divergent norm; the domain excludes it. The refreshed diagnostics preserve this counterexample and show divergent norm cutoffs rather than silently assuming an energy gap.

7. **Original sign translation.** The added paragraph after Theorem41.3 records original1950eq35 c^T C=I, so c=C^-T=-C^-1, and eq36's precise last bracket order [theta_s',eta]. The original plus-cofactor formula is exactly the modern minus-inverse bracket, not an original sign error.

Executed refreshed checks: `code/ch41-compute.py`, `code/ch41-ledgers.py`, `code/ch41-validate.py` all pass. Final validation matches the new hash:867 MathJax containers,1440/390 exact document fit,no math/page errors,no broken local links,all images loaded,seven solutions all open at print and original mixed states restored. All three SVG hashes are unchanged from the original author freeze. General proof acceptance remains the independent reviewer's task; this response does not self-accept.
