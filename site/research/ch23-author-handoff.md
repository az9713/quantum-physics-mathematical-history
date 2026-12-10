# C23 author freeze handoff

Author manuscript: `book/chapters/ch23.html`

SHA256: `1916fe9056022c95cdcca570beb01a8dc10908443e60502372878d97b0c76011`

Status: complete author manuscript with executed author checks. Different-model independent mathematics and history reviews are required and pending. This file does not grant acceptance. C15 was preserved at its separate frozen hash `c335dfa5543f7f0560b3a1de449b0f28daf5e3462881ff2240936e9cdc472e52`.

## Coverage and proof interfaces

Fifteen sections, thirty numbered equations, twelve boxed proved results and seven fully worked problems. No required proof is assigned to a future appendix or exercise. The finite/countable tensor, compact-positive spectral lemma, Schmidt expansion, partial trace and bounded local operation proofs are supplied locally. Their physical Born and update assumptions are distinguished from the algebra. C14 supplies only the existing trace convention and self-adjoint line position/momentum realizations; C17 supplies explicitly labeled probability/update postulates, C18 a same-state preparation bound, C19 finite spin conventions. C13's actual complete Hermite oscillator spectrum is used for the original oscillator counterexample, whose ground state is also recomputed locally. These author interfaces do not confer independent acceptance on prerequisite manuscripts.

Useful stable C23 anchors:

- `#subsystem-commutation`: bounded local tensor operators and projector Born probabilities.
- `#schmidt-theorem`: separable finite/countable Schmidt expansion, including the compact spectral lemma and convergence proof.
- `#partial-trace`: positive trace-one operator decomposition, construction, uniqueness and bounded expectations of the reduced operator.
- `#no-signalling`: specified finite/countable bounded Kraus families with strong positive completeness; invariance of the remote marginal, including convergence. No general representation theorem for every physical operation is claimed.
- `#ensemble-theorem`, `#maximum-steering-weight`: finite ensemble realization and exact inverse-form-domain condition for a countable target. The infinite-support counterexample explicitly restricts the original informal generalization.
- `#epr-distribution`: original continuous distribution, its nonnormalizability and the precise premises of the EPR inference.
- `#gaussian-covariance`, `#gaussian-inference`, `#gaussian-purity`: normalized approximation, full covariance, actual conditional laws, reduced kernel, purity, free evolution and divergent-resource/weak-limit estimates.
- `#pointer-model`: declared translation-pointer interaction, its initial-state assumptions and scoped noise/disturbance product.
- `#matched-observables`, `#evolving-matches`: finite transpose identity, unequal-weight obstruction and time-evolved matched observables; original continuous polynomial relation explicitly formal on Schwartz functions.
- `#chsh-bound`, `#quantum-chsh`: stochastic measurement-independent factorizable model bound, commuting bounded-contraction quantum bound, operator-square identity and normalized saturating singlet.
- `#decoherence-algebra`: specified orthogonal record/environment model; exact reduced offdiagonals and trace norm. Closed unitary evolution preserves global purity and does not select an outcome. This is the C24 handoff, communicated to its current author.

## Historical inspection and limits

Controlling original page images actually inspected: EPR 1935 pp.777–780 (all4); Bohr reply pp.696–702 (all7); Schrödinger German installments pp.807–812,823–828,844–849 (all18); Cambridge 1935 pp.555–563 (all9) and1936 pp.446–452 (all7); Bohm–Aharonov1957 pp.1070–1076 (all7); Bell1964 pp.195–200 (all6); CHSH1969 pp.880–884 (all5); Cirelson1980 pp.93–100 (all8). Author archive timeouts were resolved by a public archived capture of the original Cirelson scan. Cambridge publisher download covers and other articles in the Yale compilation are not claimed as original technical inspection. All coauthors, installments, DOIs and page/equation use are recorded in `ch23-sources.json` and the manuscript references.

