# C70-S03 proof notes — free heterotic torus block

## Scope and dependency boundary

This supplement derives the one-loop torus trace of the free, light-cone heterotic world-sheet theory in a flat ten-dimensional background compactified on a fixed rank-16 even unimodular momentum lattice. It derives the RNS GSO spin-structure combination, its modular transformations, physical level matching and the massless multiplets. It does not establish an interacting string S-matrix, higher-genus modular invariance, anomaly cancellation, or nonperturbative existence.

The rank-16 lattice classification and free chiral-current construction are supplied by the separately reviewed C70-S02 result at raw SHA-256 `4024837ad6ea1c747418e859f84c2d423c765fbf05b96da98373eb6b249de424`; only the facts “rank 16, positive definite, even, unimodular” and “480 norm-two vectors” are used here. Since navigation reconciliation is pending, this is a scientific dependency pointer, not a claim about a navigation-stripped hash.

## Conventions

Let `q=exp(2 pi i tau)`, `Im(tau)>0`, and `eta(tau)=q^(1/24) product_{n>=1}(1-q^n)`. Define `theta_3=sum_n q^(n^2/2)`, `theta_4=sum_n (-1)^n q^(n^2/2)`, `theta_2=sum_n q^((n+1/2)^2/2)`. The SO(8) characters are

`O8=(theta_3^4+theta_4^4)/(2 eta^4)`, `V8=(theta_3^4-theta_4^4)/(2 eta^4)`, and `S8=C8=theta_2^4/(2 eta^4)` as functions; S and C remain distinct labels for the two inequivalent spinor representations even though their uninserted characters coincide.

The internal lattice theta series is `Theta_Lambda=sum_{lambda in Lambda} q^(lambda^2/2)`. The eight common transverse bosons contribute `tau_2^(-4)|eta|^(-16)`; the sixteen left-moving compact chiral bosons contribute `Theta_Lambda/eta^16`; right-moving fermions are antiholomorphic. The torus vacuum supertrace has a minus sign for spacetime fermions.

## Theta duplication identity (full proof)

For `Im(tau)>0`, all double sums below converge absolutely, so changing integer variables and regrouping are legitimate. Put `a=theta_3(2 tau)` and `b=theta_2(2 tau)`. In `theta_3(tau)^2`, sum over `m,n in Z` and set `u=m+n`, `v=m-n`. The image consists exactly of integer pairs with `u,v` of the same parity, and `m^2+n^2=(u^2+v^2)/2`; separating both even from both odd gives `theta_3(tau)^2=a^2+b^2`. In `theta_4(tau)^2`, the sign is `(-1)^(m+n)=(-1)^u`; the even-even sector is positive and the odd-odd sector negative, so `theta_4(tau)^2=a^2-b^2`.

For `theta_2(tau)^2`, write `r=2m+1`, `s=2n+1`; the exponent is `(r^2+s^2)/8`. The variables `u=(r+s)/2`, `v=(r-s)/2` are integers of opposite parity. The two sectors (u even, v odd) and (u odd, v even) are exchanged by u↔v, hence contribute equally. Their sum is `2 theta_3(2 tau) theta_2(2 tau)=2ab`. Therefore

`theta_3^4-theta_4^4=(a^2+b^2)^2-(a^2-b^2)^2=4a^2b^2=theta_2^4`.

This proves Jacobi’s abstruse identity in the stated convention, and hence `V8-S8=0`. It is a vanishing supersymmetric vacuum supertrace, not the absence of physical states.

## Modular transformations

Poisson summation applied to the three Gaussian theta series yields `theta_3(-1/tau)=(-i tau)^(1/2) theta_3(tau)`, `theta_2(-1/tau)=(-i tau)^(1/2) theta_4(tau)`, and `theta_4(-1/tau)=(-i tau)^(1/2) theta_2(tau)`. The square root is the analytic branch positive at `tau=i`. Under `T:tau->tau+1`, direct termwise phase evaluation gives `theta_3<->theta_4` and `theta_2->exp(i pi/4)theta_2`.

The Jacobi triple-product formula, in the product convention above, gives
`theta_2 theta_3 theta_4=2 eta^3`. Combining this identity with the three Poisson formulas shows that `eta(-1/tau)^3=(-i tau)^(3/2)eta(tau)^3`; the possible cube-root constant is fixed to 1 at `tau=i` by positivity. The product definition gives `eta(tau+1)=exp(i pi/12)eta(tau)`. The triple-product formula is used only to establish this eta multiplier; the Jacobi identity needed for the GSO cancellation was proved above by a direct double-sum argument.

