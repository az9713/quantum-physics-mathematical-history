# C36 independent mathematics handoff — incomplete review

Root requested an immediate safe handoff because the user now permits only Terra/Luna subagents. This Sol reviewer is stopping at this checkpoint for replacement. **No C36 mathematics acceptance has been issued.** No author/shared files were edited, and no evidence is discarded. Successor reviewer should own only C36 mathematics reports and `ch36-review-*` evidence/checkers.

## Actual artifact and coordination

- HTML: `book/chapters/ch36.html`, actually hashed `ba802a68fe1be488bc83128bd1f158a275010d3c802dba12e7fc1163bff1d557`.
- Author: `/root/review_ch15_recheck`; requested handoff by internal message after completing C35. Current author handoff `book/research/ch36-handoff.md` already declares this full freeze: thirteen sections, 57 numbered displays, seven worked problems, two figures.
- Other records: `book/research/ch36-ledger.json`, `ch36-results.json`, `ch36-geometry.json`, `ch36-validation.json`, `ch36-restart-checkpoint.md`. Author evidence is not independent verification.
- Author executables: `book/code/ch36_compute.py`, `ch36_geometry.py`, `ch36_record.py`, `ch36_validate.py`; handoff says set `OPENBLAS_NUM_THREADS=1`. Do not rerun author scripts merely to label them independent, and do not overwrite author evidence. Own new checkers must be independent.
- Current Sol reviewer created **no C36 numerical checker, source image or browser evidence yet**. Initial review is analytic only, not a completed audit.

## Actual manuscript read so far

Read §§36.1–36.7 completely (equations 1–29), §36.8 through the explicit pair/ground-energy example (30–34), then §§36.9–36.10 completely (37–49). The tail of the norm discussion was read, but the actual full setup of equations 35–36 was not; reread that whole norm subsection. Have **not** read the full scattering/lattice/history section 36.11 (50 onward), seven solutions 36.12, final source/notation section 36.13, or the complete source ledger. No C36 controlling original page images were independently viewed in this pass.

The initial analytic pass has not identified a material blocker in the portions read. This is not endorsement of unread sections or a final proof verdict.

### Finite domain and exchange checks reconstructed

- Three-wave-number momentum/energy conservation circle and six permutation directions are correct; it is a thought experiment, not an empirical dataset.
- Contact Hamiltonian convention: scaled H = −Σ∂² + 2cΣδ on the full labeled torus, physical factor ℏ²/(2m), delta wall measure integrates the common coordinate once. Statistics η is a separate input.
- Adjustable trace estimate (3): averaging the one-dimensional fundamental theorem yields 2/ℓ times the L² norm plus ℓ times one derivative norm. Interaction form bound with D=binomial(N,2), 2|c|Dℓ≤1/2 and C=4|c|D/ℓ is correct.
- Shifted form/Riesz inverse construction, bounded self-adjoint injective G with dense range, inverse adjoint-domain proof, exact weak operator domain (5), sector projector reduction and shift independence reconstructed. No silent bounded-delta assumption.
- Relative X=(xi+xj)/2, r=xj−xi has unit Jacobian and kinetic −(1/2)∂X²−2∂r². Jump [u_r]=cu, no extra √2, is correct for the explicitly smooth piecewise class. Triple intersections create no extra face integral under the bounded-derivative assumption; no unjustified global piecewise H² claim.
- Full-line relative operator h_c=−∂r²+cδ has H¹/H² half-line domain and derivative jump c. Scattering t=u/(u+ic), r=−ic/(u+ic), u=2p, physical current 2ℏ/m Im(f* f′), port-order odd phase versus free-transmission phase and attractive bound state all reconstructed. Strong packet statements are restricted to smooth compact momentum support; no scattering completeness inferred.
- Chamber exponent independence, statistics continuation, face projections and checked matrix Scheck=(ηuP−icI)/(u+ic) are consistent. Spinless fermion checked phase −1; singlet/triplet spatial-symmetry channels correct. Unchecked R=(uI−iηcP)/(u+ic), with fermion R=(uI+icP)/(u+ic), and inverse/adjoint qualifications are consistent.
- Yang–Baxter expansion (13)–(14), permutation orders, checked braid relation (15) and descending-inversion sorting induction give consistency on all paths, including detours, without assuming a group-presentation theorem. Initial independent algebra pass found no factor/sign issue.

### Ring and nested algebra reconstructed

