# Independent mathematics review — Bridge B03

**Reviewed artifact:** book/bridges/b03.html  
**Exact SHA-256:** 615b4645db2335c34010278aa14d3a6d17c1694e820bafa531d24267daa9ad38  
**Reviewer:** Luna, independent model review  
**Disposition:** Mathematical derivations pass at the stated scope, with the Stone resolvent rate-scale clarification now resolved in the exact successor. No counterexample or substantive mathematical error was found.

## Scope and assumptions

I independently checked the symmetric range criterion, the interval momentum operator and every self-adjoint boundary extension, the Cayley construction of an unbounded spectral measure, both Stone directions, the full-line momentum and free Hamiltonian domains, the position multiplier, and all four worked solutions. The declared advanced baseline is used as stated: bounded-unitary spectral theorem and calculus, Riesz representation, L² completeness, dominated convergence/Fatou, Fourier–Plancherel and the H¹/H² Fourier characterizations, Fourier-series completeness, and one-dimensional Sobolev trace/integration by parts. This report does not certify those baseline theorems.

## Independent proof audit

### Symmetric range criterion

For symmetric A, the cross terms cancel and ||(A±i)ψ||²=||Aψ||²+||ψ||². When A is self-adjoint, it is closed, so this estimate makes the ranges closed; their orthogonal complements are ker(A*∓i), which vanish by the same estimate. Conversely, if both ranges are all of H, for y∈D(A*) choose x∈D(A) with (A+i)x=(A*+i)y. Then y−x∈ker(A*+i)=ran(A−i)⊥={0}, giving D(A*)=D(A) and equality of actions. The proof is correct with the chapter's conjugate-first inner-product convention.

### Interval momentum

The graph norm of −iℏd/dx on Cc∞(0,L) is equivalent to the H¹ norm, whose closure is H¹₀; the adjoint domain is H¹ by the weak-derivative characterization. For every κ>0, the deficiency equations have one-dimensional solution spaces spanned by exp(∓κx/ℏ), both square-integrable on the finite interval. The boundary form has the displayed sign and factor. The trace map is onto with kernel H¹₀, and the added inclusion argument is valid: any self-adjoint T extending Pmin satisfies T=T*⊂Pmin* by reversal of adjoint inclusion. Boundary subspaces are therefore classified by maximal isotropy of the form |uL|²−|u0|². Its maximal isotropic subspaces are exactly the lines (1,e^{iθ}), yielding all and only the stated quasi-periodic domains.

The eigenvalues p_n=ℏ(2πn+θ)/L and normalized eigenfunctions form a complete basis by unitary multiplication of the ordinary Fourier basis. For z outside that discrete set, (p_n−z)⁻¹ and p_n/(p_n−z) are bounded multipliers; the resolvent maps into the operator domain. This proves the asserted full spectrum and excludes continuous spectrum.

### Cayley construction of the unbounded spectral representation

For C=(A−i)(A+i)⁻¹, the range criterion makes both resolvents onto, the norm identity makes C isometric, and the onto property makes C unitary. I−C=2i(A+i)⁻¹ has range D(A) and zero kernel, so E_C({1})=0. The inverse Cayley map a(z)=i(1+z)/(1−z) is real on the unit circle minus 1 and satisfies a²+1=4/|1−z|².

If ψ=(I−C)η, functional calculus gives ∫(a²+1)dμψ=4||η||². Conversely, if ∫a²dμψ<∞, the truncated functions (1−z)⁻¹1{|a|≤R} applied to ψ are Cauchy; their limit η obeys (I−C)η=ψ. Thus ran(I−C) equals the square-integrability domain. The relation A(I−C)=i(I+C), with truncation, identifies the action as the unbounded spectral integral. The uniqueness argument correctly recovers (A+i)⁻¹ and C from any competing spectral measure, then invokes uniqueness of the bounded-unitary PVM and the one-to-one Cayley map.

### Stone correspondence

In the forward direction, spectral calculus gives a unitary group and dominated convergence gives strong continuity. On D(H), the difference quotient is dominated by |λ|/ℏ and converges to −iHψ/ℏ; conversely, Fatou applied to the spectral norm formula forces ∫λ²dμψ<∞ whenever the norm derivative exists. Thus the derivative domain is exactly D(H).

