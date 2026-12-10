# Carl D. Anderson portrait — author freeze checkpoint

## Scope and status

- Assigned ownership: `book/lives/carl_anderson.html` and `book/research/life-anderson-*` files only. Shared indexes, CSS, chapter records, and other portraits are outside this task.
- Portrait covers the documented family and education, experimental work, collaborators, Nobel recognition, the Chicago decision, wartime Navy research, Caltech teaching and administration, family life, retirement, and death.
- Main manuscript successor is frozen for independent review at SHA-256 `cbc6efb0a57978675e420a3b19f3d738a28d42e339377519ffd1ab37bfdcd663`.
- Terra's substantive review of predecessor `8e325ff7d38e7d704f9c64e1b8bcb3c77cb9a13c376236afcf1f972108043176` passed. The successor tightens the print layout so the final source note, chapter links and footer sit together on page 14, and clarifies the Washington Post display-date/archive-date discrepancy. Successor recheck requested; do not edit pending that narrow recheck.

## Evidence and boundaries

- The principal first-person source is an eight-session 1979 Caltech oral history. Selected transcript passages were read and are cited by printed page; recollections remain explicitly retrospective. Its catalog assigns copyright to Caltech and directs readers to request written permission to publish or quote.
- Read William H. Pickering’s full 1998 National Academies memorial, the 1991 Caltech memorial section and associated colleague recollections, and Martin Weil’s contemporary Washington Post obituary.
- Inspected selected original positron/muon publication page images in the existing C20/C21 research package; the biography does not claim a complete bibliography. Linked C20/C21 technical chapters have their own scientific source reviews.
- The Caltech Archives finding aid was consulted only as a route; no private papers or family archive were inspected. No motive, diagnosis, or radiation-causality claim is invented. The sources’ differing terms for his parents’ relationship remain attributed rather than reconciled.
- No images are embedded. Authentic archive/memorial image candidates are documented in `life-anderson-image-rights.json`, with identity provenance and the unresolved reuse-rights status.

## Ledgers and checks

- `life-anderson-source-ledger.json`: 7 source entries.
- `life-anderson-claim-ledger.json`: 33 narrative claims.
- `life-anderson-event-ledger.json`: 28 events.
- `life-anderson-relationship-ledger.json`: 10 relationships.
- `life-anderson-image-rights.json`: no embedded images; candidates linked only because reuse rights were not verified.
- `life-anderson-static-check.json`: 33/33 claim coverage, 28 events, 10 relationships, no duplicate IDs, no broken local files/fragments, no missing claim/source links.
- `life-anderson-browser-check.py` rerun on the successor: HTTP 200; desktop 1440 and mobile 390 have no document-width overflow; 33 claims and no broken fragments; no console errors, failed requests, or bad responses; source navigation works.
- `life-anderson-print-check.py` rerun on the successor: 14-page Letter PDF; inspected pages 1, 8, and 14 have white corners and no text outside page bounds. The closing note, chapter links and footer now share the last page. PDF and rendered page images are retained beside the scripts.

## Next action

Wait for Terra’s narrow successor recheck. Keep technical corpus review status separate from this life portrait; the manuscript discloses the remaining corpus limit.
