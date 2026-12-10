# C15-S01 independent mathematics, source, and reader review

**Reviewer:** Luna, independent model review  
**Reviewed chapter:** `book/chapters/ch15-s01.html`  
**Exact HTML SHA-256:** `8b3803e73483935a6b75cf06914e1d9e9fb8782cec2338fd747dc80941d5809b`  
**Disposition:** Bounded PASS for the displayed Coulomb model, S³ spectral reconstruction, normalized bound states, stated source comparisons, worked solutions, and current reader/print behavior. This does not certify Bose's original derivation or the original journal pages.

## Mathematical review

I checked the actual current HTML against its displayed proof blocks and the proof/source ledger. I independently recomputed the sensitive integrals and normalizations in `ch15-s01-luna-check.py`; the run is bound to the exact HTML hash above and is recorded in `ch15-s01-luna-check.json`.

* The Coulomb Fourier transform is correctly obtained as a tempered-distribution limit using exponential regularization. With the unitary Fourier convention, the momentum-space convolution coefficient is (g/\pi^2), and the change from Bose's Fourier-cycle variable to angular wavevector preserves the declared norm. The negative-energy scaling yields the displayed positive symmetric kernel. The natural Hamiltonian domain is (H^2(\mathbb R^3)); the Hardy/interpolation estimate makes the Coulomb term infinitesimally Laplacian-bounded, so the stated self-adjoint-domain conclusion is appropriate.
* The stereographic map, Jacobian, chord-distance identity, and unitary multiplication factor give the stated S³ kernel (1/(2|\omega-\omega'|^2)). Homogeneous harmonic polynomial decomposition and density establish completeness of the spherical-harmonic sectors. The zonal addition theorem has the correct (C_L^1) coefficient; the diagonal angular integral gives eigenvalue \(\pi^2/(L+1)\). The coupling quantization, energy \(E_N=-mg^2/(2\hbar^2N^2)\), and multiplicity \(N^2\) follow with the chapter's (g=m\kappa/\hbar^2\) convention.
* Separation on S³ gives the stated Gegenbauer parameter, Rodrigues formula, orthogonality weight, and norm. The transform back to momentum space has the correct radial power and normalization. My independent quadrature checks 15 ((N,l)) sectors through (N=5); the maximum norm residual is (1.34\times10^{-51}). The ground-state coefficient includes (Y_{00}=1/\sqrt{4\pi}); the chapter's coefficient and explicit (4\pi) angular factor give unit norm. The (N^2) degeneracy count is consistent with the allowed (l=0,\ldots,N-1\) sectors.
* The compactness proof uses the eigenvalue tail to establish operator-norm convergence of finite-rank truncations. The sum of eigenvalue squares diverges because each degree contributes \(\pi^4\), so the operator is not Hilbert–Schmidt; the chapter correctly avoids invoking a Hilbert–Schmidt Fredholm theorem. The Abel-regularized kernel has the stated generating-function form and converges in operator norm. The distinction between this Abel limit and ordinary pointwise convergence of Bose's undamped series is correctly maintained.
* For (E>0), the Coulomb radial asymptotics have non-decaying oscillatory amplitudes after the logarithmic phase is removed; at (E=0), the stated Bessel asymptotic grows as (r^{1/4}). These are sufficient to exclude additional (L^2) bound vectors. The chapter does not claim continuum normalization.
* The three solutions correctly evaluate the ground state, infer compactness versus Hilbert–Schmidt status from the spectrum, and list the (N=2) sectors and coefficients.

## Source comparison and limits

I inspected the 13 available page images of the collected reprint, printed pp. 255–267 (PDF leaves 263–275), including the page carrying the source's restriction and Gegenbauer discussion. The original journal page images were not separately inspected.

The reprint prints a positive convolution in Eq. (A) and a negative sign after the next variable-change step (Eq. 2.32); it also calls a negative reciprocal coefficient an “eigen-value” of a positive symmetric kernel. The chapter distinguishes the positive operator eigenvalue from the reciprocal characteristic coefficient and confines both observations to the inspected reprint. It infers no cause, author intent, or original-journal correction.

The chapter's literal-integral qualification is supported by a valid allowed witness (l=1,N=3), (a_B=B=1). From the stated source form,
\[
G_1(t)=(t^2+1)\cos(6\arctan t)=-t^2+17-\frac{48t^2+16}{(1+t^2)^2}.
\]
For each fixed \(\rho>0\),
\[
\lim_{x\to\infty}\frac{G_1(\rho+x)-G_1(\rho-x)}{x}=-4\rho,
\]
so the displayed half-line integral cannot converge as an ordinary improper integral for this auxiliary function. The general leading term in the chapter follows from the even leading asymptotic (G_1(t)\sim B(-1)^N t^{2l}). The reprint gives no subtraction or finite-part prescription next to the displayed relation. This finding is limited to that literal transform; it does not imply that the physical bound-state momentum wavefunction is nonnormalizable.

The source uses a (2^jF_j^\alpha) coefficient where the standard Gegenbauer convention uses (C_j^\alpha); the factor (C_j^\alpha=2^jF_j^\alpha) is correct. The stereographic-sphere proof is explicitly presented as a modern completion and is not attributed to Bose. The inspected source is a later collected reprint, not the original journal page images; the Fock article is represented only by publisher metadata/abstract, not its full article pages.

## Independent reader and print checks

I reran `ch15-s01-luna-reader.py` on the exact current HTML. At 1440 px and 390 px, all 201 MathJax containers rendered; there were no MathJax errors, page errors, failed requests, broken images, missing anchors, or document-width overflow. I set a mixed open/closed pattern on the three solution disclosures, printed, and verified the original disclosure states were restored. The A4 PDF has eight pages; all three solution labels and bodies are present, and no extracted word falls outside the page bounds. I visually inspected the current 1440 px and 390 px captures and actual current print pages 5 and 6, including the new integral example; the relevant equations and paragraph are legible and unclipped.

The independent browser record is `ch15-s01-luna-reader.json`. My generated PDF is `ch15-s01-luna-print.pdf`, SHA-256 `7804942f63d9b204f69b28fbb39a87bf9c7b7b6f25117cca457c8964a3f35007`. The independent symbolic/quadrature record is `ch15-s01-luna-check.json`. These checks supplement the proofs and are limited to the displayed model and page behavior.

## Separate finite source addition identity (not yet in the reviewed HTML)

I also independently checked the author's note `book/research/ch15-s01-bose-addition-crosswalk.md`, exact note SHA-256 `a0c49ebd308c95b1bae1ed2af5748296ee182b6cc68b1846ebbac708f168e59c`. The coefficient algebra is correct. The S³ degree-(L=N-1) addition theorem has diagonal normalization ((N/(2\pi^2))C_{N-1}^1(\cos\Gamma)). Resolving its normalized separated basis into S² harmonics gives the (l,m) contribution coefficient ((2l+1)/(4\pi h_{jl})), where (j=N-l-1). Multiplication by (2\pi^2/N) and substitution of (15S.11) yield the standard-Gegenbauer coefficient
\[
2^{2l}(2l+1)(l!)^2\frac{(N-l-1)!}{(N+l)!}.
\]
Each (C_j^{l+1}) is (2^jF_j^{l+1}) in the inspected source convention, so the two factors multiply the coefficient by (2^{2j}). Since (l+j=N-1), this gives Bose's printed (2^{2(N-1)}(2l+1)(l!)^2(N-l-1)!/(N+l)!), matching reprint p.267 Eq. (6.9), with (n\mapsto l). The identity is finite for fixed (N) and entails no interchange of the separately unresolved infinite (N)-series.

As a supplemental check, `ch15-s01-luna-addition-check.py` evaluates the source-form identity for 64 deterministic angle/degree cases, (N=1,\ldots,8), with maximum absolute residual (1.56\times10^{-60}\); results are in `ch15-s01-luna-addition-check.json`. This note is not in the reviewed chapter hash above. If integrated into the HTML, the resulting successor needs a new exact-hash/diff transfer and reader/print check.

## Exact successor transfer: 445be0d5

I verified the exact diff `book/research/ch15-s01-445be0d5.diff` and current chapter SHA-256 `445be0d551c005cc1698a4fae839488b21a5831dbce0d5474a186743448e35de`. The only scientific addition is the finite Eq. (6.9) identity audited above: it resolves the S³ basis by S² angular momentum and states the coefficient conversion. The page-break/layout adjustment keeps the new display together; no earlier proof, source assertion, worked solution, or limitation changed. I re-ran all three independent checks with the successor hash pinned. The radial/eigenvalue/norm check still passes; the 64-case addition identity residual is (1.56\times10^{-60}). At 1440 px and 390 px, all 217 MathJax containers render with no page/math errors, broken images/anchors, failed requests, or document overflow. The eight-page PDF contains all solution bodies and restores the mixed disclosure states. I visually inspected the actual current print page 4 containing (15S.11a), its equation number, and the adjacent normalization equations; no clipping or collision is present. My regenerated PDF SHA-256 is `08c6e32933556e7e1948f267303fb0f02c347feeb558a828b23f086155cab999`. The bounded mathematics/source/reader PASS therefore transfers to these exact successor bytes, with the original-journal/Fock-source limits above unchanged.

## Current navigation-only hash binding

The chapter now carries the coordinated navigation blocks. I independently checked `book/chapters/ch15-s01.html` with the current navigation manifest: raw SHA-256 `7247699af65b1d56e149e150641dacc509b02eaff204be330779fab03cb6b1b5`; after removing only the exact recorded LF navigation blocks, the science SHA-256 is exactly `445be0d551c005cc1698a4fae839488b21a5831dbce0d5474a186743448e35de`. The template matches the manifest. This is a navigation-only transfer of the bounded review above; it does not assert that the reader screenshots were captured after navigation insertion.
