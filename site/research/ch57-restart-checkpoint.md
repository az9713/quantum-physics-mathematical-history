# C57 author checkpoint

Updated 2026-12-09. Scope: `book/chapters/ch57.html` and `ch57-*` assets only. C50 remains frozen at `82ea283f6de5d49417cd0c6181ebfab53b0f3835c3c98f3ca0caf5bec778d871`; do not modify it. C57 final author freeze SHA256 `f3409518ffb1c9188f2ed92f90fafae2aca26d5996d3697860c19dc032f41965` (35433 raw UTF-8 bytes). Independent bounded mathematics, history/source and presentation/print reviews pass at this exact hash.

## Candidate history / delta

- Mutable prior reviewer hash prefix was reported as `07ea99b4…` (not an exact archived hash).
- Exact held candidate `19523c28dc66112dbe1439a6f9906d1df0366cbb8e9b521adb3b67d489bf48f9` had a 390px table overflow and omitted two closed solutions in print.
- `664448be04ac8d1372a14cf9ec32ba7a86acb24a65b2c8ce8e4dc0a0008b45c3` added beforeprint/afterprint state save/open/restore; Terra verified all five solutions in A4 print with mixed screen states restored.
- Final reviewed successor `f3409518ffb1c9188f2ed92f90fafae2aca26d5996d3697860c19dc032f41965` removes the duplicate Nishijima 1955 bibliography entry only. Terra independently verified that hash and passed the bounded review. Final successor `13d99255222e9f7442008af25f8d9a9c48d31668ef07cf84fa5c38c38d730cc5` changes only the stale top-line review-status sentence from the prior reviewed `f3409518ffb1c9188f2ed92f90fafae2aca26d5996d3697860c19dc032f41965`; Terra confirmed final 1440/390, MathJax, links, no overflow and 13-page A4 at the exact successor hash.

## Review records

- Mathematics: `book/reviews/ch57-mathematics.md`, bounded PASS at exact final hash.
- History/source: `book/reviews/ch57-history.md`, bounded PASS at exact final hash.
- Terra’s independent scripts and final print/browser artifacts use `ch57`-prefixed names.


## Scope and conventions

Gell-Mann: strangeness, flavor symmetry and the Eightfold Way. Sections: charge/strangeness accounting; explicit representation proofs; meson/baryon weights and restricted first-order mass ansätze; historical prediction, observation and later constituent-model distinction. Conventions: `S(s)=-1`, `S(anti-s)=+1`, `Y=B+S`, `Q/e=I3+Y/2`; Λ/Σ have S=-1, Ξ=-2, Ω=-3. Restricted charge relation to u,d,s sector. C58/C59 have this interface.

## Authored mathematical results

- `V⊗V̄ ≅ End(V)=CI⊕sl3(C)`, with trace splitting and direct simplicity proof for traceless matrices.
- `V⊗V⊗V=10⊕8⊕8⊕1`, with exchange decomposition, epsilon identification, explicit rank-eight map/image/kernel, and highest-weight/lowering irreducibility argument.
- Weight/charge rows for meson octet, baryon octet, decuplet, plus runnable figure/data generator.
- Baryon GMO relation derived directly in the declared projected anticommutator/commutator mass ansatz using standard `lambda_8=diag(1,1,-2)/sqrt(3)`. General reduced-matrix-element completeness is not claimed.
- Decuplet equal spacing derived in the declared one-body summed-hypercharge ansatz; `A_8` is explicitly the one-index generator `Y=diag(1,1,-2)/3`, so no hidden normalization factor. General first-order uniqueness is not claimed.
- Five complete worked solutions.

## Source boundaries

See `ch57-source-ledger.json`. Direct page-image inspection includes Gell-Mann 1953 pp.833–834; Gell-Mann 1956 pp.848, 851–859, 865–866; CTSL-20 printed pp.4–5, 13–17, 22; CERN 1962 p.805 and contextual p.806. The 1953 Gell-Mann note is isospin-based; 1956 already mentions Ω− as a possible singlet; the 1962 CERN decuplet mass is conditional. CTSL-20 treats its auxiliary triplets as mathematical. Nishijima 1955 and several other historical trails are publisher metadata/indexed text or reproduced opening pages only; do not claim full-page inspection or priority beyond the recorded scope. Barnes is a one-event candidate with reported uncertainty and deferred systematic assessment.

## Quantitative artifacts and completed checks

- `book/research/ch57_compute.py` regenerates `ch57-weight-data.csv`, `ch57-weight-diagrams.svg`, and `ch57-figure-manifest.json`; all dimensions, charges, row counts, 1685 MeV extrapolation, 1686 MeV candidate, and 1/12 uncertainty ratio were recomputed.
- Static checks: no non-whitespace control bytes, duplicate HTML IDs, missing fragment anchors, or missing local links.
- Chrome rendering before print-script repair: 272 MathJax containers, zero MathJax error nodes/raw delimiters/failed images; desktop document width equals viewport (1800 CSS px); 390 CSS px mobile page document/body width is 371 px (no overflow), with figure and notation table in their own horizontal scrollers. Print media emulation yields white page background, black text, and print-sized figure. The previous actual PDF test exposed only three of five solutions; current held candidate contains the beforeprint/afterprint state-save/restore repair. Terra must rerun a mixed-open-state PDF test and confirm all five solutions print while the screen states restore exactly.
- Figure data and SVG hashes are in `ch57-figure-manifest.json`.

## Review state and remaining obligations

Bounded acceptance is complete at the exact final HTML hash. The mathematical ledger retains the open question of completeness for unrestricted first-order reduced mass operators; chapter conclusions remain restricted to displayed ansätze. The source ledger records original-page gaps and other bounded-access trails. These are documented limits, not claims of exhaustive primary-source reconstruction.
