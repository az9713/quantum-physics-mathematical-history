# Pascual Jordan life portrait — author handoff

Status: author-frozen candidate awaiting independent historical review. Do not treat this as book-wide or quantum-contribution acceptance.

## Frozen manuscript

- File: `book/lives/jordan.html`
- SHA-256: `2102759c767a87e2c1f551e0afafbc010c959f1144ecdedeec7760553c5db45d`
- Length: approximately 5,830 words across 43 numbered biography paragraphs (LJ01–LJ43).
- Scope: childhood/family and education; tuition and early loss; Göttingen, Born, Heisenberg and scientific work; marriage, children and colleagues; Nazi Party and SA activity, antisemitic writing, academic and war service, *Physis*; postwar denazification and return; Born rupture, 1957 nuclear argument and Bundestag; later work, retirement, illness as documented, and death.
- The prose does not assign private motives, diagnose illness, infer political conscience from absence from the uranium project, or attribute an absent speech to Jordan.

## Historical evidence and limits

Ryan Dahn’s dissertation is the main historical reconstruction. Exact passages were read in printed pp. 13–14, 23–27, 41–71, 75–101, 107–145, 150–184, 202–239, 240–275 and 288–297. Dahn quotes or transcribes letters, institutional files and published political writing. The underlying family, employment, denazification and correspondence originals were generally not inspected by this author. The manuscript attributes interpretation to Dahn and states that limit.

The Deutsche Biographie / NDB entry was opened for family, career, political, denazification and death chronology. AIP and APS records are used as finding aids only; the Kuhn transcript was not read. The APS catalog endpoints returned HTTP 403 to automated requests, but the official APS person page was opened through the web index and lists the 17–20 June 1963 Hamburg interview file. The exact item URL remains linked and the access restriction is recorded.

Dieter Hoffmann’s 2003 MPIWG Preprint 248 was inspected for its contents and documentary appendix. It identifies the 1933 *Rostocker Universitätszeitung* essay and reproduces/facsimiles Jordan’s May 1945 letter to Niels Bohr, July 1948 letter to Max Born with political résumé, and August 1948 letter enclosing his mother’s 1933 letter. The appendix verifies document identity/provenance; this portrait relies on Dahn for substantive interpretation and does not claim direct inspection of original manuscripts.

The separate quantum-relevant publication and technical-contribution audit remains open and belongs to the linked technical chapters. This portrait gives bibliographic context and chapter routes, not an exhaustive scientific career bibliography or complete paper-by-paper derivation. The Heisenberg chronology is now bounded to the manuscript’s receipt on 29 July 1925 and publication on 18 September, using the AIP exhibit, APS account and Einstein Papers editorial chronology.

## Ledgers and media

- `life-jordan-source-ledger.json`: 16 source records and access limits.
- `life-jordan-claim-ledger.json`: 43 paragraph claims with source IDs.
- `life-jordan-event-ledger.json`: 43 event/context records with source IDs.
- `life-jordan-relationship-ledger.json`: 9 documented relationships, with limits against inferring friendship from coauthorship.
- `life-jordan-image-ledger.json`: no image embedded; identity/reuse permissions were not established for authentic archival media. No image is used as evidence.
- `life-jordan-next.md`: research notes, source-read states and remaining limitations.

## Verification results

- Static path/fragment and duplicate-ID audit: PASS; no broken local links, fragments, duplicate IDs, missing source anchors or unresolved claim/event sources. Record: `life-jordan-static-link-check.json`.
- Browser: HTTP 200; no page errors or failed requests; navigation to `#sources` works. 1440 px desktop document width is 1440 px with no horizontal overflow.
- Browser: 390 px mobile document width is 390 px with no page overflow; the wide relationships table scrolls inside its own 354 px container.
- Browser print: 14-page Letter PDF; white page/background, black text, 12 mm page margins; first, last, political/wartime, relationship-table and 390 px viewport screenshots were visually inspected again after the final text correction. The regenerated first page was inspected directly; its page margins are white. Browser/PDF evidence: `life-jordan-check-browser.py`, `life-jordan-browser-results.json`, `life-jordan-check-print.pdf`, and `life-jordan-check-*.png`.
- External status check: all 13 unique external source targets were checked; non-APS endpoints returned HTTP 200. Both APS endpoints returned HTTP 403 to automated GET requests; the official APS person page was verified through the web search index and the restriction is disclosed. Record: `life-jordan-external-link-check.json`.

## Review requested

Independent historical review by a different model is in progress. The latest author-frozen SHA is listed above; request a full exact-hash narrative, ledger and browser/print recheck. The author’s static and browser checks are not independent acceptance.