The spin characters transform as follows:

| Character | S: tau -> -1/tau | T: tau -> tau+1 |
|---|---|---|
| O8 | (O8+V8+S8+C8)/2 | exp(-i pi/3) O8 |
| V8 | (O8+V8-S8-C8)/2 | exp(2 i pi/3) V8 |
| S8 | (O8-V8+S8-C8)/2 | exp(2 i pi/3) S8 |
| C8 | (O8-V8-S8+C8)/2 | exp(2 i pi/3) C8 |

The NS trace with eight real fermions has unprojected factor `q^(-1/6) product_(n>=1)(1+q^(n-1/2))^8`; inserting `(-1)^F` changes each plus to a minus. The product formulas identify these with `theta3^4/eta^4` and `theta4^4/eta^4`. The odd-parity projector `(1-(-1)^F)/2` gives V8. In the R sector, the zero modes give a 16-dimensional Clifford module. On the full Fock space the parity projector is `(1±Gamma_* (-1)^Fosc)/2`, correlating zero-mode chirality with oscillator parity. Its trace is the plus/minus theta1 product; at zero fugacity that insertion vanishes because `tr Gamma_*=0`, leaving projected trace `theta2^4/(2 eta^4)`, namely S8 or C8. This establishes the GSO oscillator traces and the correlation for excited Ramond states.

For the modular table, retain four Cartan fugacities for the four complex fermion pairs. The refined definitions replace each fourth power by a product over four theta functions with argument `z_j`; S8 and C8 use respectively the plus and minus of the theta1 product with the theta2 product. They are independent at generic fugacity and coincide only after setting fugacity to zero. Under S the arguments transform as `z_j/tau` and all four characters share the automorphy factor `exp(i pi sum(z_j^2)/tau)`. Poisson summation with linear sources and the theta-characteristic phase laws give the four-by-four mixing table after that common factor is removed. Thus the unrefined functions alone are not used to invert a singular character basis. It follows that `V8-S8` is an eigenvector of the S mixing matrix and gets phase `exp(2 i pi/3)` under T. The right-moving conjugate has the conjugate T phase.

For an even unimodular rank-16 lattice, Poisson summation gives `Theta_Lambda(-1/tau)=(-i tau)^8 Theta_Lambda(tau)` and evenness gives `Theta_Lambda(tau+1)=Theta_Lambda(tau)`. Since eta^16 has the same S weight-eight factor, `Theta_Lambda/eta^16` is S-invariant. Under T it has phase `exp(-4 i pi/3)`. The noncompact factor `tau_2^-4 |eta|^-16` is S-invariant because `tau_2` transforms to `tau_2/|tau|^2` and `|eta|` to `|tau|^(1/2)|eta|`; it is also T-invariant. The two T phases multiply to `exp(-4 i pi/3) exp(-2 i pi/3)=1`. The modular measure `d^2 tau/tau_2^2` is invariant by the Jacobian of a fractional-linear transformation. These are the transformations of the free torus integrand, before using its pointwise zero from Jacobi’s identity.

## Free torus trace

With the light-cone gauge already imposed, the eight noncompact transverse boson zero modes give `tau_2^-4` per unit noncompact volume and their nonzero modes give `|eta|^-16`. A chiral boson of momentum lambda has ground conformal weight `lambda^2/2`; summing its allowed momenta gives `Theta_Lambda`, while its oscillator trace gives `eta^-1`. Thus the internal sector is `Theta_Lambda/eta^16`. The right-moving eight real fermions have four complex pairs. For antiperiodic (NS) boundary conditions, their projected oscillator trace is V8; for periodic (R) conditions, the zero-mode Clifford module has two chiral eight-dimensional pieces S8 and C8. The modularly compatible chiral GSO choice is V8-S8 (or the parity-conjugate choice V8-C8); the latter swaps spacetime chirality but has the same character. The relative minus is spacetime fermion statistics in the vacuum loop, not a negative state multiplicity.

In the stated normalization the integrand is

`Z_torus(tau)=tau_2^(-4) |eta|^(-16) [Theta_Lambda(tau)/eta(tau)^16] overline[V8(tau)-S8(tau)]`.

