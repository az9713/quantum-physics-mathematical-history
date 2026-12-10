# C61 derivative-free scalar BRST cohomology: a closed sector

**Terra research draft; independent review pending.** For the scalar-only SU(2) doublet model in C61, this note classifies one small, explicitly delimited ghost-number-zero sector. It is not the source-extended local counterterm stability theorem.

## Claim

Let Φ be one complex SU(2) doublet, equivalently four real scalar coordinates, with conjugates imposed in the usual real polynomial algebra. Let c^a be independent Grassmann-odd ghosts of ghost number +1. On the polynomial algebra in Φ, Φ† and c, with no derivatives, antifields, antighosts or b, define sΦ=ig c^aT_aΦ, sΦ†=−ig Φ†T_a c^a, with g≠0 and the usual nilpotent ghost transformation. At ghost number zero, H⁰(s) is exactly the polynomial algebra R[Φ†Φ] (complex coefficients give C[Φ†Φ]). With scalar canonical dimension one, the derivative-free Lorentz-scalar representatives of dimension at most four are a+b Φ†Φ+c(Φ†Φ)², with dimensionful coefficients where needed.

## Proof

Because the algebra contains only nonnegative-ghost-number generators, a ghost-number-zero polynomial f contains no ghosts, and no ghost-number-minus-one polynomial exists in this restricted algebra. Thus f represents a class exactly when sf=0, and there are no nonzero exact elements at this ghost number. The coefficients of the independent ghosts c^a in sf are the three infinitesimal SU(2) variations of f. Since g≠0 and SU(2) is connected, sf=0 if and only if f is invariant under SU(2).

For Φ=(z₁,z₂) with r²=|z₁|²+|z₂|²>0, the matrix

U=(1/r) [[conj(z₁),conj(z₂)], [−z₂,z₁]]

is in SU(2) and sends Φ to (r,0). Thus SU(2) acts transitively on each sphere r=constant. Any invariant polynomial f is therefore determined by its value p(r)=f(r,0), with the remaining real coordinates zero. The group element −I sends (r,0) to (−r,0); hence p is an even one-variable polynomial and p(r)=P(r²) for a polynomial P. It follows that f(Φ)=P(Φ†Φ) for every Φ≠0, and by polynomial continuity also at Φ=0. Conversely Φ†Φ is SU(2) invariant, so every polynomial P(Φ†Φ) is BRST closed. The dimension bound leaves powers 0,1,2. □

The shifted coordinates h,χ used in the broken phase are related to Φ by an invertible affine polynomial change with the fixed vacuum parameter v; the same classification applies when the full shifted BRST transformations are used, rather than retaining only their linear terms.

## Boundary

This is ordinary H⁰(s) on a derivative-free minimal scalar/ghost algebra. It neither classifies H⁰(s|d) with gauge fields, derivatives and external sources, nor establishes equation-of-motion equivalence, source-dependent field redefinitions, gauge-fixing stability, UV locality, anomaly absence, or the all-orders theorem. In the enlarged nonminimal algebra the separately reviewed doublet lemma removes c̄,b under its explicit off-shell assumptions, but does not by itself control the omitted derivative, vector, or source sectors.
