# Tsung-Dao Lee portrait — successor author freeze

## Frozen manuscript

- Path: `book/lives/lee.html`
- SHA-256: `40fe0ad958744a918952be823e1ce94be20e50db57947c719ed058c1ccc2515c`
- Approximately 6,669 words; 40 narrative claim paragraphs.
- Status: author freeze, 9 December 2026; exact-hash independent history/source review by Terra48 is in progress; following a narrow LL09 attribution correction, the predecessor reviewed hash is superseded. The reader-facing footer describes evidence scope, not workflow state.
- Predecessor hash: `834ccfaea056d66e6bf47654ec963901df1da304595b7954d85f7258440ec422`. This workspace has no Git metadata and neither author nor reviewer saved the old HTML bytes; the predecessor hash and findings remain recorded, but byte-for-byte restoration is unavailable.

## Scope

The portrait follows Lee from family and war-disrupted schooling through Chicago and Fermi, astrophysics, Columbia, the Yang collaboration and parity work, the 1962 breakdown, family life, later research, CUSPEA and China–US exchange, the RIKEN–BNL center, education, art, retirement and death. It links selected science to C35, C49, C50 and C51 without claiming complete publication-corpus coverage.

## Source corrections and boundaries

- The 1949 APS byline gives “M. Rosenbluth,” not Robert Rosenbluth. IAS identifies this coauthor as Marshall Nicholas Rosenbluth.
- The IAS record names the 1957 distinction the Albert Einstein Award in Science. Lee was 30 at the October Nobel announcement and 31 at the December award ceremony.
- Bernstein’s New Yorker account places Yang’s recalled insight at the White Rose Café after the pair parked nearby; it is attributed as later recollection in near-contemporary journalism.
- Zhejiang University had already moved into Guizhou before Lee’s attendance. The Lee Library chronology puts him at Yongxing/Meitan and records electrical-engineering admission followed by a change to physics; Lindau differs on the first department. The detailed Chinese chronology is summarized in translated form.
- The Lindau page labeled CV reproduces a short thesis title from Peter Badge’s 2008 biographical book; the Lee Library exhibition gives a longer title that is also the 1950 journal-article title in the IAS list. The thesis manuscript/catalog was not inspected, so the portrait gives the subject and preserves the title discrepancy.
- Columbia’s memorial compresses Lee’s university career through 2011. The IAS faculty record lists his 1960–June 1962 faculty interval; the August 1962 letter text says he was negotiating a Columbia visiting appointment. The latter is a typed-copy text extraction whose image was not visually inspected. It is not treated as proof of allegations in the same letter.
- Lee’s birth date remains disputed (24 versus 25 November). The distinct 1958 IAS recommendation profile gives only the year; a later IAS faculty record, Lindau and Wang give 25 November; the Lee Library and other records give 24 November. No civil record was inspected.
- The New Yorker online page header says 5 May 1962 while its path and cited reprint indicate 12 May; no print issue was checked.
- Lee’s 1963–64 and 1980 oral-history transcripts, thesis manuscript, complete personal correspondence and civil records were not inspected. The sources are curated/institutional records, not a private family archive. The publication map is selective.
- No image is embedded. Candidate image provenance and reuse limits are in `life-lee-image-ledger.json`.

## Artifacts

- `book/lives/lee.html`
- `book/research/life-lee-source-ledger.json` — 31 source records with access limits and claim maps.
- `book/research/life-lee-claim-ledger.json` — 40 entries.
- `book/research/life-lee-event-ledger.json` — 25 events.
- `book/research/life-lee-relationship-ledger.json` — 10 typed relationships.
- `book/research/life-lee-image-ledger.json` — no embedded images; provenance/reuse notes.
- `book/research/life-lee-static-check.py` and `.json`.
- `book/research/life-lee-browser-check.py` and `.json`; desktop/mobile screenshots and relationship-table scroll views.
- `book/research/life-lee-print-check.py` and `.json`; 16-page Letter PDF and inspected renders.

## Author verification

- Static audit at the frozen hash: 82 unique IDs, 176 links, zero duplicate IDs, broken local paths/fragments, unmapped claims, missing event/source mappings, or relationship-source failures; zero embedded images.
- Playwright/Chrome: HTTP 200; 1440×1000 desktop and 390×844 phone document widths match viewports. Forty claims render; source and relationship anchors work; mobile table scrolls by keyboard. Zero console errors, failed requests or bad responses.
- Print: 16-page Letter PDF, white corners, no text outside page bounds. Inspected pages 1, 9 and 16; final source entries, related chapters and footer share the final page.
- These are author checks, not independent acceptance. The successor is with Terra48 for exact-hash history/source and presentation recheck.

## Next gate

Apply any findings from Terra48 within the owned Lee portrait and synchronized `life-lee-*` artifacts; send the exact successor hash for recheck. The book-wide scientific-publication audit remains separate and open.
