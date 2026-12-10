# Planck 1923 fluctuation papers — independent reconstruction (Luna)

Status: author-side derivation note; no independent reviewer has checked this reconstruction. The two adjacent Planck papers are distinct: the classical superposition calculation (*Die Energieschwankungen bei der Superposition periodischer Schwingungen*, pp.350–354) and the quantum-statistical calculation (*Bemerkung zur Quantenstatistik der Energieschwankungen*, pp.355–358). The Academy meeting record dated 13 December 1923 lists them separately and characterizes the first as equal-amplitude, nearly equal-period sinusoidal waves and the second as the quantum-statistical energy fluctuation law for arbitrary degrees of freedom.

## Source scope

Google Books original-volume view: p.350 title/opening page visually inspected; accessible OCR segments covering printed pp.350–358 opened and read, with equations often represented as missing image blocks. Page images p.354 and p.357 were visually inspected in this author pass. Page 354 visibly contains Planck's similarity substitution and final large-number law, equations (18)–(23); page 357 visibly prints the second paper's variance equation and large-N setup. Earlier source-log inspection notes cover targeted original page images for pp.350–358. This is not a complete page-by-page visual inspection or diplomatic transcription. The BHL item 340914 PDF acquisition attempt returned a Cloudflare block page; no article content was acquired from BHL and that path is not to be retried.

## I. Classical superposition paper

Let p nearly monochromatic sinusoidal waves have equal energy ε and phases φ_j(t). With a common carrier factored out, their complex amplitude is A=√ε Σ_j exp(iφ_j), so the instantaneous resultant energy is E=|A|². Planck's statistical/time law requires the relative phases to explore their ranges. A sufficient modern ensemble condition is independent uniform phases; a sufficient long-time condition is rational independence of the small frequency offsets. Neither condition follows merely from the phrase “small random frequency differences,” so any modern use must state which averaging measure is meant.

For p=1, E=ε with probability one. For p=2, relative phase φ is uniform on [0,π] after identifying the duplicate phases that give the same E, and
E=2ε+2ε cos φ=4ε cos²(φ/2).
Since |dE/dφ|=√(E(4ε−E)), change of variables gives
W₂(E)=1/[π√(E(4ε−E))], 0<E<4ε,
and W₂=0 outside. Normalization follows from ∫₀^{4ε}dE/√(E(4ε−E))=π. The integrable endpoint divergences make extreme energies more probable than energies near 2ε. This equation is a classical interference/time-sampling law; it is not photon counting.

Adding one independent wave of energy ε to a p-wave resultant of energy E′ gives
E=E′+ε+2√(εE′) cos φ.
With φ uniform on [0,π], the conditional density is
K(E|E′)=1/[π√((E₊−E)(E−E₋))],
where E₊=(√E′+√ε)² and E₋=(√E′−√ε)², for E₋<E<E₊. Therefore the exact recursive law is
W_{p+1}(E)=∫ W_p(E′)K(E|E′)dE′,
with integration over E′ for which E₋<E<E₊ and 0≤E′≤p²ε. For E′>0 this kernel is normalized in E; at E′=0 the phase does not affect the result and the conditional law is the point mass δ(E−ε). The p=1 initial law is likewise δ(E−ε). Planck develops a reduction formula from this interference step; for p=3 it produces elliptic-integral expressions, illustrating why a closed form for general finite p is cumbersome.

Under independent uniform phases, E=εp+2εΣ_{j<k}cos(φ_j−φ_k). The cross terms have zero mean. Distinct pair terms have zero covariance after averaging over the independent phases, while each cos² term has mean 1/2. Hence
E[E]=pε,
Var(E)=4ε²·binom(p,2)·(1/2)=p(p−1)ε².
This exact moment check gives relative variance (p−1)/p; the mean alone does not specify the finite-p distribution.

