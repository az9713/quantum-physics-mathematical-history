# Independent navigation and history QA

## Verdict

Bounded PASS for the 92-page navigation set that existed when this work was assigned: 72 main chapters and 20 linked supplements. The current index and historical hub also pass the checks below. This verdict does not cover the later, unpublished C70-S02 draft or its pending three-page sync. No production apply or recovery was run.

## Applied navigation and byte provenance

I checked the applied manifest (`67ed406e71149bc587da4e82c644b672c3c1b8e6621a34cbead578b2065840f9`) and audit (`be163966c0e626159dd41d08fc15d283c67ab4c627c8f72e63ef3bf9343b6868`) against all 92 chapters. Each live head/top/bottom navigation block exactly matches its recorded template as a whole LF or whole CRLF block; duplicate, malformed, or additional markers are rejected. Top and bottom links agree; all previous/next, parent, and supplement targets resolve; chapter boundary links and supplement order are correct. All 20 applied supplements are linked from the index.

The original apply-time CSS hash is `703593cb1cd1deb6582afe55ab717ea3618c2b075a1d4a23725ea5049ed3fcd4`; the current print-only successor is `77b72eb3c54de32e46d73b0239cb8077753fab29eede03f2187d03af2227fc68`. The manifest and audit preserve this distinction. The current index is `02f71110dfe890a179ed693d0732a8f27c0f3664e605e75b5902fe9d15993f11`; the applied manifest retains its apply-time index hash, `959b134574827b0bdc7e7211a3e6c4ade23e6d6e97ff7b7571727aacc3fe2649`, as provenance. The current history hub is `bebdaf60dd48cbf9a559b7684eb7fe6e03bea249fec4b871f04705e014c52c48`.

For the 92 applied chapters, 91 stripped science byte streams still match their content-addressed apply snapshots. C01-S01 was edited later: current raw SHA-256 is `9a5039cc9c7146adafcfb9807a83d2cb5623b331baa228fa42d47275cb70e72b`; after removing only its recorded CRLF navigation blocks its science SHA-256 is `b6e8f1ec43f9932e287496df16edf0a76978dec5dfb296c3a844d61fbc809e92`, versus apply-time science snapshot `825ff06d302750f0a93d0958fbc14549ee1313b55905de25c0f2d125dd619e67`. This is a separate scientific edit and is not treated as navigation-only equivalence or as a proof review.

## Reader checks

- Actual browser checks at 1440 and 390 px on C01, C02, C37, C72, and C65-S02 found two visible nav bars, correct destinations, no document overflow, no broken images/anchors, and no initial page errors. Keyboard focus reached a nav link on the first Tab with a visible 3 px outline. Previous/next, browser back/forward, history links, C01 supplement links, and the C65-S02 sibling link worked.
- The current index at both widths shows all 72 main chapter links and 20 applied supplement links, with a working history link, no overflow, and no broken local images or anchors. The current history hub at both widths shows 34 portraits, one-column mobile / three-column desktop layout, working search and clear behavior, and working Planck and Schwarzschild routes with browser back/forward.
- At 390 px, navigating from the history hub to the index under `[local-file]/` records failed requests for `reader.js` and `research/contribution-inventory.js`; the direct index load succeeds at both widths and its links work. This reader check was local-file based; no deployed-site claim is made.
- Actual C01 A4 output under the current CSS hid both nav bars, kept a white page background, and had no navigation label on page one. The 17-page PDF's four inspected corner pixels were white. PDF SHA-256: `b630ab8bebaa1325706ece12567dc576562914e75b88a271e322cad106e6fb4c`.

## Hash helper and future sync tooling

`review_hashes.py` (SHA-256 `d0b114b449d741e53fb14024a79d789d5e879d37afa2b65083dea218ee248562`) returns both raw and stripped-science candidates only after exact recorded-block removal. I independently checked C01-S01's CRLF case and C65-S02's LF case, and confirmed it rejects duplicate and altered blocks. The LF/CRLF self-test and byte-round-trip evidence are recorded in [the helper check](navigation-history-luna-helper-check.json).

I reviewed the future-sync preflight, apply and recovery logic, but did not run them on project chapters. The then-current synthetic test (SHA-256 `e1cd51ed17a11cc70c82db352c89a41e5e33ab247eb777a25bfba190631997d7`) passed in a disposable temporary tree, including an injected failure with exact rollback followed by successful sync. The apply script requires a coordinated hold across chapter, index, CSS, proposal, manifest, audit, and canonical file-set writers; a final frozen C70-S02, current index link, and freshly matching proposal are prerequisites for any later sync. Do not use the moving draft proposal as a binding for that future work.

The independent test scripts and outputs are [the static byte audit](navigation-history-luna-static.py), [its results](navigation-history-luna-static.json), [chapter browser checks](navigation-history-luna-chapter-browser.py), [their results](navigation-history-luna-chapter-browser.json), [current index checks](navigation-index-luna-browser.json), [current history-hub checks](navigation-history-luna-browser.json), and [print check](navigation-history-luna-print.json). Restricted chapter HTML was not rendered, opened, or rehosted.
