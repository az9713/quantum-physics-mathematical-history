# Helium-3 pairing: proof companion working notes

Status: **draft, not reviewed; source-bounded modern reconstruction.** This is a model calculation to support a possible supplement; it is not a transcription of Anderson–Morel 1961 or Anderson–Brinkman 1973, whose complete pages are not inspected. Their 1960 erratum, available publisher-indexed text, retracts the universal highest-m rule; see `corpus-anderson-terra-audit.md`. Use natural units and a spherical Fermi surface. No claim of rigorous existence of physical helium-3 is made.

## Fermionic pairing and spectrum

Let c(k,s) be fermionic annihilators and define Δ_ss'(k) as the coefficient of c†(k,s)c†(−k,s') in the mean-field pairing Hamiltonian. Anticommutation gives Δ(k)=−Δᵀ(−k). The spin-triplet matrix is Δ(k)=i[d(k)·σ]σ_y; each σ_i iσ_y is symmetric, so the Pauli condition demands d(−k)=−d(k). In a p-wave trial space write d_i(k)=Δ Σ_j A_ij k̂_j. The BdG matrix in a time-reversed Nambu basis has off-diagonal d·σ and its adjoint. Its squared quasiparticle energies are ξ²+|d|²±|i d×d*| because (d·σ)(d*·σ)=|d|²I+i(d×d*)·σ. Unitary states obey d×d*=0 and have doubly degenerate E=√(ξ²+|d|²).

Choose normalized BW d=Δ k̂ and ABM d=Δ √(3/2) ẑ(k̂_x+i k̂_y), so ⟨|d|²⟩=Δ² in either case. BW is isotropically gapped. ABM has point nodes at the two poles; with N_n(0) the total normal-state density of states, N(E)/N_n(0)=Re ⟨E/√(E²−Δ²f²)⟩ for E>0 and f²=3 sin²θ/2. Near either node sinθ≈θ and the allowed cap θ≤E/(Δ√(3/2)); the two caps contribute (1/2)·2·∫₀^{E/a} θdθ E/√(E²−a²θ²)=E²/a², a=Δ√(3/2), hence N(E)/N_n(0)=2E²/(3Δ²)+o(E²). This coefficient is under a constant normal DOS and the chosen normalization.

## Weak-coupling variational comparison at zero temperature

Assume a separable interaction of the same coupling λ>0 and cutoff Ω for each normalized trial form f, constant density of states, a unitary state, and Δ≪Ω. The gap equation is 1/λ=⟨f² asinh(Ω/(Δ f))⟩ = ln(2Ω/Δ)−⟨f² ln f⟩+o(1), using ⟨f²⟩=1. Thus Δ=2Ω exp[−1/λ−⟨f² ln f⟩](1+o(1)); the condensation energy is −N_n(0)Δ²/4 in the convention where N_n(0) is the two-spin normal DOS and the gap-equation λ is chosen consistently. For BW f=1. For ABM f²=(3/2)(1−u²), u=cosθ: ⟨f² ln f²⟩=ln(3/2)+ψ(2)−ψ(5/2)=ln(3/2)+2ln2−5/3. This follows by differentiating ∫₋₁¹(1−u²)^a du = B(1/2,a+1) at a=1. Hence Δ_ABM²/Δ_BW²=exp[−ln(3/2)−2ln2+5/3]=e^(5/3)/6≈0.8824, and BW has lower weak-coupling energy in this restricted comparison. Check the factor of two in the condensation-energy convention and all asymptotic remainders independently before publication; these statements do not compare arbitrary nonunitary states or prove the stable phase of interacting helium-3.

## Remaining work

Derive the regulated grand potential and gap equation including spin and cutoff normalization, demonstrate stationarity and cancellation rather than quote the condensation-energy expression, derive the exact angular integral and its error, show the density-of-states integral and finite-E regime, and produce examples. A possible spin-fluctuation feedback correction must be formulated as an explicitly conditional perturbation to the model free energies; selection of ABM requires a correction larger than the computed weak-coupling energy difference, and no physical coefficient or QCD analogy may be asserted without proof. Inspect the 1961 and 1973 full originals and 1960 erratum if lawful copies are found; otherwise retain access boundaries in the companion and its ledger. Prepare independently inspectable plots, solutions, browser and print checks, and seek Luna review.


## Regulated variational functional and coefficient check

Let ν be the normal DOS *per spin* at the Fermi surface; N_n(0)=2ν is the total. In a finite symmetric energy shell |ξ|≤Ω, replace the sum by ν∫dξ and suppose the normalized shape f(Ω_k) is fixed. With λ=νg, the grand-potential difference of a unitary, two-spin trial state is

    δΩ_f/volume = ν [Δ²/λ − 2⟨∫₀^Ω (√(ξ²+Δ²f²)−ξ)dξ⟩].

