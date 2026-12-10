# Independent history and source review — Chapter 69

**Reviewed chapter SHA-256:** `f5698a94bd3dae45735a85ec860e486abe925d37ef1eafcc5cf6c4dd3bc40621`  
**Disposition:** bounded source-history PASS. I checked the primary passages named in the chapter against the local page images and the corresponding text. The review does not claim complete coverage of the 1913 volume or general history of relativity.

## Primary-source passages checked

- **Einstein and Grossmann, *Entwurf* (1913).** I inspected the local title page `book/research/ch69-entwurf-title.png` and Grossmann's printed p. 23, `ch69-entwurf-grossmann-p23.png`. The title page explicitly assigns “I. Physikalischer Teil” to Albert Einstein and “II. Mathematischer Teil” to Marcel Grossmann. Printed p. 23 opens Grossmann's mathematical section, describes its use of mathematical tools for gravitation, and names Christoffel, Ricci, and Levi-Civita. The chapter says only that the inspected pages establish those printed attributions and references; it correctly calls the work a precursor and does not attribute the final 1915 equations to it. The local 91-leaf archive mixes original scans and later retypeset matter, and the chapter explicitly says it has not read or inspected every page as an original facsimile.
- **Einstein, “Die Feldgleichungen der Gravitation” (1915), pp. 844–847.** I visually inspected all four page images (`ch69-einstein1915-page1.jpg` through `page4.jpg`). The heading on p. 844 identifies the 25 November 1915 meeting. Page 845 prints Einstein's trace-adjusted matter source in his notation and his coordinate-condition presentation. Page 847 carries the printed distribution statement “Ausgegeben am 2. Dezember.” The chapter's use of these dates and its warning that the original (G_{im}), metric conventions, and curvature notation are not literally the chapter's modern equation are accurate and appropriately limited.
- **Schwarzschild, “Über das Gravitationsfeld eines Massenpunktes nach der Einsteinschen Theorie” (1916), pp. 189–196.** I visually inspected all eight local source-page images (`ch69-schwarzschild-page-1.png` through `-8.png`). Printed p. 189 states “Vorgelegt am 13. Januar 1916”; that is the presented date stated in the chapter, not a conflation with the later volume session/date. Printed p. 191 shows the variable change chosen to make the volume element/Jacobian unity. Printed p. 194, Eq. (14), gives the line element with (R=(r^3+\alpha^3)^{1/3}), as crosswalked in the chapter. Printed pp. 195–196 discuss geodesics; p. 196 derives the circular-orbit law in its own radial variable. The modern areal-radius translation and (r_s=\alpha) are identified as the chapter's crosswalk. The chapter does not project the later ingoing extension or global black-hole interpretation into Schwarzschild's paper.

## Successor and review boundaries

The current chapter hash matches the recorded reader/print successor `f5698a94…`. I checked the current print handler, which opens each solution for printing after saving its prior state and restores that state afterward. The exact-hash reader artifact reports no 1440/390 overflow, 178 MathJax nodes, zero math/page/image errors, and restoration of mixed solution states after PDF output; the existing 8-page PDF and desktop/mobile screenshots are recorded in the ledger. The prior math-reviewed HTML (`3969903376…`) is not present as a separate local snapshot, so I cannot independently byte-diff the complete prior and current files; the ledger describes the successor delta as the print-behavior script. No historical claim depends on that script.

No historical correction is required by this bounded review. The chapter appropriately separates the primary documents' own notations and statements from modern derivation. It makes no claim that the 1913 volume was fully source-audited and no claim about the 1915 Schwarzschild–Einstein correspondence beyond the printed proceedings evidence reviewed here.

### Source records

- 1913 archive: `https://zenodo.org/records/7092832`; locally inspected title page and printed p. 23 only.
- Einstein 1915 page images: `book/research/ch69-einstein1915-page1.jpg` through `page4.jpg`; all four inspected.
- Schwarzschild 1916 source: `book/research/ch69-schwarzschild1916.pdf`; eight local page images `ch69-schwarzschild-page-1.png` through `-8.png`, all inspected.
