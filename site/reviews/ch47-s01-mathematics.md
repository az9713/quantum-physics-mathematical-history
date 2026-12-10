# Independent mathematics review: C47-S01 monopole harmonics

**Reviewer:** Luna, independent model review  
**Reviewed artifact:** `book/chapters/ch47-s01.html`  
**Exact SHA-256:** `4e1f9227d2bf72e800e9295bce488a18654fd9b432f946d3c10379c27ac4170d`  
**Verdict:** **Bounded mathematical PASS.** One operator-adjoint wording issue in the predecessor was corrected by the author and checked on the current successor. This review covers the displayed classical line-bundle problem and its stated Friedrichs realization. It does not claim that the 1976 source proof was visually inspected, nor does it validate any monopole as an observed object.

## Independent derivation and checks

1. **Bundle, patch phases, and Fourier labels.** The connection difference is `a_N-a_S = 2s dφ`, and the covariant derivative transforms as `D_N(e^(2isφ) ψ_S) = e^(2isφ) D_S ψ_S`. Thus the transition and derivative are consistent when `2s` is an integer. Single-valued north-chart modes have `k=m+s` integral; the southern phase index `m-s=k-2s` is then integral and has the required overlap factor. The `dx dφ` norm is the sphere measure after `x=cos θ`.

2. **Angular operator and endpoint selection.** Substitution of `D_φ=i(m+sx)` gives the radial expression in (47S.5). Near `x=1`, its leading regular-singular equation has powers `t^(±|m+s|/2)`, where `t=1-x`; the south endpoint gives `t^(±|m-s|/2)`. For nonzero exponent `a`, the singular solution contributes form-energy density proportional to `t^(-a-1)`, which is not integrable. At zero exponent the second solution is logarithmic and its derivative contributes `dt/t`. The stated Friedrichs form therefore selects the regular branch and excludes the logarithm even though it is locally square-integrable. This is correctly limited to the specified extension.

3. **Jacobi conjugation and labels.** With `h=(1-x)^(α/2)(1+x)^(β/2)`, its logarithmic derivative is `h'/h=-α/[2(1-x)]+β/[2(1+x)]`. The endpoint poles cancel using `α²=(m+s)²` and `β²=(m-s)²`; the remaining `P'` coefficient and constant `A(A+1)` in (47S.7) are correct. I independently simplified the conjugation identity in all four sign sectors of `(m+s,m-s)`; all four remainders vanish. Since `A=(α+β)/2=max(|m|,|s|)`, the Jacobi equation gives `j=A+n`. The parity condition makes `n=j-A` integral for exactly the displayed labels.

4. **Orthogonality and normalization.** In the Rodrigues integration-by-parts argument, after fewer than `n` derivatives each endpoint factor retains a positive power, so all boundary terms vanish. The weighted operator is symmetric and has leading eigenvalue `n(n+α+β+1)` on degree `n`. The leading coefficient in (47S.11) and the beta integral yield the stated `H_n^(α,β)`. I checked this norm exactly against explicit Jacobi integrals in six parameter cases, including zero exponents and degrees through three. The `1/sqrt(2π H_n)` normalization is correct. The local pole factors have the integer azimuthal order required for smoothness in each regular gauge.

5. **Completeness and self-adjoint spectrum.** Multiplication by `h` is onto as well as isometric from `L²(w dx)` to `L²(dx)`, since `h>0` on the open interval. Polynomials are dense in the weighted space: continuous functions are dense for the finite measure `w dx`, and the stated Bernstein/Chebyshev estimate proves uniform polynomial approximation. Fourier completeness in the angular variable then gives a complete orthonormal family of sections. The smooth eigensections lie in the initial form domain; the weak eigenvalue relation extends by form-norm density, and the closed-form representation theorem puts them in the Friedrichs operator domain. A complete eigenbasis of that self-adjoint operator establishes the stated spectrum and multiplicities. The coefficient descriptions of operator and form domains use the correct powers of the nonnegative eigenvalue.

6. **Ladders, phases, and rotations.** Direct substitution of the local connection into `J=r×(-iD)-s rhat` gives the signs in (47S.15). The `x`-form of the raising operator is `-sqrt(1-x²) ∂_x -(mx+s)/sqrt(1-x²)`. An independent numerical differentiation check across 21 states in six integer/half-integer multiplets agrees with the spin-`j` ladder magnitude to below `2×10^-10`. The tilded basis is properly distinguished from the Rodrigues phase convention. I independently expanded the local operators and verified `[J_z,J_+]=J_+`, `[J_z,J_-]=-J_-`, and `[J_+,J_-]=2J_z`. Each finite-dimensional multiplet therefore integrates to the unitary `SU(2)` spin-`j` representation; their Hilbert direct sum gives a strongly continuous unitary action.

