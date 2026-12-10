# Bose Eq. (6.9): exact finite addition-theorem coefficient

This note is an author derivation for later independent review. The held `ch15-s01.html` already proves the sphere addition theorem, Gegenbauer normalization and the source convention, but does not yet print the full coefficient-by-coefficient comparison below.

Put N=L+1, j=N−l−1, t=cosχ, t′=cosχ′, and γ the angle between the two three-dimensional directions. Decompose the S³ addition theorem by l and use the S² addition theorem. With h_{jl} from (15S.11),

    (N/(2π²)) C_{N−1}¹(cosΓ)
      = Σ_{l=0}^{N−1} [(2l+1)/(4π h_{jl})]
        (sinχ sinχ′)^l C_j^{l+1}(t) C_j^{l+1}(t′) P_l(cosγ),

where `cosΓ=cosχ cosχ′+sinχ sinχ′ cosγ`. Multiply by 2π²/N and substitute

    h_{jl}=π 2^(−2l−1)(N+l)!/[j! N(l!)²].

The coefficient in the standard C-polynomial convention is

    2^(2l) (2l+1)(l!)² (N−l−1)!/(N+l)!.

The source's generating function defines `C_j^{l+1}=2^j F_j^{l+1}`. Replacing each of the two C factors by `2^j F` multiplies this by `2^(2j)`; since `l+j=N−1`, the source coefficient is exactly

    2^[2(N−1)](2l+1)(l!)² (N−l−1)!/(N+l)!,

which matches the reprint p.267 Eq.(6.9) after its n is renamed l and its angle φ is the angle γ between the two S² directions. The finite sum is an identity for each fixed positive integer N; it is distinct from the undamped sum over N immediately before it, whose ordinary convergence is not established. The derivation uses a normalized S² addition theorem and the already derived S³ norm; no infinite series interchange is required for the finite identity.
