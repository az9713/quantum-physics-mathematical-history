# C16 frozen author manuscript for distinct-model review

Manuscript: `book/chapters/ch16.html`.

Frozen SHA256: `0cae2b60410942129495497996abc278fc76d75aa2c6b5418be68b0e37f83677`.

Status: full author draft, not self-accepted. Parent owns routing, review reports, acceptance and book-wide integration. Preserve the separate mathematical and historical verdicts. The mathematical reviewer has begun independent reconstruction and sent located findings; the final frozen-hash verdict remains the reviewer's responsibility.

## Written extent and exact interfaces

Sixteen substantive sections plus original-source notes; 55 numbered equations, 13 boxed propositions/theorems, 15 ledger claims including two unnumbered auxiliary/model reconstructions, seven problems with full solutions, three quantitative figures. The original sections16.1–16.8 were retained and repaired; the continuation does not substitute an abbreviated survey.

The main chain is free Fourier/domain setup; outgoing/incoming Green sign and compact-source resolvent limit; integral/boundary equivalence; a bounded compact-potential contraction theorem with explicit Born remainder; stationary detector flux; step transforms; optical theorem and second order; exact radial matching and uniform weak-coupling low-energy limit; finite Hermitian channels and reciprocity; fixed-s-wave sharp-screening Coulomb logarithmic phase; one-dimensional ordered factorial construction; hydrogen1s→2s/Cartesian2p form factors and integrated Born cross sections.

Original-paper reconstructions also include discrete/continuous mode weights and free-box phase-space counting, the angular endpoint integral, the provisional excluded-core dipole/Ci ray model with its explicit limitations, and the auxiliary real-wave energy balance. No bare original convergence assertion is silently promoted to a general theorem.

C17 interface, communicated to its owner: `ch16.html#finite-channels`, Theorem16.9, equations16.29–16.32; density-normalized amplitude f_ba has differential cross section (k_b/k_a)|f_ba|². Flux-normalized amplitude is sqrt(k_b/k_a)f_ba for open channels. Conservation/real-symmetric time reversal: `#channel-optical`, equations16.33–16.34. Assumptions are finite N, bounded compact Hermitian matrix potential, row-sum alpha_N<1, and a nonthreshold incident open channel. No dependence on unrepaired C15 hydrogen-domain claims: five target functions are normalized and verified directly.

## Actual source inspection and provenance

`ch16-source-ledger.json` is the controlling edition/access ledger; `ch16-original-extraction.json` records IA master and own-article hashes. C17's whole-volume masters were read without modification. No archival facsimile is embedded in the reader on a presumption that public viewability grants reuse permission.

* Born preliminary original German: all five pp863–867 viewed. Original p865 contains the square correction footnote; p866 qualifies the stronger determinism conclusion. Volume37 original contentsVII says issue12 closed10July1926, distinct from receipt25June1926 and modern publisher December metadata.
* Born long original German: own25-page extract `ch16-sources/born1926b-original-german.pdf`, SHA256 `798f1afbef2192f1ff2a73fe7990d89171c62e7adf248a8640351401f4af1ff6`; all25 original pages803–827 viewed, with local images `ch16-born-original-803.png` through827. Receipt21July1926; original contentsVII says issues11–12 closed14September1926. The earlier Princeton401/SpringerHTML failures are historical retrieval records, not a remaining access gap.
* Delphenich English translation retained as a separate, explicitly renamed source `born1926b-delphenich-translation.pdf`. Its header1927 is not copied as the original journal year. The original now controls comparisons.
* Born Göttingen hydrogen paper: all15 original pages146–160 acquired from GDZ and viewed. `ch16-gdz-manifest.json` stores page URLs/hashes. Volume designation1926; page146 explicitly says presented14January1927. Original page160 says atomic-hydrogen measurements were unavailable for testing.
* Born1927 statistics: original issue PDF from Elbląg; all article pages238–242 viewed. Issue headers date11March1927. DOI10.1007/BF01504193 verified with publisher/Crossref; separate metadata record in `ch16-crossref-metadata.json`.
* Wentzel: own original extract590–593, all four pages viewed; receipt19November1926, original contentsVI issue8 closed22December1926. The IA volume identifier says1927 because the volume spans November1926–January1927. Crossref's August1926 month field predates the printed receipt and is not used as actual availability. DOI10.1007/BF01390457 metadata verified. Born146's acknowledgment is the evidence for his advance knowledge; no private relationship inferred.
* Lippmann–Schwinger original: images469,473–475 viewed, particularly stationary equations1.57–1.61 on474. Complete variational theory is not claimed reconstructed.
* Born Nobel lecture: official accessed English retrospective, opening page and printed257 viewed. Scholarly biography and catalogue entries have separately labeled, bounded uses. Original Einstein letters, Dymond's letter to Franck, legal/pension files, and a full later Born corpus have not been read and are not represented as inspected.

