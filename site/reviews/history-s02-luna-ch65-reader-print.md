# C65 independent reader, figure, and print check

**Verdict:** bounded reader/figure check passes for exact frozen chapter bytes `00dab0eef12e37f0f8610e089dfe5b8f9fa84c69fdb49c721039ca5cfa1c6038`. The two figures render and the chapter fits both tested viewports. The print output needs a margin repair before it is printer-safe: text is positioned at the physical page edge throughout the 12-page A4 PDF.

## Exact artifact and method

- `book/chapters/ch65.html` and `book/research/ch65-author-freeze.html` both hash to the requested freeze SHA above before this check.
- Ran an independent local Playwright/Chromium 159 check and generated only reviewer-prefixed artifacts: `book/research/history-s02-luna-ch65-reader-check.py`, `-report.json`, `-opening-1440.png`, `-opening-390.png`, figure viewport crops, `-worked-screen.png`, `-worked-last-problem-screen.png`, `-print.pdf`, `-print-contact.png`, and selected rasterized print pages. The script records the exact HTML hash and checks MathJax, console page errors, figure loading and document width.
- The figures are the actual loaded chapter assets `ch65-matching.svg` and `ch65-pion-partial.svg`, not stand-ins.

## Reader and figure findings

- At 1440 CSS px, document width is 1440, the main column is 920 px, and both figures fit their 864 px figure region. At 390 CSS px, document width remains 390; both figures have a 354 px viewport and a 680 px image, with horizontal scrolling contained inside each figure. The four left/right screenshot pairs confirm that the figure content is reachable at both ends without widening the document.
- All 225 MathJax containers render at both widths, both figures load at both widths, and the browser reported no MathJax or page errors.
- The rendered worked-problem section includes all four problem statements and all four solution paragraphs. The final problem's solution is visible at the scrolled screen capture; the print content check also finds distinctive solution text from each of the four answers.

## Print finding requiring repair

- The generated PDF is 12 pages, with each page measuring 595.92 × 842.88 pt under Chromium's A4 export. Every page has zero *word-boxes* outside the page under a 0.2 pt tolerance, and captions appear on the figure pages (pages 3 and 8). Pages 11–12 contain all four worked solutions; pages 3 and 8 show the actual figures at print width.
- The PDF nevertheless has **no horizontal page margin**: extracted text begins at x=0 pt on every page. Many pages have less than 1.6 pt of right clearance; page 7's maximum word extent is 0.025 pt past the right edge and page 12's is 0.124 pt past. Vertically, some content begins only 0.076 pt below the top. The rendered page images visibly place the title and body text flush against the paper edges. This is not a robust printable layout and risks clipping on ordinary printers.
- Cause in the current styles: `book/book.css` sets `body{margin:0}` and, in the print rule, `main{margin:0;padding:0}`; no `@page` margin rule supplies a printable inset. A suitable chapter-local correction is an A4 `@page` rule with explicit margins (for example, 10 mm sides and 12 mm top/bottom), followed by regeneration and visual inspection of all pages and figure/solution breaks.

This check is limited to the frozen C65 reader and print presentation. It is not a scientific or historical acceptance, and it does not close the source gaps in the separate C65 reviews.