This explicitly includes both spin branches and ±ξ; Δ²/g is the mean-field interaction cost. Differentiation for Δ>0 gives Δ/λ=Δ⟨f² asinh(Ω/(Δ|f|))⟩. Its right side is continuous and strictly decreasing in Δ for f nonzero on a set of positive measure. At small Δ it diverges and at large Δ goes to zero, so the positive stationary point is unique for λ>0; the derivative is negative below and positive above it. Thus it minimizes this *one-amplitude trial functional*, not the full space of order parameters. The zero-gap value is 0. The elementary antiderivative is

    2∫₀^Ω [√(ξ²+x²)−ξ]dξ = Ω[√(Ω²+x²)−Ω]+x² asinh(Ω/x).

At the stationary point the asinh term cancels the interaction cost exactly. For normalized bounded f,

    δΩ_f/volume = −ν Ω⟨√(Ω²+Δ²f²)−Ω⟩
                   = −νΔ²/2 + O(νΔ⁴ ⟨f⁴⟩/Ω²).

The coefficient is therefore −N_n(0)Δ²/4, confirming the distinction between total and per-spin DOS. For f=0 the integrand's continuous limit is understood; f² ln|f| is integrable for the ABM point nodes. The asymptotic asinh expansion is uniform because f is bounded, while f² weights its logarithm. This controls the fixed-form BCS comparison at weak coupling, not strong-coupling helium-3.

## Finite-coupling energy comparison

For each f, stationary energy is −ν⟨b(Δ²f²)⟩, where b(x)=Ω(√(Ω²+x)−Ω) is strictly increasing. For BW the stationary gap satisfies 1/λ=asinh(Ω/Δ_B). For ABM, Jensen's inequality supplies a stronger result than the leading asymptote. Let y=f² and use the probability measure dP=y dΩ/(4π), normalized by ⟨y⟩=1. Define h(y)=asinh[Ω/(Δ√y)]. A direct derivative gives h''(y)=Ω(3Δ²y+2Ω²)/[4y²(Δ²y+Ω²)^(3/2)]>0 for y>0. Thus ⟨y h(y)⟩=E_P h(y)≥h(E_P y)=h(⟨y²⟩); this lower bound alone does not fix its comparison with h(1) since ⟨y²⟩>1. Do not infer a global BW/ABM inequality from Jensen on this weighted measure. The proven result above is the controlled Δ/Ω→0 asymptotic, with a positive leading energy gap; its sign persists for sufficiently small λ. A full fixed-cutoff comparison requires a separate valid bound or numerical study.

## Exact ABM density of states within the constant-DOS model

Let a=√(3/2)Δ and x=E/a>0. Starting with the normalized two-spin DOS formula above, use u=cosθ and the even integrand to obtain

    N_ABM(E)/N_n(0) = x ∫_{u_min}^1 du /√(u²+x²−1),
    u_min = √(1−x²) for 0<x<1, and u_min=0 for x>1.

For 0<x<1, integrate to get x arcosh[1/√(1−x²)]=x artanh(x). For x>1, integration yields x asinh[1/√(x²−1)]=x artanh(1/x). The expression has an integrable logarithmic singularity at x=1, and tends to one as x→∞ within the constant-DOS shell approximation. Since artanh x = x+x³/3+O(x⁵), the low-energy ratio is x²+x⁴/3+O(x⁶). The BW ratio is Re[E/√(E²−Δ²)] and vanishes for 0<E<Δ. Neither idealized singularity includes experimental broadening or interactions beyond this mean-field model.

## Hamiltonian-to-functional explanation for reviewer

For each k use Ψ_k=(c_k↑,c_k↓,c†_−k↓,−c†_−k↑)^T. The regulated quadratic ansatz is K_MF=(1/2)Σ_k Ψ†_k [[ξ_k I,d_k·σ],[d*_k·σ,−ξ_k I]] Ψ_k + C, with C chosen so Δ=0 is normal ordered and an added volume VΔ²/g. For a unitary d, the eigenvalues are ±E_k each twice. Subtracting the normal vacuum and accounting for Nambu doubling gives a zero-temperature energy shift −Σ_k(E_k−|ξ_k|), plus VΔ²/g. The k sum counts momentum states without a spin factor; replacing V^−1Σ_k by ν∫_{−Ω}^{Ω}dξ⟨·⟩ where ν is per-spin DOS yields (S54.2.6). One can supply this step in a successor if review requires an explicit Hamiltonian derivation; the current chapter states its finite regulated functional as a model assumption rather than claims an exact many-body identity.