- Seam cyclic shift C and η^(N−1), product order R1N...R12, cancellation of the extra statistics sign, and total momentum product are consistent on the first pass.
- Auxiliary monodromy R0N...R01, special-value partial trace (19), checked intertwiner propagation to reordered numerical k and exact criterion (−η)t(kj)A0=e^(−ikj L)A0 were reconstructed. The argument does not use cyclicity of an arbitrary partial trace.
- RTT (22), generic auxiliary invertibility/rational extension, commuting special-value unitary tests and common eigenbasis are scoped correctly. The nonlinear roots still must match the eigenvalues.
- Fermion ABA convention h=ic, local block order, B(v) one-down coefficients (24), RTT entry commutator (25), A/D exchange rules f=1+εh/x, g=−εh/x, off-shell induction (27) and sufficient cancellation were checked. The replacement vectors are not assumed independent.
- Shift v=Λ−ic/2 yields spin equation (28), charge equation (29), reciprocal charge/spin pair factors and omitted self-factor signs consistently. Regular finite roots, nonzero denominators and nonzero B-product seed are explicit; no general nested completeness asserted.
- One-down roots: monotone phase sum yields N−1 finite real roots and one uniform/infinite-root state. Norm (31), distinct unitary eigenphases, orthogonal full one-down *spin* basis at fixed real distinct k were checked.
- Pair k,−k, Λ=0 gives antisymmetric spin seed, x tan x=cL/4 and correct relative mass/energy; normalized whole-torus wave (33), contact jump and ground-state transform (34) are correct. This is a genuine pair minimizer proof, not inference from Bethe completeness.

### Scalar limit reconstructed

- Scalar logarithmic roots (37), branch parity, strictly convex coercive functional (38), root ordering/smooth c dependence and total momentum checked.
- Ground-state branch identification is more than a root claim: energy bound (39), compact H¹→L² Fourier argument and strong trace convergence, modulus regularization, interior Helmholtz smoothness via harmonic extension, positive chamber representative and simplicity, then no-crossing via compactness and continuity. The initial pass found the logic sound; the nonnegative E0 needed for e^(sqrt(E0)t) is supplied by c≥0.
- Centered quantile limit, bounds (41), Lipschitz compactness and maximum-difference uniqueness give a real constructed continuum quantile and O(1/N) errors (42). Recomputed constants: phase Lipschitz 2/c, quantile Lipschitz 2πν; midpoint residual πν²/(cN); energy error π²ν³/N(1+2ν/c). Fixed c>0 is essential.
- Inverse quantile gives the Lieb–Liniger equation (43), unique fixed-Q continuous density by a strictly contracting positive kernel, normalization monotonicity and existence from the preceding construction. Large-c limit and its 8π²ν⁴/c bound are consistent; no exchange-statistics change is inferred.

### Coupled density result reconstructed

- Logarithmic shifts (44), inclusion of self *after* phase counting, conditional centered consecutive labels and strictly increasing finite-support quantile convergence are explicit hypotheses. They do not prove the selected branch is the fermionic ground state.
- A minor hypothesis/clarity point to consider, **not yet routed as a defect**: simultaneous exactly centered charge/spin blocks with the displayed parity shifts force compatibility conditions (in particular even N for a symmetric spin block). The theorem assumes such sequences, so incompatible cases are excluded implicitly; do not call it false merely because some parities cannot realize its assumptions.
- Pushforward measures, bounded-Lipschitz estimate (45), inverse cumulative identities (46), derivative-induced continuous densities and kernels/signs (47) are consistent. No automatic limit or absence-of-holes theorem is claimed.
- Fixed-support Schur complement I+FC(I−E)CF, positive quadratic form, closed-range/surjectivity and inverse norm≤1 checked. It is an invertibility theorem at prescribed supports, not positivity or support/mass selection for arbitrary finite B.
- Whole-spin-line solution S_c=1/[2c cosh(πx/c)] from the contour transform, positive charge kernel of total mass 1/2, uniform Neumann error, balance ∫σ=ν/2 and unique positive mass cutoff Q all checked. No interchange with the finite-B thermodynamic limit is asserted. Continue checking full final wording in the source/remaining ledger.

## Essential remaining review work

