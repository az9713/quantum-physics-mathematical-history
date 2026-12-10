# Counterterm absorption in nonsingular parameter coordinates

Root derivation; no independent-model acceptance claimed. This addresses the algebraic absorption step conditional on the finite cohomology classification and canonical transport. It supplies no QAP.

## Parameterization

Fix g≠0. Write the connection A=gW and rescale the ghost to C=gc. In these coordinates the BRST transformations of A,C and the scalar are independent of g. Rescale their sources by the inverse field-coordinate map so that the source pairing is unchanged. Let ρ=φ·φ=2Φ†Φ and use independent parameters g,λ,μ²,Λ:

    S_inv=∫[-F(A)²/(4g²) + (D_A φ)²/2
             -λρ²/4 + μ²ρ/2 -Λ].

The broken classical point is μ²=λv² with λ>0 and v>0; Λ is an independently adjustable vacuum coefficient. Gauge-fixing terms may depend on parameters through Ψ. Their parameter variations are BRST-exact because the pre-gauge differential in these connection coordinates is parameter-independent. For this statement, hold the coordinate/source pairing fixed when differentiating.

## Four derivatives

At fixed A,φ,C and sources, the invariant derivatives are

    ∂g S_inv = ∫ F(A)²/(2g³),
    ∂λ S_inv = -∫ρ²/4,
    ∂μ² S_inv = ∫ρ/2,
    ∂Λ S_inv = -∫1.

Consequently an invariant representative

    ∫[a_F F(A)² + a_4 ρ² + a_m v²ρ + a_0 v⁴]

is produced exactly to first order by

    δg=2g³ a_F,   δλ=-4a_4,
    δμ²=2v² a_m, δΛ=-v⁴ a_0.

These changes use no inverse λ or v. If desired, all a's carry the chosen loop order ℏ^n. Quadratic errors in the changes start at ℏ^(2n) and are treated in later orders.

The BRST-exact remainder B_Σ R is an infinitesimal local canonical change. In the full canonical coordinates the local functional R has ghost number -1 and odd parity. With the convention X_R=(R,.), its action variation is (R,Σ)=-(Σ,R)=-B_Σ R on the pre-gauge full BV action; choose generator -R to add +B_Σ R. Transport to the reduced gauge-fixed algebra using T, including the nonminimal pair as specified in the transport proof. This is a formal local canonical redefinition; an arbitrary R need not preserve a selected linear gauge, gauge-fixing equation or antighost normalization. Those auxiliary identities require separate normalization conditions and compatible primitives. No preservation of those extra conditions is inferred.

## Why broken coordinates need care

If one eliminates μ² in favor of v, the Jacobian is

    δμ²=v² δλ+2λv δv.

For λv≠0,

    δv=(δμ²-v²δλ)/(2λv).

Thus arbitrary independent mass and quartic changes in (μ²,λ) need not be polynomial changes in (v,λ) over a coefficient ring forbidding 1/λ and 1/v. A physical choice of fixed positive λ,v permits local analytic coordinates there, but that is a different coefficient assumption. At λ=0 or v=0 this coordinate inversion fails. Keeping μ²,λ,Λ independent avoids the singular inversion.

This distinction prevents the finite polynomial cohomology calculation from being silently promoted to a polynomial parameter-redefinition theorem in singular broken coordinates.

## Conditional loop-order induction

Suppose a renormalization prescription has supplied a local first Slavnov breaking Δ_n of ghost number one and cohomological dimension ≤4, and the graded consistency identity yields B_Σ Δ_n=0 modulo d. The transported H¹ result then gives Δ_n=B_Σ C_n modulo d, with C_n ghost zero of dimension ≤4. For Γ'=Γ-ℏ^n C_n, Taylor expansion of the quadratic Slavnov functional gives

    S(Γ')=S(Γ)-ℏ^n B_Σ C_n+O(ℏ^(n+1))
          =O(ℏ^(n+1)).

Here Γ-Σ=O(ℏ); replacing B_Γ by B_Σ in the order-n term changes only higher orders. The quadratic term in the correction is O(ℏ^(2n)), and 2n≥n+1 for n≥1.

Two choices of C_n differ by a B_Σ-closed density. Conditional H⁰ classifies that difference into the four invariant representatives above and a B_Σ-exact term. The displayed parameter and canonical changes therefore absorb it in the enlarged parameter family, subject to any additional normalization identities being separately maintained.

This argument is complete as an algebraic CONDITIONAL induction. It assumes, rather than proves, the actual scheme's QAP/locality, covariance and consistency hypotheses. It neither identifies causal and B12 subtraction schemes nor constructs a nonperturbative theory.
