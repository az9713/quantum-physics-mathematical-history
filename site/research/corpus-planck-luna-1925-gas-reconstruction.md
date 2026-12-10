# Planck 1925 monatomic-gas quantization — independent reconstruction (Luna)

Status: author-side reconstruction, not yet independently reviewed. Original page inspection in this author pass: p.50 phase-cell normalization, p.51 quantization-energy rule, p.54 weak-degeneracy equations, and p.57 Planck–Einstein comparison visually checked. Google Books accessible OCR segments covering printed pp.49–57 were opened; equations are represented by missing image blocks in places. This is not a page-by-page visual transcription. The source is Planck, “Zur Frage der Quantelung einatomiger Gase,” Sitzungsberichte der Preussischen Akademie der Wissenschaften, Physikalisch-Mathematische Klasse (1925), pp.49–57, meeting record 5 February 1925. Planck frames it as a generalization and simplification of an earlier gas theory, revisited after Stern–Gerlach results.

## 1. Phase-volume state count

For one molecule in a box of volume V with mass m, the phase-space volume with kinetic energy at most u is
Γ₁(u)=V ∫_{|p|²/(2m)≤u} d³p
= (4πV/3)(2mu)^{3/2}.
For N identical ideal molecules, with total potential energy neglected and each molecule's kinetic energy restricted to [0,u], the labeled phase volume is Γ₁(u)^N. Planck divides by N! for indistinguishability and counts one quantum cell per phase volume h^{3N}; his p.50 eq.(4) writes the resulting semiclassical phase-volume state-count approximation as
z_N(u)=Γ₁(u)^N/(h^{3N}N!).
This quotient is a phase-volume approximation to a state count, not generally an exact integer number of distinct states. The N! is the permutation correction; it must not be dropped or confused with later occupation statistics.

Planck's model then identifies this count with n^N for an effective one-molecule count/level parameter n and uses the thermodynamic Stirling approximation (N!)^{1/N}≈N/e. This is a counting prescription, not an identity between the indistinguishable N!-corrected ensemble and a literal set of N independent labeled one-molecule states. It gives
n≈(eV/(Nh³))(4π/3)(2mu)^{3/2}.
Solving for the energy boundary of the nth interval,
u_n^{(boundary)}=(h²/(2m))[3N/(4πeV)]^{2/3}n^{2/3}.
This is Planck's equation (8), with n a level/count index, N the number of gas molecules, and e Euler's number. The N! quotient and large-N Stirling approximation are essential to its coefficient.

## 2. The placement parameter and partition sum

Phase-volume counting fixes boundaries of energy intervals but does not fix where a discrete molecular energy lies inside each interval. Planck therefore chooses
u_n=C(n−α)^{2/3},  n=1,2,…,
C=(h²/(2m))[3N/(4πeV)]^{2/3},
with α a fixed offset between 0 and 1 (the source discusses the endpoints as limiting cases). For α=0 the lowest level has nonzero energy, producing a zero-point term; for α=1 the lowest level is zero. This choice is an additional model hypothesis. The state-counting argument alone does not select α.

Under Planck's initial assumption that each listed energy enters with unit statistical weight, define
Z₁(β,V,N)=Σ_{n=1}^∞ exp[−βC(n−α)^{2/3}],   Z_N=Z₁^N.
Then F=−NkT log Z₁, U=−N∂β log Z₁, and p=−(∂F/∂V)_{T,N}. Since C∝V^{−2/3}, differentiating each level gives ∂V u_n=−2u_n/(3V), hence
pV=(2/3)U.
This identity is exact within the assumed spectrum and canonical factorization. It does not validate the chosen spectrum physically.

## 3. Classical limit and the first finite-cell correction