1. Read full norm equations 35–36; full §11 scattering/packet proof, lattice/statistical-weight/Yang–Baxter historical scope and every later equation; all seven worked solutions; source/notation/remaining ledger and full actual frozen chapter once.
2. Independently implement finite permutation/R/checked braid/seam/auxiliary trace and ABA off-shell/cancellation tests (do not import author routines), including complex spin roots and every permutation. Verify nonzero-vector qualifications and exceptional roots.
3. Independent scalar root solver/quantile convergence/error bounds, pair normalizations and conditional/fixed-support Fredholm kernels, full-spin-line transform and mass selection. Check attractive compound/packet claims at their exact scope; no general completeness substitution.
4. Independently recompute both figures' arrays and actual final SVG vertices/markers; actually view final figures/captions and source images. Author geometry results are not independent verification.
5. Actual Chrome 1440/390 and print, **including `[data-mml-node="merror"]`, red SVG error elements, actual drawn glyph bounds at A4 content width and solution state restoration**, not only `mjx-merror` or outer SVG dimensions. C35 review exposed inline SVG min-width overflow, so do not trust a successful author print export alone.
6. Route any necessary repairs directly to author under standing authorization, then substantively recheck actual saved repaired hash and regenerate independent evidence before a bounded verdict.

## Primary-source access limits supplied by author

Author handoff says original-paper collation incomplete: Bethe original selected printed III–IV,205,207–211,226; Baxter1982 book reprint selected186–190,273; Guan review selected3–4,7–9,58 visually checked. Yang1967 local Westlake scan was text-only with damaged formula extraction; Yang1968 abstract/metadata only. Direct original formula collation remains open for both Yang papers, Lieb–Liniger, Gaudin and the thesis correction, and original Baxter articles. Gaudin correction is secondhand. Preserve these gaps; do not promote unrelated probe files to original sources. Root may have newer source-access evidence; ask root before repeating failed routes.

Actual local source/probe image inventory is under `book/research/ch36*`, originals under `book/sources/primary`; inspect ledger for exact identities. Author explicitly excludes `liebcompletion`, `osti68`, `gaudin-thesis-probe` and the misdated `yy69harvest` from technical evidence. No original image inspection claim has been made by this independent reviewer yet.

## Earlier completed work to preserve

C35 final bounded mathematics PASS at actual `6d4a350a747f5bffe1aa884a76db16dd4f15cc1fe7f8ecab4ca8b886c0fe1b05`, report `book/reviews/ch35-mathematics.md`, root and author notified. Genuine B≥0/logarithmic-gap/print repairs all rechecked; reviewer’s erroneous single-cube reading of original I408 was explicitly withdrawn and corrected after enlarged source inspection. All five independent scripts match final hash. No history/full-corpus closure claimed.

C25 narrow presentation transfer PASS `a8ae0d05619b3fd97e59cc7897b4e1ee915be07c5d59bc591cb43712b9b1a0b2`, appended existing C25 mathematics report; exact four environment-name replacements only, actual two matrices/print viewed. C32 final bounded mathematics PASS `402ecce8422ba94133443b1d9b9ffe7a7bbaf674d3f3892b20a53f566a07a639`. Passed C28/C34 reports remain untouched.

Root queued C11-S02 mathematics **after C36**, author freeze `9dd33209c7d279e7d1a4f1c4c0261b40aef7dd685027dc2d70dff24db016f5c7`; Terra author requires the replacement reviewer/model routing chosen by root. This Sol reviewer did not start S02 and will not spawn or self-assign another task.

## Terra continuation (no final verdict)

Actual SHA-256 remains `ba802a68fe1be488bc83128bd1f158a275010d3c802dba12e7fc1163bff1d557`. I independently read the entire norm argument (35–36), §36.11, all seven problem solutions, and §36.13, in addition to reviewing the predecessor notes. Reconstructed simplex moment and bounded Taylor remainder, packet asymptotics and norm-channel limitation, compound energy/gap normalization, lattice local equations, six-vertex transfer construction, and seven solutions; no material defect identified in these portions. This is not yet a full independent analytic pass of the earlier sections, nor a PASS.

Independently inspected original Bethe printed pp. 208–209, matching its equations (4)–(11) to the stated exchange/periodicity translation, Baxter book pp. 189–190 (not the original articles), and Guan 2013 preprint pp. 8–9 (later secondary review, not Yang originals). Also viewed Bethe p. 212 but did not use it as the stated pp. 208–209 evidence. Viewed both author-rendered figure PNGs, which look consistent with their captions; these are not independent verification of final SVG vertex arrays.

Independent checker `book/reviews/math-ch36-terra-check.py` and output `math-ch36-terra-check-output.txt`: different fresh construction of 3-slot matrix YBE at real/complex inputs (largest residual 2.8e-15), pair roots/contact/energy and normalization for four coupling values, and scalar finite roots at N=4,12,48 (largest equation residual 2.4e-11). These are selected cross-checks, not all required checks. Do not represent them as exhaustive, and add complex nested ABA, all permutations, continuum/Fredholm and actual SVG geometry before acceptance.

