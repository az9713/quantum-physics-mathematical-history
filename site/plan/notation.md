# Notation contract — opening chapter and global conventions

This table is an active contract. Later chapters add their specialized symbols before drafting. Local symbols may be reused only with an explicit scope and a fresh definition. Symbols in planned future targets are not a completed book-wide notation audit.

| Symbol | Meaning | Type/domain | Units | Scope |
|---|---|---|---|---|
| c | Vacuum speed of light | positive constant | m s⁻¹ | book |
| h | Planck action constant | positive constant | J s | book |
| ℏ | h/(2π) | positive constant | J s | book |
| k_B | Boltzmann entropy constant | positive constant | J K⁻¹ | book |
| T | Absolute thermodynamic temperature | T>0 | K | thermal sections |
| ν | Ordinary frequency, not angular frequency | ν>0 | Hz | radiation sections |
| ω | Angular frequency 2πν | ω>0 | s⁻¹ | book |
| λ | Vacuum wavelength c/ν | λ>0 | m | radiation sections |
| ρ_ν | Energy density per unit ordinary frequency | nonnegative function | J m⁻³ Hz⁻¹ | C01 |
| ρ_λ | Energy density per unit wavelength | nonnegative function | J m⁻⁴ | C01 |
| U | Mean energy of one resonator, or explicitly assigned thermal mode excitation | U≥0 | J | C01 |
| S | Limiting entropy per resonator | real differentiable function for U>0 | J K⁻¹ | C01 |
| a,b | Positive constants in October entropy-curvature reconstruction | a>0,b>0 | a: J K⁻¹; b: J | C01.2 |
| N | Number of labeled resonators | positive integer | dimensionless | C01 counting |
| P | Number of indistinguishable energy elements | nonnegative integer | dimensionless | C01 counting |
| ε | Energy-element magnitude at fixed frequency | positive constant | J | C01 counting |
| n_i | Elements assigned to resonator i | nonnegative integer | dimensionless | C01 counting |
| W_N(P) | Exact number of admissible ordered occupation lists | positive integer | dimensionless | C01 counting |
| S_N | Defined statistical entropy k_B ln W_N(P) | real | J K⁻¹ | C01 counting |
| y_N,y | P/N and its limiting value | nonnegative real | dimensionless | C01 entropy limit |
| r_n | Remainder in logarithmic factorial integral bounds | real, 0≤r_n≤ln n | dimensionless | C01 asymptotics |
| R_N | Remainder in ln W_N(P) | real | dimensionless | C01 asymptotics |
| x | hν/(k_BT), or ε/(k_BT) before ε=hν is imposed | positive real | dimensionless | C01 limits/numerics |
| L,V | Periodic cube side and volume L³ | positive real | m, m³ | C01 mode reconstruction |
| bold n | Integer wave-vector label | element of Z³ | dimensionless | C01 mode reconstruction |
| bold k | Wave vector 2π bold n/L | element of R³ | m⁻¹ | wave sections |
| R | Lν/c, dimensionless radius in lattice counting | positive real | dimensionless | C01 mode counting only |
| M(R) | Number of integer lattice points in a radius-R ball | nonnegative integer | dimensionless | C01 mode counting |
| g(ν) | Limiting mode density per volume per frequency | nonnegative function | m⁻³ Hz⁻¹ | C01 |
| β | 1/(k_BT) | positive real | J⁻¹ | canonical statistical sections |
| q | exp(-βε) | 0<q<1 | dimensionless | C01 canonical reconstruction |
| Z | Canonical partition sum Σqⁿ | positive real | dimensionless | C01 canonical reconstruction |
| E_n | Model excitation level nε | nonnegative real | J | C01 canonical reconstruction |
| e_i,a_i | Channel emission power and absorptivity in a stated reciprocal exchange model | e_i≥0, 0<a_i≤1 | W, dimensionless | C01.1 |
| A,B | Constants in the historical Wien frequency-density recasting | positive real | A: J m⁻³ Hz⁻⁴; B: K Hz⁻¹ | C01.1 |
| bold e,bold b | Complex electric/magnetic plane-wave amplitudes | complex transverse vectors | V m⁻¹, T | C01.6 |
| bold r,t | Position and time in the plane-wave phase | R³, real | m, s | C01.6; t is separately the dimensionless scale factor in C01.5 |
| Q | Real sine/cosine vector-potential mode coefficient | real time function | normalization-dependent vector-potential units | C01.6 |
| a=√3/2 | Half diagonal of the unit lattice cube | positive real | dimensionless | C01.6 only; distinct from entropy constant a in C01.2 |
| cal N_L(ν) | Positive-frequency mode count up to ν | nonnegative integer | dimensionless | C01.6 |
| Ω | Ultraviolet frequency cutoff | positive real | Hz | C01.7 |
| p_n | Canonical probability of excitation level n | nonnegative, sum one | dimensionless | C01.8 |
| E_* | Constant level offset | real | J | C01.8 |
| Γ(m) | Integer factorial evaluation, Γ(m)=(m−1)! | positive integer m | dimensionless | C01 numerical check only |