Set σ=βC. For fixed 0≤α<1 and σ→0, a Mellin-transform expansion of the shifted sum gives
Z₁(σ,α)= (3√π/4)σ^{−3/2} +(α−1/2)+O(σ).
For 0≤α<1, use e^{−x}=(2πi)^{−1}∫Γ(s)x^{−s}ds to write
Z₁=(2πi)^{−1}∫Γ(s)σ^{−s}ζ(2s/3,1−α)ds.
Take the initial contour with Re(s)>3/2, where the Hurwitz series converges absolutely. For fixed 0≤α<1, use its standard vertical growth and the exponential decay of Γ(s) to shift past s=3/2, 0, −1, and −2, stopping on a line Re(s)=−2−δ for any fixed 0<δ<1. The Hurwitz pole at 2s/3=1 contributes (3/2)Γ(3/2)σ^{−3/2}=3√π σ^{−3/2}/4; the Γ poles at s=0, −1, and −2 contribute α−1/2, −σζ(−2/3,1−α), and (σ²/2)ζ(−4/3,1−α), respectively. Thus
Z₁=Aσ^{−3/2}+(α−1/2)−σζ(−2/3,1−α)+(σ²/2)ζ(−4/3,1−α)+R(σ),  A=3√π/4,
where the shifted-contour integral gives R(σ)=O(σ^{2+δ}) and, after one σ derivative, R′(σ)=O(σ^{1+δ}) as σ→0⁺. In particular these are O(σ²) and O(σ), respectively. This derivative control, not merely a bound on R, justifies differentiating the expansion to obtain the energy asymptotic.

At α=1, the n=1 term is the zero-energy state and must be separated before applying this representation: Z₁(σ,1)=1+Σ_{m=1}∞exp(−σm^{2/3}). Applying the same expansion to the m≥1 sum gives Aσ^{−3/2}+1/2−σζ(−2/3)+(σ²/2)ζ(−4/3)+R(σ), with the same O(σ^{2+δ}) and O(σ^{1+δ}) contour and derivative bounds. This handles the endpoint without assigning a Hurwitz-zeta series to a zero argument.

Writing A=3√π/4 and expanding log Z₁,
U/N=(3/2)kT[1−(α−1/2)σ^{3/2}/A+O(σ^{5/2})].
Substitution of C yields
U/N=(3/2)kT[1−(α−1/2)h³N/(eV(2πmkT)^{3/2})+O(σ^{5/2})].
The pressure correction follows from pV=2U/3. The leading term is the classical monatomic ideal-gas result; the first correction depends on the arbitrary α. In particular, α<1/2 increases U and p above the classical values, while α>1/2 lowers them. At α=1/2 this leading correction vanishes.

On original p.57 Planck compares the weak-degeneracy energy with Einstein's expression and states that the numerical-factor difference is largest at α=0 and vanishes near α=0.586. The reconstruction gives the equation's alpha-dependent coefficient and explains that the numerical match depends on choosing α; it is not fixed by phase volume alone. Exact transcription and normalization of the p.57 Einstein coefficient remain source-collation obligations until the corresponding Einstein primary equation is checked.

## 4. Flexibility left open by Planck himself

In §6 Planck explicitly revisits the assumption that each energy value has unit statistical weight. If the levels carry weights g_n, the one-particle sum becomes
Z₁=Σ g_n exp(−βu_n),
and the number of represented states below a boundary depends on the cumulative weights, not simply n. He says the high-temperature Stern–Tetrode form can be recovered more generally, that unit weights recover the earlier rule, and that the weights cannot be determined a priori. He then explores a further weight choice motivated by constant spacing in velocity. Thus both α and the level weights are additional model choices, and the paper itself exposes nonuniqueness in the phase-space quantization prescription.

Section 7 distinguishes Planck's independent-molecule construction from Einstein's different hypothesis of correlations between molecules occupying phase cells. Planck says empirical evidence must decide whether Einstein's hypothesis requires a radical change to molecular nature and dynamics. Do not retroactively identify Planck's α-model with Bose or Fermi occupation statistics.

## Open obligations

- Check every original p.49–57 equation image against the OCR, especially eqs.(2), (4), (7)–(12), (15)–(21), and §6's general-weight formulas; the current original-image checks cover only pp.50, 51, 54, 57.
- Independently derive all of Planck's low- and high-degeneracy asymptotics and reconcile the constant/first correction with his page equations. The Mellin expansion above is a modern derivation; it is not presented as Planck's route.
- Reconstruct the alternative §6 statistical-weight model and test its high-temperature Stern–Tetrode limit under its exact hypotheses.
- Inspect the 1924/25 Planck and Einstein antecedent gas papers, then compare the original Einstein dilute-gas equation with p.57; preserve authorship and model assumptions.
- Collate this Academy version with any separate or collected editions, and retain the independently logged distinction from Planck's 1925 entropy paper.
