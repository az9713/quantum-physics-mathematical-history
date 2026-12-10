# C65 successor binding and print recheck

**Binding:** the author’s repaired C65 successor is `589EA95DC1AA1F2BFCAAC98698741CDF99058662E1A9B57B398A7B2355E94B04`; both the live chapter and `ch65-author-freeze-589ea95d.html` have this hash. I verified the predecessor author freeze was still `00DAB0EEF12E37F0F8610E089DFE5B8F9FA84C69FDB49C721039CA5CFA1C6038` and independently compared the two snapshots. After replacing their single inline `<style>` element, the complete HTML is byte-for-byte identical. The only delta is print CSS: explicit A4 page margins (12 mm vertical, 10 mm horizontal), white print background and a zero minimum width for display-math SVGs.

The previous independent history report (`ch65-history.md`, SHA-256 `C18DA0F02A09C5DAB3F8127A92D7E82B2E7D1701DAD62856952336CFB387B1A3`) and mathematics report (`ch65-mathematics.md`, SHA-256 `1632A1C7163ECCB3763BA0749B7180E1702DCE387B815B98F7DD273739484F77`) were bound to the predecessor. Because every non-style byte is unchanged, their historical and mathematical findings transfer to this successor without re-review of source claims or derivations. Their source gaps and bounded scope are unchanged.

## Independent successor presentation check

- Fresh Playwright check on the exact successor bytes: Chromium 159; 1440 and 390 CSS px; 225 MathJax containers render in each; no page errors or MathJax errors; no document-width overflow; both figures load. At mobile width the 680 px figures remain horizontally scrollable inside the 354 px figure frame; the document stays 390 px wide.
- The new print PDF is 14 pages. I inspected the 14-page contact sheet, plus full-resolution pages 1, 4, 9, 13, and 14. Both scientific figures and captions fit on their print pages. All four worked problems and their solution paragraphs appear on page 13; the source section continues onto page 14 without clipping.
- PyMuPDF finds no word-box outside any page. Across all 14 pages, minimum measured clearances are 28.35 pt left, 28.35 pt right, 34.58 pt top, and 41.72 pt bottom. Page 1, both figure pages, and the worked-solution page visibly have useful white margins. This resolves the predecessor’s zero-margin printing defect.
- The independent browser/PDF record and visual evidence are in `book/research/history-s02-luna-ch65-589ea95d-report.json`, `history-s02-luna-ch65-589ea95d-print.pdf`, `history-s02-luna-ch65-589ea95d-print-contact.png`, and the `history-s02-luna-ch65-589ea95d-print-page-*.png` selections.

This is a reader, figure, and print check plus narrow hash transfer, not a new full mathematics/history review or whole-chapter acceptance.
