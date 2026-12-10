# C64 independent mathematics review — Luna

**Current applicable review target:** successor SHA-256 `a4f40d5a8bff2280b2b6b53f43bdfe1f06cc27f789ef487fda791a560b705e71`. The original body below records the initial proof review against its earlier snapshot; the appended exact-hash recheck at the end supersedes its target and reader-status statements for the bounded current mathematics disposition.

**Target:** `book/chapters/ch64.html`, SHA256 `f19c9850ea5f253b0a255dae0ce46bbb8cd703467a4a0d7a30849c72cbd4ad5c` (verified against the restart checkpoint and review ledger). **Reviewer:** Luna, independent model from author Terra. **Verdict:** bounded mathematics PASS for the stated one-loop ODE, finite-lattice observables, exact two-dimensional U(1) result and scaling, fixed-contour SU(3) leading strong-coupling coefficient, two-state example, spectral inequalities, and all five solutions under their displayed hypotheses. I found no mathematical defect in those claims. This does not prove a uniform four-dimensional area law or construct continuum Yang–Mills theory; the chapter explicitly leaves those open. Live reader/MathJax/mobile/print status remains unverified after the prior C64-specific transport failure; I did not attempt an alternate route.

## Derivations independently checked

### Running coupling and finite-lattice definitions (64.1–64.3)

For \(d g/d\log\mu=-b_0g^3/(16\pi^2)\), one obtains \(d(g^{-2})/d\log\mu=b_0/(8\pi^2)\), hence (64.1) and the scale \(\Lambda=\mu e^{-8\pi^2/(b_0g^2)}\). The chapter confines this to the truncated ODE. The example \(e^{-1/g^2}\), extended by zero at \(g=0\), is smooth and flat there while positive for \(g>0\); it correctly shows that formal Taylor data alone do not determine nonperturbative behavior.

The ordered link product transforms by conjugation at the base vertex, so cyclicity proves (64.2) gauge invariant. The finite product of normalized Haar measures gives (64.3); the omitted Wilson-action constant cancels in the ratio. The chapter distinguishes the regulator's bare \(g_0\) from a continuum scheme.

### Wilson-loop spectral edge (64.4–64.5)

Under the explicitly assumed positive transfer-matrix construction and static-source sector, the chosen trial state supplies a finite positive spectral measure. If its support has lower edge \(E_0(R)\), then for each \(\epsilon>0\) it has positive weight \(c_\epsilon\) in \([E_0,E_0+\epsilon)\). Thus

\[
c_\epsilon e^{-(E_0+\epsilon)T}\leq \langle W(R,T)\rangle
\leq \rho_R([E_0,\infty))e^{-E_0T}.
\]

Taking logarithms, then \(T\to\infty\) and \(\epsilon\downarrow0\), proves (64.5). The text correctly identifies the edge seen by the selected operator and requires nonzero ground-state overlap before calling it the sector ground state. The area-law paragraph also correctly limits the potential inference to an established asymptotic with ordered limits and perimeter control; it does not infer a continuum gap.

### Exact compact U(1) patch and continuum scaling (64.6–64.7)

For the finite simply connected patch, tree gauge fixing leaves \(E-V+1=F\) independent link angles. Boundary-face peeling makes the map from remaining links to plaquette angles an integer triangular torus map with diagonal entries \(\pm1\), so it preserves normalized Haar measure. The plaquettes are therefore independent, and the oriented interior phases cancel in the boundary product. Each interior plaquette contributes \(I_1(\beta)\), while partition normalization contributes \(I_0(\beta)\), proving (64.6). For \(\beta>0\), pairing opposite cosines proves \(I_1>0\), and the strict inequality \(I_1<I_0\) follows by averaging \(1-\cos\theta\).

In the continuum scaling, use \(1-\cos\theta=\theta^2/2+O(\theta^4)\) near zero and the global bound \(1-\cos\theta\geq2\theta^2/\pi^2\) on \([-\pi,\pi]\). With \(x=\sqrt\beta\theta\), the normalized weight is dominated by a Gaussian and its weighted mean tends to \(\mathbb E[x^2/2]=1/2\). Therefore \(\beta(1-I_1/I_0)\to1/2\), \(\log(I_1/I_0)=-1/(2\beta)+o(1/\beta)\), and with \(\beta=(g_2^2a^2)^{-1}\) and \(Aa^2\to\mathcal A\), (64.7) follows. The proof is specific to this solvable two-dimensional model.

### Fixed-contour SU(3) triality and leading coefficient (64.8–64.9)

The Haar integral \(\int dU\,U_{ij}U^*_{kl}=\delta_{ik}\delta_{jl}/3\) follows from left/right invariance and normalization by unitarity; a single fundamental matrix element averages to zero. Center invariance imposes triality cancellation at each link. Modulo 3, the plaquette insertions form a 2-chain whose boundary cancels the loop. Orthogonal projection to the rectangular loop plane maps this to the unique finite planar 2-chain with that boundary; its coefficient is nonzero on every enclosed face. Hence a term of order below the enclosed plaquette count \(A\) cannot contribute. At order \(A\), exactly one oppositely oriented plaquette must tile each face.

