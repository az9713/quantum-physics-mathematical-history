# Point-support locality component: independent review

## Exact scope

I reviewed `book/research/b04-point-support-locality.md` at SHA-256 `e3a852675dacfe0e7b2b829e3cb77b8d9d99ddc46e9d3cfea0b424ce6d19f11f`. Bounded mathematical verdict: PASS for the distribution-theoretic implications stated in §§1–5. This does not prove that any Slavnov breaking is supported on a diagonal, that a scaling-degree-preserving extension exists, or that a particular forest prescription satisfies a Ward identity.

## Checks

1. **Compact finite order (PS.1).** Continuity of a distribution restricted to tests supported in fixed compact K gives a neighborhood controlled by finitely many test-function seminorms. Taking the largest derivative order and rescaling a nonzero test by its maximum seminorm yields the displayed estimate. Including the zeroth seminorm ensures the zero-seminorm case means the test is zero. No global finite-order bound is assumed.

2. **Point support gives a finite delta jet (PS.2–PS.5).** With χ fixed on a compact ball and equal to one near zero, (f-chi_epsilon f) vanishes near the support of u. If the M-jet of f vanishes, Taylor's theorem gives (partial^
u f(x)=O(|x|^{M+1-|
u|})). In each Leibniz term for (partial^eta(chi_epsilon f)), the cutoff derivative contributes (epsilon^{-|gamma|}) and the Taylor remainder contributes (epsilon^{M+1-|eta|+|gamma|}); for (|eta|le M) their product is (O(epsilon)). The compact finite-order bound then forces u(f)=0. Subtracting χ times the degree-M Taylor polynomial proves the representation and the ((-1)^{|alpha|}) coefficient sign. Testing on (chi x^eta/eta!) isolates each jet coefficient and establishes uniqueness.

3. **Scaling degree (PS.6–PS.9).** The dilation convention agrees with (u(lambda x)) for regular functions. It gives ((partial^alphadelta)_lambda=lambda^{-n-|alpha|}partial^alphadelta). A finite sum with maximal nonzero order m vanishes after multiplication by (lambda^omega) for (omega>n+m). A test (chi x^alpha/alpha!) for a maximal nonzero coefficient isolates that term, preventing cancellation at or below (n+m). Thus the exact scaling degree is (n+m), including the claimed endpoint behavior.

4. **Extension ambiguity (PS.10).** The difference of two extensions vanishes off the origin, hence has point support. For every (omega>s), both scaled extensions tend to zero, so their difference has scaling degree at most s. The delta-jet classification then gives uniqueness for s<n and derivative order at most (lfloor s-nfloor) for s≥n. The note correctly does not infer existence of an extension from this ambiguity argument.

5. **Fourier and total-diagonal interpretation.** Under (widehat f(p)=\int e^{-ipx}f(x)d^nx), the derivative of the delta transforms to ((ip)^alpha). For a translation-invariant numerical N-point coefficient, the total diagonal is the origin in the (d(N-1)) relative coordinates; if support on that diagonal and a scaling-degree bound have independently been proved, the delta-jet result gives a polynomial in the N−1 independent relative momenta of the stated degree. The support premise, translation invariance, field/source grading, and the physical breaking's degree still require separate derivations.

No source attribution is made or needed for this elementary mathematical component. It supplies a valid conditional locality step only after support and scaling-degree hypotheses are independently established.