For large p, the two components of A are sums of independent centered bounded random variables with variance pε/2 each. The two-dimensional central limit theorem gives an isotropic Gaussian amplitude after division by √(pε/2). Continuous mapping therefore proves the weak, scaled-energy limit
E/(pε) ⇒ Exp(1).
Its limiting exponential density is exp(−z) for z≥0. Equivalently, the corresponding large-p density approximation is W_p(E)≈(1/(pε))exp[−E/(pε)] when a density/local-limit approximation is justified; the central limit theorem alone does not prove pointwise convergence of W_p. With mean energy Ē=pε this is the form visible in Planck's concluding equation (23), modulo his notation. The limiting variance is Ē², consistent with the exact p(p−1)ε² to leading order. The Gaussian limit is for the two amplitude components; the energy itself has an exponential, not a Gaussian, limiting law after scaling by its mean. Planck's page-354 differential-equation route is source text; this central-limit derivation is an independent modern weak-limit check, not a transcription of Planck's proof.

## II. Quantum-statistical fluctuation paper

Let ε=hν and take an oscillator energy E_r=rε, r=0,1,…. Write x=Ē₁/ε for its mean energy in quantum units. The geometric law
Pr(r)=(1/(1+x))(x/(1+x))^r
is normalized and has mean x and variance x(1+x). In canonical notation x=(exp(βε)−1)⁻¹, so the adjacent-level ratio is exp(−βε). This construction is consistent with Planck's first quantum-theory oscillator weights; the physical hypothesis is a discrete equally spaced spectrum and a canonical/geometric oscillator distribution.

For N independent identical oscillators, the total quantum number P=Σ_i r_i has
Pr(P)=binom(P+N−1,N−1)(1−q)^N q^P, q=x/(1+x).
The binomial coefficient counts weak compositions of P into N nonnegative oscillator occupations. The normalized distribution is negative binomial. Its moment-generating function is [(1−q)/(1−q e^t)]^N; differentiating its logarithm gives E[P]=Nx and Var(P)=Nx(1+x). Thus, with total mean energy Ē=Nεx,
Var(E)=ε²Nx(1+x)=εĒ+Ē²/N.
The p.357 original page visibly prints this as Q=hνĒ+Ē²/N. The first term is linear in the mean energy; the second scales quadratically with mean energy per degree of freedom. Do not confuse N, the oscillator count, with the number of modes in a radiation volume until the source's identification and normalization are explicitly established.

At N=1, the negative-binomial law reduces to the geometric oscillator law, giving the one-degree-of-freedom result attributed in Planck's note to von Laue. At large N with fixed x>0, the iid central limit theorem gives
(P−Nx)/√(Nx(1+x)) ⇒ Normal(0,1).
Therefore the coarse-grained total-energy distribution near its mean is Gaussian with variance Q above. Since the exact finite-N law is supported on E=Pε, a continuous density is only a continuum approximation/coarse-graining. The mean is Nxε. For N=1 the mode is P=0; for N>1, floor((N−1)x) is a mode, with a second adjacent mode when (N−1)x is a positive integer. Every mode lies below the mean Nx for x>0. These calculations reproduce the source's finite-N fluctuation law and its macroscopic Gaussian limit without equating the finite-N discrete mass function to a continuous density.

Planck explicitly says the N=1 case agrees with von Laue and the many-degree limit with Einstein; he cites Einstein's 1909 paper and corrects a sign in its final exponent. Before writing a historical comparison, independently inspect the cited Einstein and von Laue equations in their own versions and reconcile the meaning of N, radiation-volume normalization, and coarse-graining. The current derivation establishes Planck's oscillator model algebra, not priority over Einstein/von Laue nor equivalence to a modern photon-number measurement.

## Remaining source and proof obligations

- Visually inspect all original page images pp.350–358 and compare each OCR-rendered equation, especially the reduction formula on pp.351–354, second-paper occupation multiplicity and normalization on pp.355–356, and Stirling/local-limit steps on p.357–358. The present view had image blocks in the accessible OCR; equations not visually transcribed remain source-check obligations.
- Reconstruct Planck's equations (7)–(23) on p.354 in his own symbols and assumptions; compare to the phasor CLT proof above, and identify where his asymptotic truncation is controlled or only formal.
- Derive the finite-N negative-binomial law equation-by-equation against Planck's eqs.(1)–(11); verify the Stirling expansion and the exact scaling limit from the displayed source.
- Read Einstein 1909 and von Laue primary cited passages; establish historical equation correspondence and the correction Planck flags. Do not convert agreement of formulas into an unqualified priority claim.
- Keep the two 1923 papers distinct in bibliography, history and chapter structure. The first is classical wave interference; the second imports quantum oscillator occupation statistics.
