# C39 author checkpoint

Updated 2026-12-09. Assigned ownership: `book/chapters/ch39.html` and `ch39-*` assets. Root owns shared book metadata and acceptance.

## Author candidate

- Exact chapter SHA256: `08a456bc3f0756377f9fbc0fd44abe2d9972e1aad8cabff9b94fb9711054a4c9`
- 134,116 bytes; 15,647 whitespace words; 20 main sections; 49 equation blocks; six fully worked problems; three computed figures.
- Status: held frozen candidate sent for independent root review; not accepted or complete. Previous checkpoint hash `a0dfde409a2030c3d7d9c475afd0ad65e9832ebb36f66b7ccaab3c3a25ac9ea1` remains in ch39-current-state.json history.

## Checks completed

- Static HTML: unique IDs; no missing local fragment targets; 48 balanced display delimiters; 853 balanced inline delimiters; no replacement character.
- Browser at 1440 and 390 CSS pixels: no horizontal overflow; MathJax loaded with 913 containers and zero `mjx-merror`; zero broken images, console errors, or page errors.
- Print state: all six solutions opened for print; an alternating open/closed pre-print state was restored exactly afterward.
- Generated A4 PDF: 34 pages, no blank pages or replacement characters. Page contact sheets for all pages and selected high-resolution pages were inspected. Six solutions, source list and conclusion appear in the print output. PDF hash after the latest source-wording update and print pass: `0a5f554c1fcf8262f28d8cd261bafa9bc96fbce4e2349a4886e97236718caca6`. The reflow of (39.44) was rasterized and visually checked on p. 29; all terms and the equation number fit.
- Figures rerun from `book/code/ch39_compute.py`. The bound-proton legend now says “Free-proton low-energy coefficient”; all C39 figure hashes are recorded in `ch39-figure-manifest.json`; bound-proton rendering inspected.

HTML bytes are held unchanged at SHA256 `08a456bc3f0756377f9fbc0fd44abe2d9972e1aad8cabff9b94fb9711054a4c9` while Terra completes full review.

## Source and review matrix

| Source or requirement | Status |
|---|---|
| AF34 original pp.483–500 | All 18 article pages inspected; methods, chemistry, calibration and bounded contemporary theory noted |
| AF35 original pp.522–558 | All article pages inspected; pp.551–555 uranium chemistry presented as provisional, distinct from later fission |
| Fermi 1936 paper | Edited 1962 Italian reprint and Temmer translation labeled as edited, not first-edition facsimile. Eq.16 displacement derivation includes correlated energy-angle factors and endpoint terms. Eq.20 is explicitly marked erroneous by editor, left unclaimed pending Marshak Eq.108. |
| Fermi 1947 Science | All original pp.27–32 inspected; nonlocal Gaussian source smoothing distinguished from local thermal diffusion illustration |
| Hahn–Strassmann 1939 | All five original pages inspected; chemical identification described separately from fission interpretation |
| Meitner–Frisch / Frisch 1939 | Native page scans not inspected; Nature article texts consulted online; sources/citations disclosed |
| Bethe–Peierls 1935 | Original pages 146–156 and 176–183 read; opening pages occur below preceding articles on PDF page 2 and are now inspected; cited context only |
| Bose 1936 lecture / 1937 print | All seven English collected-paper reprint pages read; p.191 gives Calcutta University Science College venue; reprint language does not establish original lecture language; treated as contemporary reception including superseded transuranic interpretation |
| Chadwick 1932 | Author inspected all original pp.692–708 and derived the head-on recoil relation and rounded mass estimate in (39.46)–(39.47); Terra independently checked their algebra |
| Terra full review | Terra presentation check passed on the immediately prior equation-only successor; current AF35 wording successor is awaiting recheck |

## Remaining source assignments

1. Obtain Marshak, *Rev. Mod. Phys.* 19 (1947) Eq.108 from a readable source if available; APS full text returned 401/403. Until then, do not present Fermi's mixed-medium Eq.20 as valid or silently replace it.
2. If full source completeness is required before acceptance, inspect all Chadwick source pages and native Nature 1939 facsimiles; the current prose records these limits.
3. Terra has confirmed presentation and scoped mathematics on the exact final hash; full historical/source review remains pending. Address any material findings with a notified successor hash.

## Files

- Chapter: `book/chapters/ch39.html`
- State/ledger: `book/research/ch39-current-state.json`, `ch39-source-ledger.json`, `ch39-equation-ledger.json`, `ch39-result-ledger.json`, `ch39-figure-manifest.json`
- Browser/print evidence: `ch39-browser-check.json`, `ch39-print-inspection.json`, `ch39-author-print.pdf`, `ch39-author-desktop.png`, `ch39-author-mobile.png`, and `ch39-print-contact-1.png` through `ch39-print-contact-3.png`
- Historical primary images: `ch39-team1934-original-*.png`, `ch39-team1935-original-*.png`, `ch39-science1947-issue-*.png`, `ch39-hahn-strassmann1939-page-*.png`, `ch39-bose1937-page-*.png`; Fermi 1936 scanned pages remain explicitly an edited reprint/translation.
