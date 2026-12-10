# Karl Schwarzschild portrait — author checkpoint

Status: authored candidate held for independent Terra historical/source and presentation review.

## Owned files

- `book/lives/schwarzschild.html`
- `book/research/life-schwarzschild-*`

No shared registries, CSS, or chapter manuscript were edited.

## Main artifact and ledgers

- Held HTML SHA-256: `B64DDE7C519EB2932D8A6584C10F1F3BB1428542D677038F8D3F68713D57BA92`.
- Claim crosswalk: `life-schwarzschild-claim-ledger.json` (KS01–KS18).
- Events: `life-schwarzschild-event-ledger.json`.
- Relationships: `life-schwarzschild-relationship-ledger.json`.
- Source scope/provenance: `life-schwarzschild-source-ledger.json`, `life-schwarzschild-source-access.md`.
- Image rights: `life-schwarzschild-image-rights.json`.

## Original evidence read

- Point-mass paper local facsimile SHA-256: `D90B371A1635750AB22CB15813581C1050F51175713BE55536A06120AB4ECB13`. Visually inspected printed pp. 189–190. The scan distinguishes presentation on 13 Jan 1916 from the 3 Feb session heading.
- Incompressible-fluid sphere paper local full DjVu SHA-256: `7A4B6D1B6D66CE2A61970D44C1EE1A9296BAA0C733672D5584CFE385796D2A6F`. Visually inspected printed pp. 424 and 434. The opening page states 24 Feb presentation; final p. 434 says distribution on 6 Apr. The 11-page work was not fully visually collated.
- Raap’s full 2017 scholarly biography and Deutsche Biographie full entry read; Eddington 1917 full searchable text read. Family manuscript quotations remain attributed through Raap. MPI/Kalliope Einstein correspondence is catalogue/exhibit-level only.
- The handwritten wartime letter is linked but not reproduced. The first paper facsimile page and Commons Public Domain Mark portrait are included locally; the latter is SHA-256 `7B3C518C069FE674B9A77ED34E10F4F613F0F87DCA3165934AF777836C941E05`. Rights and image hashes are in `life-schwarzschild-image-rights.json`.

## Historical boundaries

- No private motive for wartime enlistment is asserted.
- Illness labels are attributed to sources; no independent medical diagnosis is claimed.
- The point-mass and incompressible-fluid solutions are distinguished; modern black-hole language is explicitly not projected backward as Schwarzschild’s own 1916 interpretation.
- Letter and diary extracts in the modern biography are secondary transcriptions, not direct manuscript readings here.

## Reader and print check

`life-schwarzschild-browser-check.py` was run against the held hash above. HTTP 200; desktop 1440 and mobile 390 both have no document overflow. All 18 claim anchors are present, fragments and local source links resolve, source navigation works, and all three images load. The timeline is keyboard-focusable at 390 px. No console, page, request, or bad-response errors. Letter print has 12 pages; all extracted text is within an 18 pt safe area. White print backgrounds are confirmed. The author inspected all pages via the generated page renders, including the two original-paper figures, the point-mass source page, the timeline and final bibliography. `life-schwarzschild-browser-check.json` records the measurements; the print PDF and rendered pages are under `life-schwarzschild-*`.



