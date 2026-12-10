# C50 executed cascade proof and scope

## Source and model boundary

The nuclear data used in the chapter come from the directly inspected NNDC NuDat/ENSDF record [ENSDF-60]. It lists the main 60Co 5+ to 60Ni 4+ beta branch and the 4+ → 2+ → 0+ gamma cascade. The 1173.228-keV line is E2(+M3), with mixing ratio δ = −0.0025(22); the 1332.492-keV line is E2. The executed illustration omits the small M3 component, treats both selected dominant gamma transitions as pure E2, models the main beta branch as allowed Gamow–Teller, and omits the 0.12% beta branch. The evaluated scheme also lists a weak 347.14-keV competing gamma (intensity 0.0075(4)%) and nonzero internal conversion; those are omitted, so this is the selected dominant cascade rather than a claim that every decay emits exactly these two photons. It is a modern-data forward model, not a reconstruction of Wu et al.’s 1957 apparatus or calibration.

## Finite-state transitions

The parent spin is I = 5, with diagonal thermal populations p_M(x) = exp(xM)/Z₅(x), where Z₅(x) = Σ from M=−5 to 5 exp(xM).

For maximal angular momentum coupling J = j₁+j₂, lower the product highest-weight state. The normalized |J,M⟩ amplitude for m₁+m₂=M is proportional to the square root of C(2j₁,j₁+m₁) C(2j₂,j₂+m₂), where C(n,k) is a binomial coefficient. The squared norm is

    Σ_(m₁+m₂=M) C(2j₁,j₁+m₁) C(2j₂,j₂+m₂) = C(2J,J+M).

This follows by extracting the z^(J+M) coefficient of (1+z)^(2j₁)(1+z)^(2j₂). Dividing by that norm gives the squared Clebsch–Gordan coefficient used in (50.15).

The allowed-GT lepton pair is unobserved, so trace its rank-one projection q and sum probabilities. For the 5 → 4 + 1 step,

    w⁽⁴⁾_m(x) = Σ_(q=−1 to 1) p_(m+q)(x) C(8,4+m) C(2,1+q) / C(10,5+m+q).

The first photon has multipole L=2. Trace its unobserved projection q=m−r for the 4 → 2 + 2 step:

    w⁽²⁾_r(x) = Σ_(m=−4 to 4) w⁽⁴⁾_m(x) C(4,2+r) C(4,2+m−r) / C(8,4+m).

Invalid binomial indices contribute zero. Each trace preserves total probability because each Clebsch–Gordan row sums to one. The second 2 → 0 + 2 transition then uses w⁽²⁾ as its parent-state distribution.

## Photon distribution and normalization

For a pure L=2 transition, a photon at polar angle θ and helicity λ=±1 has rotation amplitude D²_(qλ)(φ,θ,0). The initial density matrix is diagonal and axially symmetric, so cross terms between different magnetic substates vanish. Summing final nuclear substates and unobserved helicities gives (50.18):

    W(θ) = (5/(8π)) Σ_(m_i) w_(m_i) Σ_(m_f) Σ_(λ=±1)
           |⟨J_f m_f; 2 q | J_i m_i⟩|² |d²_(qλ)(θ)|²,
           q = m_i − m_f.

The normalization is derived from ∫dΩ Σ_(λ=±1)|D²_(qλ)|² = 8π/5 and the normalized Clebsch–Gordan row. Hence ∫W dΩ=1; W is a probability density per steradian and 4πW has unit spherical average.

The finite sum was evaluated directly through binomial coefficients and Wigner d-functions, and independently reduced to the parent moments

    q₂(x) = Σ_M p_M(x)(3M²−30)/45,
    q₄(x) = Σ_M p_M(x)(35M⁴−875M²+2520)/2520.

Both ideal line distributions reduce to (50.20):

    4πW₁₁₇₃(θ) = 4πW₁₃₃₂(θ)
                = 1 − (5/7)q₂(x)P₂(cos θ) − (2/7)q₄(x)P₄(cos θ).

The code checked the direct sum against this form at every point of a 61-by-201 (x,cos θ) grid with maximum absolute discrepancy below 2×10⁻¹². It also checked nonnegativity and field-reversal symmetry. Trapezoidal angular integration had maximum error 3.8744×10⁻⁵; exact normalization follows from the displayed Legendre form because each nonconstant P_l integrates to zero. At x=0,1,2, the computed P₅ is 0, 0.88364140298, 0.96869647206; the ideal point-direction ratio W(0)/W(π/2) is 1, 0.33856144348, 0.11345442739.

## Reproducibility and limits

`ch50-gamma-cascade.py` writes the CSV, SVG, PNG and check JSON. It checks normalized maximal-CG rows, beta/gamma partial traces, angular-density normalization, nonnegativity, equality of the two pure-E2 line kernels, the rank-two/rank-four identity, field-reversal parity and the isotropic zero-field limit. All generated hashes are recorded in `ch50-gamma-cascade-check.json` and `ch50-figure-manifest.json`.

This provides an explicit model-dependent forward angular response. It does not derive detector apertures, energy-dependent efficiencies, attenuation, backgrounds or the 1953 calibration parameters. The gamma response is even under x → −x in this parity-conserving axial model, while P₅ is odd, so the anisotropy cannot determine the orientation sign. The paper’s P≈0.6 remains its reported historical estimate, not a recalculated value. The mixed M3 correction and cascade acceptance correction also remain outside the pure-E2 calculation.
