# B12 proof companion: exact-hash typeset review

## Verdict and files

Bounded PASS for the mapped mathematical transcription and reader/print presentation at the exact current proof companion SHA-256 `cdeca89533685a833c6390754c8a4e9cd6f00c1af2a1e2c67b09e5ea1ff3acb6`. The live file `book/bridges/b12-forest-proof.html` and snapshot `book/research/b12-forest-proof-freeze-cdeca895.html` have identical raw hashes. Main B12 remains `146601d12d082f1e34a61c3a5cc7783238dc7329afcf661827d6d43ceeadc318`.

This is a narrow successor review of the formula typesetting, current reader and print. It transfers the mathematical/source-scope review in `b12-forest-reader-luna.md` to this proof companion because the mapped expressions were checked against the 29 exact source components and no proof hypothesis or source claim was added. It does not claim source-corpus completion or acceptance of any result beyond the stated massive scalar finite-kernel convention.

## Typesetting and source binding

All 29 component hashes in `book/research/b12-forest-proof-inputs.json` match the current component files. I parsed the explicit plaintext-to-TeX map and occurrence inventory: all 178 mapped instances (168 map keys, with repeated/equivalent keys accounted for) occur as the expected TeX fragments in the HTML; there were no mapped-formula mismatches. The rest of the 507 MathJax fragments are existing unexpanded math source, not unaccounted map entries. The mapped items include graph cycle ranks, ordered-sector variables and powers, determinant/tree/two-tree identities, converter factors, Gaussian means/covariances, Taylor remainders and the non-aligned induction exponents. The transformation is documented in `book/code/b12-forest-math-map.py` and `book/code/b12-build-forest-proof.py`.

The author’s successor note records that this version additionally typesets selected graph/Gaussian/converter/Taylor/scale-transfer expressions and the interior/exterior cycle-set names, with proof hypotheses and source boundaries unchanged. The source-status claims remain bounded: Hepp and Zimmermann are not described as fully reconstructed or visually collated; the other cited historical sources retain the page/preprint/abstract limits recorded in the source ledger. The chapter does not claim equivalence to every historical forest prescription, a general QAP, or gauge/BRST results.

## Reader and print checks

I independently checked the current main page and proof companion in Chromium 159 at 1440 px and 390 px, then exported both to A4 PDF. Both rendered with viewport-width documents, zero MathJax/page errors, duplicate IDs or broken local links. Main B12 rendered 403 MathJax containers and 15 pages. The proof companion rendered 507 MathJax containers and 41 pages. The companion’s measured minimum word bounds were 28.50 pt left, 34.58 pt top, 28.21 pt right and 38.72 pt bottom.

I inspected a contact sheet of all 41 proof pages, and inspected pages 1, 20 and 41 at readable scale. The opening equations and theorem scope are legible; the midpoint’s Gaussian covariance formulas are correctly contained; the final proof page is text-dense but remains within its margins and is not clipped. The 390 px full-page capture was inspected for overflow, and the reader metrics confirm document width equals the viewport.

Evidence: `book/research/history-s02-luna-prefixed-b12-reader.json`, `book/research/history-s02-luna-prefixed-b12-proof-contact-current.png`, the corresponding prefixed desktop/mobile captures and A4 PDFs, and `book/code/history-s02-luna-prefixed-b12-reader-check.py`.

## Boundary

This review binds to exact hash `cdeca895...3acb6`. It does not enlarge the mathematical scope or source claims in the predecessor review. The original Hepp/Zimmermann proof trail remains source-limited; standard-prescription equivalence, other forest conventions, general QAP and gauge identities remain separate obligations.