For general \(N\), the action gives \((\beta/(2N))^A\). The disk link integrations contribute \(N^{-E}\), vertex index sums contribute \(N^V\), and normalized trace contributes \(N^{-1}\). Euler's formula \(V-E+A=1\) gives color factor \(N^{V-E-1}=N^{-A}\). Thus the leading coefficient is \((\beta/(2N^2))^A\), and for \(N=3\) it is exactly \((\beta/18)^A\). On a finite lattice, compactness and the exponential action make numerator and denominator analytic near \(\beta=0\), with \(Z(0)=1\), so the fixed-contour remainder is \(O_C(\beta^{A+1})\). The argument is for each fixed loop; it supplies no uniform constant as the loop grows and does not replace a cluster-expansion area bound.

### Screening, spectral gap, and limits (64.10–64.11)

Diagonalizing \(H=\begin{pmatrix}E_s&v\\v&E_m\end{pmatrix}\) gives (64.10); when the unmixed levels cross, the eigenvalue gap is \(2|v|\), and as \(R\to\infty\), \(E_-\to E_m\). This is the claimed finite-dimensional illustration of operator-overlap loss, not a numerical QCD prediction.

For \(\psi\) orthogonal to the entire vacuum subspace and with spectral support in \([\Delta,\infty)\), the spectral theorem gives (64.11) by the pointwise bound \(e^{-tE}\leq e^{-t\Delta}\). A single operator only probes its own spectral measure; zero overlap with a lower state invalidates a converse gap inference. The effective-mass expression converges to the lower support edge seen by that channel when the stated support and overlap conditions hold. The distinctions among mass gap, Wilson-loop area law, string breaking, and color screening are mathematically sound.

## Figures, solutions, and source boundaries

The two figure datasets were independently checked against their definitions. The U(1) panel uses \(-\log(I_1/I_0)\) per plaquette; the two-state panel uses the eigenvalues in (64.10) with the stated \(\sigma=1,2M=2,v=0.15,c=0\). Its true crossing gap is \(0.30\); the recorded sampled minimum \(0.3000104\) is explained by the mesh not including the exact crossing. Both PNGs were viewed and their axes, labels, curve shapes and legends agree with the stated models.

All five worked solutions are correct: one-loop pole scale and scope; open-link endpoint covariance; the \(\beta/2+O(\beta^2)\) one-plaquette U(1) coefficient; the time after which a small lower-state overlap dominates; and the counterexample showing one channel's effective mass need not be the global gap. An independent code artifact evaluates the Bessel ratios from their defining integral, checks the SU(3) coefficient and verifies the two-state crossing: `book/code/math-ch64-luna-independent-check.py`; recorded output: `book/research/math-ch64-luna-independent-check.json`.

I read the original Wilson PDF's page-delimited text for the strong-coupling discussion and the original Bali et al. PDF's abstract/introduction/correlation-matrix passages. These support the chapter's bounded descriptions: Wilson's strong-coupling mechanism is lattice-regulated and its paper itself marks covariance/continuum difficulties; Bali et al. describe \(n_f=2\), zero-temperature QCD and the poor overlap of a string operator with the broken-string ground state, motivating a correlation matrix. I did not visually inspect original Wilson or Bali journal page images; the chapter itself explicitly records that limitation. The Clay p. 6 image is present in the project and the chapter limits its statement to the official existence-and-gap target, listing confinement separately. This report is mathematics review plus a limited source-text check, not whole-corpus historical acceptance.

The full convergent four-dimensional SU(3) cluster-expansion estimate, a large-loop-uniform area law, continuum extrapolation, nonperturbative continuum existence, and a Yang–Mills mass-gap proof remain open. The chapter does not claim them. No local chapter browser, MathJax runtime, mobile, or print gate was completed in this review; the recorded C64 Chrome attempt failed at transport before state acquisition, not due to a policy refusal, and no alternate route was used.

## Exact-hash recheck of the reader/print successor

**Current artifact reviewed:** `book/chapters/ch64.html`, SHA-256 `a4f40d5a8bff2280b2b6b53f43bdfe1f06cc27f789ef487fda791a560b705e71` (verified against current file bytes). This recheck supersedes the earlier report's target hash for the bounded mathematics disposition; the predecessor snapshot is unavailable for a bytewise comparison, so no full-diff or unchanged-bytes claim is made.

I reread the current equations (64.1)–(64.11), their adjacent derivations, and all five current solutions. The mathematical statements checked above remain represented in the current file with the same stated domains: fixed one-loop ODE; finite-lattice transfer-matrix spectral edge; exact free-boundary planar U(1); fixed-contour finite-lattice SU(3) expansion; two-level mixing; and the spectral gap inequality. In particular, the current SU(3) passage still restricts its (O_C(\beta^{A+1})) result to a fixed loop, uses β/(2N) per insertion, (N^{-E}N^V/N) from the disk contractions, and Euler's (V-E+A=1) to obtain β/18 for (N=3); it does not promote the coefficient to a uniform area bound. Current solution statements remain consistent with these derivations.

The chapter's live reader/print gates are bound to this exact SHA by `book/research/ch64-reader-results.json`: recorded 1440 and 390 pixel layouts fit the viewport, 156 MathJax nodes rendered without MathJax/page/image errors, all five solutions opened during print, and the mixed initial details state was restored after event handling and PDF export. The nine-page A4 output text contains all five problem headings and solution labels. These are author-run artifacts and results, not a browser session independently rerun by this reviewer. The original Wilson and Bali image-inspection gaps remain open; the independent mathematical PASS is not a source-history or reader-validation PASS.

**Narrow recheck disposition:** bounded mathematics PASS for the exact current successor, relying on the independently documented derivations and checks above and confirming their corresponding current statements directly. No new mathematical defect found. No claim about inaccessible earlier bytes, a large-loop-uniform result, or the continuum Yang–Mills problem is added.
