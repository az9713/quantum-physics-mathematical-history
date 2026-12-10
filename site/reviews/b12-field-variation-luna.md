# B12 local polynomial field variation: bounded proof review

## Exact artifact and verdict

Reviewed `book/research/b12-local-polynomial-field-variation-luna-work.md`, SHA-256 `ecdf37da6a7e01f0150a4820823910f78d55ce9313302112782be096e7db3df1`. Bounded PASS for the finite-dimensional bosonic change-of-variables identity, local polynomial/contact algebra, and the stated C61 symmetric power-counting bound under its hypotheses. This is not a proof of common forest compatibility, gauge-theory QAP, or BRST restoration.

## Checked statements

The bosonic finite-coordinate integration-by-parts identity has the displayed signs for exponent `−S+J·z`. The even-field chain rule and the graded BRST Leibniz formula correctly keep their domains separate; the latter uses the declared left/right derivative convention. For a local jet, varying a differentiated field gives a finite sum of derivatives of the local variation, so functional differentiation produces delta functions and their finite derivatives supported at the insertion point. The lattice formula correctly accounts for observable stencils. The Fourier-mode projection is explicitly retained, so the note does not mistake a smeared finite-mode contact for a point-local one.

For the C61 grading, the note retains ghost-number-one symmetric dimension five, including `cFF`, and excludes coupling/mass coefficients from loop-momentum degree. The half-edge/topology derivation gives

`ω_loop ≤ 4 − (E+Σ_j w_j) + Σ_v(d_v^poly−4)`

when propagating lines fall as `k⁻²`, source factors are external, and auxiliary `b` is eliminated or separately counted. The one-insertion bound is therefore at most `5−(E+Σw_j)`. The single-subgraph derivative-factor identity has the correct degree shift when the explicit momentum is an independent complete-boundary variable.

## Open requirements

The note treats the full renormalized field-variation locality result as conditional on common forest-map/degree/boundary compatibility, quotient gluing, decorated graph majorants, a local regulator-breaking limit and control of finite-mode projection remainders. It does not prove these hypotheses for C61’s varied-action, Jacobian, external-contact and edge-contracted graph families. It also does not derive the ghost-sector Berezinian or an all-orders BPHZ forest bound for the tensor/ghost theory. Consequently no QAP or Slavnov–Taylor locality conclusion is transferred from this bounded algebra review.

## Successor scope correction: FA4F991B

The successor `book/research/b12-local-polynomial-field-variation-luna-work.md`, SHA-256 `fa4f991bc298e7b61819edf87db7495847187fc1a8739f1458eb053e58803d95`, corrects my earlier over-narrow wording about insertion degree. B12's final theorem in proof companion cdeca §§16–17, 23, 29 explicitly allows arbitrary fixed finite-degree polynomial local vertices under its massive scalar, positive-edge-mass, complete-boundary, inside-first forest convention. Thus a fixed dimension-five insertion is within that *scalar graphwise convergence* result at Δ=0; no blanket nonnegative canonical-vertex-deficit condition is needed. Terra independently checked this paragraph and appended the transfer to `book/reviews/b12-c61-contact-grading-terra-audit.md`, current SHA `df29873861470beb21f58b920d9c30abf1d83e6a6c5b3ac65585158d9ef9d8e8`.

The transfer still does not identify C61's actual gauge/ghost graphs with the scalar-kernel convention. Fixed-ξ propagator decomposition and exact forest matching must be shown, and the compact-momentum B12 estimate is not itself a global source-momentum bound. No full QAP, Slavnov locality, or BRST-restoration claim follows.
