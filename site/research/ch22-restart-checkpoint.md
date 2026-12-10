# C22 frozen author handoff

The complete author draft is `book/chapters/ch22.html`.
SHA256: `0bfa8c90ce7dcc278b9561e24a7b26440c2c551ead2110438608c8887ac9664f`.
It contains 18 sections, 27 numbered equations, four quantitative SVG figures with inspected PNG companions, six complete worked solutions and 669 rendered MathJax expressions.

## Author checks actually executed

- `code/ch22_compute.py`: finite trace/product discrepancy 3.55e-15; canonical recurrence discrepancy 1.11e-15; saved number-equation residuals below 1e-12. All numerical Sommerfeld and virial samples lie within the proved bounds. Sampling is not a proof.
- `code/ch22_check.py`: desktop 1440 and mobile 390 both have zero broken local links, zero mathematical/page/image errors and no document-width overflow. All six solutions expand for print and restore their prior open states.
- Print PDF has 25 pages. Its first page and a page containing full solutions were visually inspected. All four generated figure PNG companions were visually inspected for axes, legends, scales and clipping.
- `research/ch22-static-check.json`: 669 balanced mathematical segments, 27 contiguous equation tags and 42 unique IDs. No raw-angle, control-character or brace issues. The generic skill checktex script recognizes dollar delimiters and reported zero segments; that output is not credited as mathematical validation.

## Source inspection

- Italian announcement: cover and all original scientific pages 145-149 inspected as images.
- German full paper: all eleven original pages 902-912 inspected as images.
- Dirac: controlling original pages 661-662 and 667-673 inspected as images. The later perturbation pages are not claimed read.
- Sebastiani and Cordella (2003): title page 71 and pp. 83-84 inspected as images. This is the accessed transcription of Fermi's 25 October 1926 letter and quoted later Dirac recollection. Neither letter manuscript nor Dirac's 1977 original was inspected.
- The German paper's May/November public-availability conflict remains explicit. Two literal printed formula inconsistencies are identified separately from corrected derivations. No invented erratum or rights claim.

## Next action

Root routes the frozen HTML, result/source ledgers, numerical output and original sources to separate different-model mathematics and history reviewers. No independent acceptance has been performed by this author.

C19's inverse-permutation convention is coordinated. C29 has received existing anchors `statistics-postulate`, `sector-projectors`, `slater-basis`, `grand` and `canonical`. The ledgers identify later spin-statistics, CAR, Heisenberg resonance, Fermi earlier entropy work, later contributions, life portraits and corpus obligations without claiming them complete.

Only assigned C22 artifacts were edited. No Git repository is present here. No publication, deployment or commit was made.