Overall constants and the noncompact target-space volume are suppressed. There is no separate bc determinant because light-cone gauge has removed longitudinal coordinates and their gauge redundancy; this formula is not a covariant-gauge ghost determinant calculation. The modular-invariant one-loop vacuum amplitude, when defined with an infrared prescription for the noncompact modulus integral, is proportional to `integral_F d^2tau/tau_2^2 Z_torus`. The pointwise zero means this supersymmetric vacuum amplitude vanishes; it does not make the state space empty and does not prove an all-genus result.

## GSO projection and level matching

In the NS sector, the fermion vacuum has oscillator level zero and intercept 1/2, hence `N_R=-1/2`. The GSO projection keeps states with odd NS fermion number, so it removes that vacuum and retains the first states `psi^i_{-1/2}|0>`, whose unshifted level is 1/2 and whose shifted `N_R` is zero. More generally every retained NS level is nonnegative. In the R sector, eight real zero modes obey a Euclidean Clifford algebra and generate 16 states; fixing one chirality halves this to 8, and the Ramond intercept is zero, so its ground has `N_R=0`. This is the light-cone free spectrum; no statement about spacetime anomalies is being inferred from the projection alone.

Write `N_L` for the nonnegative integer left oscillator number, `p in Lambda` for internal momentum, and `N_R` for the right oscillator level after subtracting the NS intercept (R has zero intercept). The left and right mass-shell equations in GMR’s `alpha'=1/2` normalization are equivalently

`alpha' M^2/4 = N_R = N_L - 1 + p^2/2`.

The equality of the two chiral zero-mode constraints is level matching. It implies `alpha'M^2=4N_R>=0`. The even positive lattice makes `p^2/2` a nonnegative integer. The GSO-projected right spectrum has `N_R>=0`, so there is no tachyon in this selected free spectrum. This conclusion depends jointly on the GSO projection and positive internal metric; it is not deduced from modular invariance alone.

For a massless state `N_R=0`, the left equation is `N_L-1+p^2/2=0`. Positivity and evenness leave exactly two possibilities: `p=0,N_L=1`, or `p^2=2,N_L=0`. At `p=0,N_L=1`, eight common transverse oscillators and sixteen internal Cartan oscillators give 24 left states. At `p^2=2,N_L=0`, the reviewed rank-16 lattice result gives 480 root states. There are therefore `24+480=504` left bosonic states in this RNS organization; the 1985 Green–Schwarz letter organizes the same spectrum differently and reports 16 neutral plus 480 charged gauge vectors in its specific convention. For the standard ten-dimensional heterotic gauge interpretation, the 16 internal oscillators plus 480 roots form 496 gauge generators; the eight common transverse oscillators pair with the right NS vector to produce the 64 physical graviton/B-field/dilaton polarizations.

## Massless multiplet counts

The right NS GSO sector has 8 transverse vector polarizations. Tensoring its `8_v` with the common left `8_v` gives `8_v tensor 8_v = 35_v (symmetric traceless) + 28 (antisymmetric) + 1 (trace)`: dimensions are `8*9/2-1=35`, `8*7/2=28`, and `1`, summing to 64. These are the physical transverse polarizations of the graviton, two-form and dilaton. Tensoring `8_v` with the 496 internal gauge currents gives 3968 gauge-boson polarizations.

The R ground is one chiral spinor `8_s` (or `8_c` under the opposite GSO convention). The common left `8_v tensor 8_s` splits into a gamma-traceless vector-spinor of dimension `8*8-8=56` and a gamma trace of dimension 8; these are the 56 gravitino and 8 dilatino polarizations. The gamma map is onto because for any spinor chi, `gamma_i gamma_i chi=8 chi`, so its kernel has dimension 56. Pairing `8_s` with the 496 gauge currents gives 3968 gaugino polarizations. Bosons total `64+3968=4032`; fermions total `56+8+3968=4032`. This is a free, flat-background massless state count, not a derivation of the interacting supergravity action or anomaly cancellation.

## Historical/source boundary

The 1985 GMR PRL explicitly presents its Green–Schwarz/right-moving and bosonic/left-moving construction, the torus momentum/winding restriction, its source-normalized mass and level-matching equations, and the 16 neutral plus 480 charged massless-vector count. Its p. 504 says hexagon diagrams had not yet been calculated. This supplement’s RNS characters and explicit modular theta derivation are a modern free-world-sheet reconstruction and should not be attributed verbatim to that letter. The 1977 GSO publisher record establishes title, authors, publication data and abstract only; full article pages were not available through the ordinary access route, so no page-specific GSO claim is attributed to it.