7. **Addition identities and examples.** Formula (47S.18) follows from `H_0^(k,N-k)=2^(N+1)k!(N-k)!/(N+1)!`; summing over `k` gives `(N+1)/(4π)` exactly. Independent checks of the binomial sum at 32 points for `N=0,...,7` agree. Transitivity plus unitarity and integrated normalization justify the general diagonal addition theorem. The four worked solutions are consistent, including the `s=-3/2` patch phase ratio and the logarithmic form-energy divergence.

## Resolved predecessor wording issue

At §47S.6, the sentence “Thus \(J_+^*=J_-\) on this domain” can be read as an assertion about equality of operator adjoints and domains. The argument given establishes the formal adjoint identity on smooth sections, which is all the ladder-norm calculation needs. A precise replacement is:

> For smooth global sections \(\psi,\chi\), integration by parts gives \(\langle\psi,J_+\chi\rangle=\langle J_-\psi,\chi\rangle\). Thus \(J_-\) is the formal adjoint of \(J_+\) on this smooth domain.

The author applied this replacement in the successor. The correction does not change any spectral or ladder conclusion.

## Reader, print, and independent artifacts

I reran the distinct supplement locally at the exact hash above. At 1440 px and 390 px, document widths equal viewport widths; MathJax produced 228 containers with zero error nodes; there were no broken images or page errors. The A4 PDF has 9 pages. All four problem headings and solutions appear. Before-print expansion shows every solution; after-print and after-PDF states restore the original mixed open/closed pattern. I inspected the full desktop/mobile screenshots and print pages 3, 5, 6, and 8; equations and numbering do not collide, and the final source note remains within the page.

Independent check artifacts (all separately prefixed `math-ch47-luna-`):

- `book/code/math-ch47-luna-independent-check.py` — SHA-256 `f8463619a4cf00c5ee3a79fa62635c10735b3074176ffdcea54788665478683d`.
- `book/research/math-ch47-luna-independent-check.json` — SHA-256 `d16203c6291c96e0ccbeb0ae73783a723befffe8dc9e469cfdb49ef7bf142771`.
- `book/code/math-ch47-luna-reader-check.py` — SHA-256 `052c8eabe16749807ff606d5fcb3dcd053f263980de13c2fb65658c17a74090e`.
- `book/research/math-ch47-luna-reader-results.json` — SHA-256 `16584cadbf9827f6f6fbd8031c8076577dea7bdb1e66bc6345f39c9bf1a54456`.
- `book/research/math-ch47-luna-reader-print.pdf` — SHA-256 `490c9e9ecb86bb610792d8aa7084c51ed4664e900e93d31c214fe1c6a6389d01`.

The screenshot and rendered print-page artifacts are also retained under `book/research/math-ch47-luna-reader-*` and `book/research/math-ch47-luna-print-page-*.png`.

## Scope limits

This is an independent review of the displayed derivation and domain, not a general classification of all self-adjoint extensions of singular monopole operators. The original Wu–Yang article’s indexed text supports the historical description and locators recorded separately in the history review. No original page image was inspected, and no claim here depends on visual confirmation of original-source equations.

## Successor-hash delta recheck

The final reviewed HTML is successor SHA-256 `4e1f9227d2bf72e800e9295bce488a18654fd9b432f946d3c10379c27ac4170d`. Its sole change from the prior reviewed SHA `1ccb5a04795b92f01a2e40b907e1dab24d814b6dfc830ec46ac1cc874d2fadbc` replaces the loose statement `J_+*=J_- on this domain` with the explicit smooth-section inner-product identity and says this is a formal adjoint relation, not equality of operator-adjoint domains. The mathematical checker and 1440/390/A4 reader run were repeated on the successor; all checks pass (228 MathJax containers, no errors or overflow, all four solutions visible in print, and mixed disclosure states restored). I rendered and inspected successor PDF page 6, where the corrected identity, ladder norm, and adjacent addition formula are legible without overlap. No other mathematical or historical content changed. The source/history verdict transfers because the sole delta is in the ladder-domain wording.
