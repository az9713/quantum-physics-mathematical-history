# C61 global external/source momentum bound: evidence record

## Candidate and immutable inputs

- Proof note: `book/research/ch61-global-momentum-bound.md`, SHA-256 `bf20ec3fd1213f00d1602030af6e6a800005ae4d0a3ee1179a706fbe9cf16e4a`.
- Held C61 HTML with parent-inserted chapter navigation: SHA-256 `926d2fb3fa06e31a268f4237823929f7eb2c914aa91e7e8ec7fe02080df6643e`. Stripping only the three `CHAPTER-NAV` blocks recovers the reviewed science predecessor `3ab52748447368c81738b1ebfd4df86c30dd4c4bfb1c4825f8941cb59666112b`; do not modify those nav blocks.
- Frozen B12 theorem: `book/bridges/b12-forest-proof.html`, SHA-256 `cdeca89533685a833c6390754c8a4e9cd6f00c1af2a1e2c67b09e5ea1ff3acb6`.
- C61 compact-positive-xi split-line interface: `book/research/ch61-compact-xi-b12-extension.md`, SHA-256 `643bc723d849898fd0701510ec992492364f80647a72bdb9a0ffac718e9f5f21`.

## Proof checkpoints completed by the author

1. The fixed positive-weight network minimizer is a potential-drop flow. A potential-level cut bounds any scalar edge current by half the total absolute scalar source. Projection along the selected four-vector edge current proves the Euclidean vector estimate without a dimension factor. This yields the minimum-energy bound uniformly in positive edge weights and includes loops/parallel edges.
2. B12's positive-converter graph admits the checked flow rescaling; the transformed positive weights and physical covariance cancel converter factors. No network-center estimate is used for the Taylor-transformed Gaussian.
3. For every transformed finite-dimensional Euclidean Gaussian, positivity and the loop-zero trial configuration imply the exponent bound (0\le Q(z)\le C_G S\|z\|^2), under the explicit uniformly bounded source-routing maps and total-weight condition. This handles the possible unbounded transformed center.
4. The tensor Lagrange interpolation identity is proved with grid radius (\mu(1+\mu^2S)^{-1/2}). It converts an individual already-subtracted polynomial-Gaussian term with its own compact-ball sector envelope into a global polynomial bound; its extra proper-time polynomial is harmless at small scale and absorbed by the positive-mass exponential at large scale.
5. The forest proof is recursively structured to preserve cancellation: B12 aligned base leaves use its converter/integral-remainder Wick estimates; the no-pivot family stays assembled; each pivot is kept as an inside Taylor coefficient times an assembled quotient remainder, with the original joint sector integration. The quotient's global weighted sector estimate is transferred inductively using B12's restricted-scale and cycl comparisons. No raw forest term or isolated Taylor coefficient is claimed integrable.
6. Schwartz pairing is stated for a test function in all independent momentum directions; source-only profiles require unsmeared external momenta to be held fixed or those legs also to be smeared. The common cutoff indicator gives delta-uniformity, and the split-line bounds are uniform on compact positive-xi intervals.

## Independent review status

Terra36 and Terra44 each gave a bounded mathematical PASS on predecessor note hash `b5b7473ed4b78c0d97a08f1fd3bd1cbccbbc18beaa9b528724fde547bdfefaa`, including the aligned-leaf and intact pivot-product induction, uniform cutoff/xi transfer, and qualified Schwartz smearing. Terra44 identified one precision issue in the transformed-center counterexample: the center diverges only along a joint limit. The successor changes that sentence to the path beta=alpha t^2, t→0. Both PASS dispositions transferred to the exact successor `bf20ec3fd1213f00d1602030af6e6a800005ae4d0a3ee1179a706fbe9cf16e4a`; reports: `book/reviews/ch61-global-momentum-bound-terra-review.md` (Terra36) and `book/reviews/ch61-global-momentum-terra-audit.md` (Terra44). The result remains conditional on the exact B12 and split-line interfaces.

## Exact scope

The claimed result is conditional on B12's frozen connected-1PI, massive Euclidean, complete-boundary, inside-first fixed-original-alpha forest theorem and the checked C61 compact-positive-xi split-line interface. It is for each fixed graph, derivative order and finite local-mark family, including a fixed dimension-five insertion. It is not uniform in perturbative order or source families and establishes no QAP, scheme equivalence, source-dependent cohomology, anomaly cancellation, counterterm stability, or nonperturbative construction.