The CHSH1970 erratum was accessed as original web text: it adds funding acknowledgment, not a changed inequality. Local PDF access failed, so no erratum page-image inspection is claimed. The original1969 article's additional detection-sampling premise and later model assumption are separated. The original optical data are not re-reduced. Bohm's1951 book is identified through the1957 primary citation trail, not claimed newly inspected in full. Only the selected bounded CHSH instance is proved here; Cirelson's broader announced theorems are not claimed reconstructed.

No claim is made that a privately preferred Einstein formulation differed from the published EPR paper; no uninspected1935 letter is used to claim that or a friendship/rivalry. Small official Vienna1926 letter thumbnails could be viewed for identity, but full text collation was blocked; the failed request and uninspected correspondence remain explicit. The author manuscript uses actual Cambridge acknowledgments for Born/Dirac communication and Imperial Chemical Industries support. Full life portraits and complete scientist corpora remain separate book obligations.

## Executed verification

`python -X utf8 book/code/ch23_compute.py` passed on the frozen hash. Exact Pauli/singlet tensors, CHSH square and spectrum, all16 deterministic extrema, finite ensemble reconstruction, countable target weights and a nonunitary local channel were checked symbolically. Gaussian covariance symplectic identity, conditional variances and matched free evolution have zero symbolic residual; independent quadrature checks use absolute tolerance2e-10. The finite selection-bias example and every numerical problem value were executed. Code, complete sampled figure inputs, environment, units and tolerances are retained.

`python -X utf8 book/code/ch23_check.py` passed on the frozen hash in Chrome159.0.8154.58. At1440 and390 pixels all510 actual backslash-TeX expressions render, with no MathJax error nodes, page errors, failed figures or document-width overflow. All79 local links/anchors exist;58 IDs are unique. At390px39 wide displays scroll locally. Both SVG computed bboxes stay within their viewboxes. The36-page A4 PDF opens all solution details, shows solutions, fits display SVGs and restores the original detail states. Representative original/final print pages, final SVGs/PNGs, desktop proof crops and mobile left/right figures were visually inspected. The final print root overrides dark color scheme so margins remain white.

Bounded generic mechanical checks `check_proofs.py`, `check_prose.py`, `checklt.py`, `check_svg.py` returned no hard issue. Their scope is limited: the generic less-than/greater-than parser does not identify these backslash math segments, and the generic adjacency checker is not a mathematical audit. The chapter-specific parser and actual MathJax render supply the stated510-expression validation. No author check is an independent review.

## Files and next action

Source/result/equation/notation/remaining ledgers: `book/research/ch23-sources.json`, `ch23-results.json`, `ch23-equations.json`, `ch23-notation.json`, `ch23-remaining-obligations.json`.

Verification: `ch23-validation.json`, `ch23-computation-results.json`, `ch23-figure-data.json`, `ch23-figure-manifest.json`, actual `ch23-print-check.pdf`, and prefixed screenshots. Figure manifest records code/data/output checksums; figures are original computations, not measured data or copied archival illustrations.

Next: root assigns different-model independent mathematical and historical reviewers against this exact HTML hash. Preserve the frozen manuscript during review. Implement only actual findings in owned C23 files, rerun affected checks, record a new freeze and request substantive independent recheck. Never infer full-corpus or whole-book acceptance from this local handoff.

## Independent findings repaired

The first independent mathematics read identified substantive qualification and source-translation defects. All routed findings are repaired; author verification is complete, substantive independent recheck is pending. See `ch23-repair-report.md` and executed `ch23-repair-check-results.json`. The initial historical pass applies to its recorded prior hash, not automatically to the changed technical-source exposition. Root has been asked to route a bounded recheck of those additions.

## Independent mathematical recheck received

The independent reviewer saved `book/reviews/ch23-mathematics.md` and `book/research/ch23-review-1916fe90.json`, granting bounded mathematical PASS at the current1916fe90 freeze after substantive recheck. The complete report was read. No unresolved blocker is reported within its stated scope. Earlier pending-recheck descriptions above record the repair workflow; this paragraph supersedes them for current mathematics status. Root was notified and asked to route a bounded historical recheck of the technical-source additions. The author does not grant whole-chapter, full-corpus or whole-book acceptance. HTML remains unchanged.