For a strongly continuous group, the two Bochner integrals Rλ± converge by the unitary norm bound. The displayed changes of variables give, for two-sided h→0, G Rλ+=λRλ+−I and G Rλ−=I−λRλ−. Each R maps H into D(G), so ran(λ∓G)=H. The approximate-identity estimate λRλ+ψ→ψ proves density. Differentiating unitarity gives skew-symmetry of G; A=−iG is symmetric. The range criterion then gives self-adjointness. Group invariance of D(G), together with differentiating V(−t)U(t)ψ on D(G), proves the reconstructed spectral group equals U(t); the norm-derivative characterization proves uniqueness. Signs agree with U(t)=exp(−itH/ℏ), G=−iH/ℏ, and H=iℏG.

The proof establishes the required ranges for every λ>0. Because §2 presents the abstract criterion in dimensionless form but §5 specializes to λ=1 for a time generator, I asked the author to state a fixed rate scale λ₀ and apply the criterion to A/λ₀ (equivalently use ran(A±iλ₀)=H), or explicitly declare the group parameter dimensionless. This precision repair is now present and independently checked in the successor.

### Full-line multipliers, position, and solutions

The real maximal-multiplier adjoint argument is valid: testing on sets where |f|≤n identifies the adjoint vector with fη and forces fη∈L². Fourier conjugation therefore gives P on H¹ and P²/2m on H², with the correct composed domain; k²ψ̂∈L² and ψ̂∈L² imply kψ̂∈L². The multiplier exp(−iℏk²t/(2m)) is unitary on all L² and has the Schrödinger norm derivative on H². The added X domain and indicator spectral projections are the maximal real multiplication construction; their PVM and probability formula are correct. The commutator is correctly restricted to the common invariant Schwartz domain.

All four worked solutions follow: the Dirichlet momentum is symmetric but not self-adjoint; Pθ has the stated spectrum and twisted translation group; C/(1+k²) belongs to D(P) but not D(H₀), while still evolving unitarily; and an energy eigenvector has spectral measure δE and the stated Born probabilities.

## Source and scope limits

The proof is explicitly a modern derivation from the declared baseline, not a reconstruction of Stone's historical argument. The bibliographic metadata for Stone's 1932 paper, Annals of Mathematics 33(3), 643–648, DOI 10.2307/1968538, matches the JSTOR issue record. I did not collate the original technical pages; the report therefore does not certify historical priority, original-domain conventions, or the von Neumann source trail. No interacting-field, gauge-constraint, or general unbounded-extension theorem is claimed.

## Pending transfer

The reviewed predecessor and successor both include the repaired “all extensions” inclusion proof and the full position multiplier domain. The final bounded mathematical verdict is bound to the exact successor hash above; no manuscript edits were made by this reviewer.

## Final transfer: rate-scale clarification

**Successor reviewed:** `book/bridges/b03.html` at SHA-256 `615b4645db2335c34010278aa14d3a6d17c1694e820bafa531d24267daaa9ad38`. The preserved predecessor `book/research/b03-freeze-93fca99d.html` remains `93fca99d36ae9237e0ee38a32b7b29ac9c27708dfb9128d243b57da61591747c`; the exact patch `book/research/b03-diff-93fc-to-615b.patch` contains only the requested rate-scale clarification and the review-status wording.

The mathematical delta is correct. From `A=-iG` and the Laplace identities, `ran(λ₀−G)=ran(λ₀+G)=H` for every λ₀>0 gives `ran(A+iλ₀)=ran(A−iλ₀)=H` (up to nonzero scalar factors). Thus the symmetric operator `A/λ₀` satisfies the dimensionless range criterion at ±i. Self-adjointness of `A/λ₀` implies self-adjointness of `A` because λ₀ is real and positive. This removes the unit mismatch without changing the Stone argument. I verified the actual live file hash and the exact saved diff; the author separately reports 1440/390, MathJax, and print checks, which I did not independently rerun. The bounded mathematical verdict above therefore transfers to the exact successor hash. Historical original-source review remains open.
