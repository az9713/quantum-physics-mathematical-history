# Hermann Minkowski portrait — research checkpoint

Status: source-checked author freeze submitted for independent Terra review.

## Owned scope

- `book/lives/minkowski.html`
- `book/research/life-minkowski-*` only

The previous Lorentz research acquisition is retained separately and was not expanded into an unrequested portrait.

## Exact candidate

- HTML SHA-256: `dcc089e97f5fdbc5ec9700b5c4fd4c2ba615274f058bfb4f37669f68f82d162b`.
- Claim ledger: `life-minkowski-claim-ledger.json` (LM01–LM14).
- Event ledger: `life-minkowski-event-ledger.json`.
- Relationship ledger: `life-minkowski-relationship-ledger.json`.
- Source ledger/access limits: `life-minkowski-source-ledger.json`, `life-minkowski-source-access.md`.
- Image rights: `life-minkowski-image-rights.json`.
- Reader/print check and screenshots: `life-minkowski-browser-check.json`, `life-minkowski-desktop-1440.png`, `life-minkowski-mobile-390.png`, `life-minkowski-print-letter.pdf` and sampled page images.

## Source inspection

- `life-minkowski-raum-und-zeit-1909.pdf`, SHA-256 `56acb5517341ea770e7d52cd80ae95fe1981b093ce17bb414e9549372028b18d`: 15 scan pages spanning printed pp. 74–88. Visually inspected printed pp. 75, 80, 81 and 84; searched the full document text layer. p.75 directly gives the lecture date, 21 September 1908. Unselected pages were not all individually viewed.
- `life-minkowski-hilbert-1911.pdf`, SHA-256 `d4d3d597d4dd556f8a633e32c1c88a35f1e73d0a7dae61b50d5a90dcb131fd0`: 892-page scan of the 1911 collected works. Visually inspected memorial title page and printed pp. V–VII, XXI–XXIV, XXIX and XXXI; the full memorial text layer was searched. Hilbert's memorial is identified as a posthumous tribute by a close friend/collaborator, not neutral testimony.
- ETH-Bibliothek portrait and archive description read; no attendance record or notebook inspected. Joachim Schwermer's full German NDB entry read. MacTutor read as tertiary cross-check. Galison article metadata/search excerpt only; full article not read.
- Portrait crop `life-minkowski-portrait.jpg`, SHA-256 `49d86d6ae29b79bf521a2c81689b2d0d5b06bcbfbc48700d8e485514489e3460`, visually inspected with the full source frontispiece `life-minkowski-1909-frontispiece.jpg`, SHA-256 `35dae175872daa3c54069cc6c4c004a9481a4fb0a3a1366dcca185494b416170`. Commons labels the crop Public Domain Mark 1.0 and records a 2019 contrast adjustment. The original 1909 frontispiece caption/catalog credits Emil Logès, Zürich; the manuscript crop received no further edit.
- No family correspondence, diaries, medical file, academic personnel file or archived lecture notebook was accessed. Family claims are limited to biographical records. Appointment-year disagreement for the intermediate Königsberg chair is not silently resolved.

## Presentation check

`life-minkowski-browser-check.py` was rerun against the exact candidate: HTTP 200, 1440px and 390px layouts with no horizontal overflow, all 14 claim anchors intact, no broken local targets/fragments, source navigation works, six-page Letter PDF and all text within the 18pt safe area. No console/page/request errors. Desktop, mobile and sampled print pages were inspected after replacing the earlier mistaken 1883 portrait with the correctly sourced 1909 frontispiece crop.

## Historical boundary

The 1908 lecture and 1909 publication are distinguished. Minkowski is presented as giving Einstein's 1905 theory a systematic four-dimensional geometric form, not originating special relativity. No exclusive priority claim is made about prior Lorentz/Poincaré work. Private feelings and motives are not inferred.