Editorial issue closure is not relabeled as actual public-availability day. Modern metadata conflicts remain visible.

## Source-reconstruction repairs requiring final reviewer recheck

1. The inherited inline-delimiter and MathJax-config loss was repaired. Final browser finds955 math expressions and no errors.
2. The mathematical reviewer located the printed PLUS before the rational term in Göttingen p158eq41. Direct integration requires MINUS. At the threshold y=4/3, the divided log is9/4 and rational term1575/1024: printedPLUS gives3879/1024, requiredMINUS729/1024. The source's rounded prefactor gives14.94930234375 fromPLUS, explaining its p159eq43 value14.9; direct angular integration gives2048/729≈2.80932784636 in sigma/[pi b²(L/K)]. No cause or uninspected erratum is inferred.
3. Compare the entire p159eq44 expression, not inconsistent log conventions. In units K²sigma/(pi gamma²b²), printed44 is4.26[1−(24/23)log(d_star/(3K))]. Modern16.54 is(256/c^5)[log(3K/d_star)−25/24]+O(K^-2), c=9/4. The log coefficients4.44521739130 and4.43943165845 are close and the source is rounded; the material constant difference is+4.26 versus−4.62440797756. The chapter and executed numeric record now state this correctly.
4. The historical dipole ray functional now conjugates its entire original time convention, including the prefactor. In current convention it has+1/(4pi² i k_b) times the swapped-exponent integral and resulting−i mu(D_ba·n)A/(pi²k_b hbar²). Its squared angular weight is unchanged. D_ba includes the SI Coulomb factor and has dimensions energy times length². This formal historical ray functional is explicitly not the exact3D f theorem.
5. Problem16.6 now explicitly assumes A=F nu_T epsilon>0 and backgroundB>=0.

## Executed author checks

`book/code/ch16-compute.py` → `book/code/ch16-results.json`:

* Step transform vs radial quadrature: max absolute difference8.66e−15.
* Second-order optical overlap integral vs angular Born-square integral: differences at ka0.2,1,3 at most1.39e−17.
* Exact s-wave |S0|−1: max3.33e−16; Born angular average comparison7.19e−14. Sampled exact/Born-average error stays below the proved uniform bound, max ratio0.45059. These samples supplement the analytic bound.
* Hydrogen integrated formula vs independent angle quadrature: largest relative discrepancy2.06e−12 over printed checks. Near-threshold ratio approaches2048/729. High-energy remainder check atK1000 is1.39e−13 in sigma/(pi b²).
* Three figures use saved equations, units/inputs/environment, deterministic SVG ids and omitted timestamp metadata. Current hashes are recorded in `ch16-figure-manifest.json`. All three desktop figure screenshots were actually viewed. The figures contain model calculations, no empirical dataset.

`book/code/ch16-html-audit.py`: delimiter nesting/matching and every local file/anchor link pass. Actual delimiter style is backslash parentheses/brackets; a dollar-only checker must not be mistaken for coverage.

`book/code/ch16-validate.py` → `ch16-validation.json`: actual Chrome159 browser,1440/390 widths;955 MathJax containers, zero math errors, all images loaded, document widths exactly1440/390, no page errors. Wide equations/figures scroll locally on mobile. All three external SVG getBBox checks fit the viewBoxes; actual final figures were viewed. Print opens all seven solutions and restores the original mixed open/closed state. A print-check PDF is retained as evidence, not a separately typeset publication.

Skill prose/proof-adjacency advisories report zero flags. These are author checks, not independent mathematical or historical acceptance.

## Explicit later obligations and limits

The finite compact-potential theorem is not general asymptotic completeness or a general packet-preparation theorem. Coulomb result is fixed-energy/fixed-s-wave/sharp-screening only, not the full angular amplitude or its forward distribution. The hydrogen target integrals are exact, while scattering use is first order without a remainder for the singular, noncompact atomic interaction; dipole tails violate the simple absolute contraction bound. Exchange, ionization, complete target truncation control, and polarimetric inference remain assigned book extensions. A full Born life portrait and later quantum-relevant contribution corpus remain separate obligations. See `ch16-plan.json`; do not hide these by labeling a bounded review complete.

No other chapter, shared bibliography, plan, production state, stylesheet or reviewer-owned file was edited. No publication/deployment or external personal message was performed.