Global relativistic convention proposed: η=diag(+1,-1,-1,-1), x⁰=ct, unless a chapter explicitly translates another convention. Hermitian Lie-algebra generators and D_μ=∂_μ-igA_μ will be the starting gauge convention; normalize each representation's traces before a calculation. These choices do not silently fix every future curvature, γ-matrix or Fourier sign convention; those are recorded before use.

All logarithms in C01 are natural logarithms of dimensionless arguments. Entropy references are chosen to give S(0)=0 for the counting model. No zero-point energy is included in the thermal excitation U; the quantum oscillator's spectrum is proved later rather than assumed here as established physics.

## C07 actions and slow deformation

These are scoped symbols; Ω here is a frequency profile, not the ultraviolet cutoff of C01. The chapter's generic attractive coupling κ equals K_Z in C06. Its orbital eccentricity ε_orb equals C06's ε. This translation is stated before the corresponding calculations.

| Symbol | Meaning | Domain/units | Scope |
|---|---|---|---|
| J, I | Oriented phase-space action ∮p dq and J/(2π) | J s | C07 |
| μ | Oscillator mass parameter; later the relative Coulomb reduced mass | positive, kg | C07 local models |
| ε in TeX varepsilon | Slow-deformation rate | positive dimensionless | C07.2 |
| Ω(s) | Positive C² frequency profile in slow time | s⁻¹ | C07.2 |
| S | Fixed slow-time interval length | positive, s | C07.2; not entropy |
| a(t) | ω̇/ω | s⁻¹ | C07.2; not Kepler semimajor axis |
| ω₋, ω₊ | Minimum and maximum of Ω on [0,S] | positive, s⁻¹ | C07.2 |
| K₁, K₂ | Maxima of absolute first and second slow-time derivatives | s⁻², s⁻³ | C07.2 |
| A₁, A₂ | Explicit derivative bound constants | s⁻¹, s⁻² | C07.2 |
| d, L, B, C | Positive phase-speed bounds, acceleration bound coefficient, dimensionless final error constant | s⁻¹, s⁻¹, s⁻², dimensionless | C07.2 only |
| z, θ | Complex scaled phase-space variable and unwrapped phase | (J s)½, dimensionless | C07.2 |
| κ | Full attractive Coulomb coupling K_Z of C06 | positive, J m | C07.3 |
| a, ε_orb | Kepler semimajor axis and orbital eccentricity | m, dimensionless [0,1) | C07.3 |
| L | Positive conserved planar angular momentum | J s | C07.3; not the phase-speed bound |
| J_r, J_φ | Radial and angular canonical periods | J s | C07.3 |
| n_r, ℓ, n | Old action integers, with n=n_r+ℓ | n_r≥0, ℓ≥1 | C07.3; not automatically modern wave-theory labels |
