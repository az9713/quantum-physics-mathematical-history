# C62 restart checkpoint — 9 December 2026

## Assignment and boundaries

Author C62, “Gross and Wilczek: asymptotic freedom,” plus C62-prefixed source, proof, equation, figure, and verification artifacts. Do not edit shared metadata, plan files, CSS, other chapter files, or reviewers' originals. Do not preview or rehost the blocked chapters named in the parent instructions.

## Plan and dependencies

Plan record: `book/plan/chapters.json`, C62 sections 62.1–62.4: one-loop setup; divergent graphs/counterterms; beta function; running. Target is SU(N_c) with n_f fundamental Dirac flavors and no other matter, β(g)=−(g^3/16π^2)(11N_c/3−2n_f/3)+O(g^5). Plan edges include C44, C46, C48, C59 and B12. Do not read blocked C44/C46. C59 is a source-bounded author draft and is not accepted; derive the SU(N_c) traces needed here. B12 is unwritten; derive the regulator and scale steps needed here. C60 is unreviewed and must not be previewed; no result from it is needed. C61 is still in progress and not accepted; derive C62 gauge fixing, ghost determinant and background-field identity locally.

## Conventions being built

Euclidean continuation for the loop determinant; Minkowski signature η=(+---) for the stated physical theory. Hermitian generators with tr_F(T^aT^b)=1/2 δ^{ab}; [T^a,T^b]=if^{abc}T^c; C_A=N_c and T_F=1/2 will be proved. D_μ=∂_μ−igA_μ^aT^a and F from [D_μ,D_ν]=−igF^a_μνT^a. Beta convention β(g)=μ,dg/dμ at fixed bare coupling. Fixed massless active-flavor count; threshold matching is left to C63.

## Source work completed

Full original Gross–Wilczek PRL I inspected as four page images from `book/reviews/ch62-terra-gross-wilczek-original.pdf`: printed pp.1343–1345 contain their paper; p.1346 starts the separate Politzer Letter. Full 20-page PRD I original scanned copy at `book/reviews/ch62-terra-gross-wilczek-expanded.pdf`; visually inspected printed pp.3633–3635, 3637–3641, and 3651. Source records/pages and limits belong in `ch62-source-ledger.md`. The APS journal abstract supports its bounded νW₂ claim, but the full journal PDF remains uninspected. Separately, the complete 13-page SLAC-PUB-650 preprint scan was acquired by the independent reviewer and all pages were visually inspected in this author pass; see the ledger for version distinctions and scan hash.

## Mathematical route

Prove the one-loop coefficient independently by a background-field, Feynman-gauge proper-time calculation. Derive the constant commuting-background scalar heat kernel from the two Landau oscillators; expand through s^2; derive vector, ghost, and Dirac spin factors and their traces; explain why locality/background gauge invariance isolate the F^2 counterterm; derive its MS pole and the background Ward relation to Z_g; differentiate the bare coupling. Treat the short-s proper-time coefficient as a UV extraction with an IR regulator, not as a claim about unstable constant backgrounds. Then solve the one-loop flow and state the fixed-n_f, Q≫Λ domain.

## Immediate next step

Draft sections §62.1–62.8 and the original Landau-gauge reconstruction have been written. Continue from the state below; do not treat the manuscript as frozen until the independent reviewer returns a final-hash check.

## Current author state — 9 December 2026

- Manuscript: `book/chapters/ch62.html`; includes group-factor proof, explicit component-normalized gauge Hessian/gauge-fixing/ghost derivation, Euclidean determinant weights, derived Landau oscillator spectrum and degeneracy, covariantly constant heat coefficient, spin traces, MS pole/background Ward relation, fixed-nf beta/running, bounded history, six full solutions, sources and a responsive SVG.
- Independent reviewer Terra flagged and author has incorporated: component normalization for the quadratic Hessian; sequential equation labels; explicit oscillator Hamiltonian and guiding-center degeneracy; constant-Cartan field and color-weight contraction; covariantly constant heat-kernel scope; neutral-weight free limit; coupling-domain restrictions; exact one-loop interpretation of the anomalous-dimension integral; narrow Politzer chronology; expanded figure y range so the fermion line is not clipped. Reviewer asked for a stable candidate before final browser/print review.
- Original SLAC–MIT preprint `book/reviews/ch62-terra-slac1969-preprint.pdf`, SHA-256 `8d6ad9430879ffd875ba027aa70cded132f97f197c3f8ea4dbf3c46f6b7247da`, is a 13-page scan; all 13 pages have been visually inspected. C62 page renders are `book/research/ch62-slac1969-page-01.png` through `-13.png`. Its abstract/body use of W2 versus nu W2 is described by version and page.
- Figure generator `book/research/ch62-make-figure.py` generates desktop and stacked mobile SVGs and exact Fraction/Decimal data. Desktop SVG SHA-256 is `0fa091c91ee82aef1e9bbad54fe9a58557c2bcb18fe5677c1485991865b553ba`; mobile SVG SHA-256 is `c2a589b7bdca04d01955817bcaa2e777e9d7d0d4dee4035f4238717d284105ce`. Both raster inspections confirm readable labels and unclipped plotted contributions.
- Source, equation and proof ledgers have been rewritten to match the current manuscript and review obligations. The PRL scalar/quartic Eq. (9)–(11) follow-up C62-S01 is assigned by root to `math_s02_luna`, with Terra review after that author's current C53 review. The long paper's OPE/current-operator predictions and threshold matching remain explicit C63 obligations; no accepted dependency until review.
- Final repair candidate manuscript SHA-256: `87dfbd1ff2218bca07be52b68bf5eeeb2cb5e7f90f602e692d7aaeb24ca8a36d`. It replaces unsupported `\\slashed` TeX with the rendered `\\not\\!\\bar D` notation. The mobile figure source is screen-only so printing uses the compact desktop graphic; this removes a trailing blank page. Browser evidence in `ch62-browser-check-result.json`: 1440/390 viewports, 288 MathJax containers and 0 math errors, broken local links, page errors, failed requests or document overflow; the mobile viewport selects the stacked SVG; all six mixed details states open for printing and restore after. Print evidence in `ch62-print-check-result.json`: 13 A4 pages, no empty pages, all six complete solutions/headings present, zero out-of-bounds text, and zero red error pixels outside the intentionally red coefficient plot. Page 1, page 4 (including the Dirac operator), and page 9 (figure) were visually inspected; backgrounds are white and formulas legible.

Terra's bounded mathematics/history review and exact-hash browser/print check report PASS on `87dfbd1ff2218bca07be52b68bf5eeeb2cb5e7f90f602e692d7aaeb24ca8a36d`. His reports are `book/reviews/ch62-mathematics.md` and `book/reviews/ch62-history.md`. This is a reviewable C62 freeze for the chapter's one-loop gauge result; it does not close the distinct S01/C63 obligations listed below.

## Current boundaries and next queue

C62 proves only the no-scalar one-loop gauge beta coefficient and fixed-active-flavor flow. It does not establish confinement, mass gap, continuum construction, threshold matching, the PRL coupled scalar/quartic flow, or the full PRD OPE/current-operator results. Root assigned scalar/quartic follow-up C62-S01 to `math_s02_luna`, with Terra reviewing after the assigned author completes C53; C63 owns the still-open OPE/current-operator predictions and threshold-matching obligations. Once C62 has a reviewable freeze, proceed to C67 and then C72 per root's queue while preserving any repair duty.