Independent Playwright `math-ch36-terra-browser.py`, outputs `math-ch36-terra-browser.json`, screen captures and print PDF: at 1440,390 and 794 print viewport each has 1030 MathJax containers, zero merror and selected red SVG errors, zero broken images/document overflow; no page errors. Print 36 pages, seven solutions, alternating detail state restored, zero outer-page text blocks. Actually viewed own desktop and mobile opening screenshots only. This does not check all document links, actual printed math glyph bounds relative to A4 content width, inspect the rendered print pages, or full-page screenshots; those remain essential.

Outstanding: independent detailed reconstruction of all earlier proofs beyond predecessor notes; independent full finite permutation/seam/ABA checks including complex spin roots, scalar/Fredholm, all geometry vertices/markers, actual printed glyph bounds and print images, local links, and sources at exact original scope. Preserve original-source gaps and chapter scope already recorded above. No mathematical PASS issued.

Additional Terra checks: `math-ch36-terra-aba.py` explicitly builds the auxiliary monodromy from tensor permutations for N=3 and two generic complex roots, verifies both off-shell actions (36.27) with residuals 7e-15 and 3e-15 and B commutation <9e-16. It does not by itself test all root permutations or on-shell cancellation. Independent local link/fragment scan reports 44 references and zero failures. PyMuPDF inspection of the independently printed PDF found 10,753 drawing paths, all within the physical page; 39 extend slightly beyond a strict 28-point inset, mostly rule/border strokes, with some glyph paths extending approximately 1 point left of that inset. The output is not evidence of a full per-glyph content-box audit. Personally viewed pages 6, 16, 21 and 31; math, both figures and solutions appear legible there. Continue actual per-glyph content-bound analysis before final print acceptance.

Full independent quantitative figure verification now complete, superseding the above geometry caveat: `math-ch36-terra-geometry.py` independently solves all pair-coupling roots and scalar roots, including all 85 energies for each N=4,12,48,192, maps the mathematical values into both actual SVG coordinate systems, and checks every 2,404 plotted vertices/markers. Largest combined numerical-value/SVG-coordinate discrepancy is 5.68e-7, including six-decimal SVG rounding; file hashes are pair `d252b266cd4141c8be79c8939f99cae9b4a95211336807968d9ea77ac957a51c`, roots `2dde67a138e18a8bf91e4115023e5ec0aad4a8f42e2736e79b28223e0b8bb5e9`. Output in `math-ch36-terra-geometry-output.txt`. This confirms numerical figures, not analytic generality or the uncompleted remaining review.

Further independent checks: `math-ch36-terra-seam.py` builds full spin-space and auxiliary matrices for both statistics, N=3 and 4 and every ordering. Special-value auxiliary trace and checked-intertwiner propagation total 396 tests; maximum residual 1.21e-15. Initial checker order bug was corrected by matching the explicitly written product order before recording final output. `math-ch36-terra-glyph.py` uses the 718 CSS-pixel width corresponding to A4 minus 10 mm side margins, print media, open solutions, and checks the actually drawn `use/path/rect/line/polygon` bounding boxes in all MathJax SVGs: zero outside by >0.5 CSS px. This supplements PDF vector path extents and actual sampled pages, addressing the main print-glyph concern, though not a visual inspection of every page.

Independent fixed-support Fredholm check `math-ch36-terra-density.py` solves the coupled system by Gauss-Legendre quadrature at c=1.3, Q=1.1, B=0.85, with 32/64/128 nodes; masses and energy agree to ~2e-15. Independently quadrature-tested the whole-spin-line Fourier transform at xi=0,0.5,2,5, agreement ~6e-17. This supports equations 47–49 but is not an existence proof or verification of a finite-volume ground branch. Independent reading/reconstruction of §§36.4–36.7 and 36.9–36.10, including checked exchange, braid sorting, seam, ABA coefficient induction, convex functional, positivity/no-crossing, quantile error, conditional limit and positive Schur complement, found no material defect. This does not fill the inaccessible original Yang formula collation, nor upgrade selected numeric checks to proof.

## Terra final bounded verdict

PASS for the stated chapter mathematics and presentation at actual SHA-256 `ba802a68fe1be488bc83128bd1f158a275010d3c802dba12e7fc1163bff1d557`; detailed evidence, inspected original/secondary sources and limitations are in `book/reviews/ch36-mathematics.md`. `math-ch36-terra-aba.py` was extended to test two nonzero one-down on-shell vectors as well as the complex-root off-shell identity. Original Yang 1967 formula images, Yang 1968 interiors and the other identified original corpus gaps remain open; the verdict does not imply their closure, general nested completeness, or all cluster scattering. Separate history review remains separate. Root has already routed C11-S02 to a different model from its Terra author.
