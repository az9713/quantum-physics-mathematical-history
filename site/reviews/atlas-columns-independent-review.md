# Independent review: five-column relationship atlas

Reviewer: Terra, independent of the UI builder. Candidate HTML SHA-256 `29794b4c4835d94a994f135161474294a121652a623748b8e8e4fab427cb653a`; source dataset SHA-256 `9b37d1acb4978d9021945357c261538549e2228b65ee869f1689e96461327c98`. **Disposition: repair requested; final recheck pending.**

## Reference and visual review

I inspected the user-provided local `heat-atoms-network.html` reference and the redesigned atlas in Chromium. Both use stable period columns, selectable people/connections and evidence below the map. The redesigned default is substantially calmer: five stable columns, 31 visible quantum names, six Einstein pair-lines representing ten source records, and details below. Column captions explicitly say they group scientific eras rather than lifespans; the ten classical/relativity people are available through the context option. Nodes and line selection do not imply personal closeness; personal, scientific, correspondence and citation records remain distinct. Mobile uses an explicitly instructed horizontally scrollable region, keeping the document at viewport width.

## Independent functional checks

The saved `atlas-columns-independent-qa.py` and JSON log exercise the candidate using the atlas only; no chapter links were opened. Default 31/6/10 counts matched. All-connections plus context produced 41 names and 68 bundled pair-lines containing all 79 distinct IDs exactly once. Every individual record was selected programmatically: the displayed description and evidence-item count matched the source and the visible arrow and stated endpoints matched the `directed` flag. Between-eras mode showed 23 records and no within-era record. Enter on the focused Bohr node selected Niels Bohr. No JavaScript page errors were observed.

The downloaded JSON was structurally identical to the source dataset. The all-context CSV contained 79 data rows, and exported SVG metadata contained 41 nodes and 79 records. At 390 px, document width stayed 390 px; selecting Politzer from the person selector automatically scrolled the map to show his entire name. The print-specific evidence table contained 79 rows, and an independently generated A4 PDF had ten pages, no extracted text blocks beyond page bounds, and all 79 descriptions after accounting for line-break whitespace. Saved screenshots/PDF/exports use the `atlas-columns-qa-` prefix. These checks establish behavior for this local file and tested browser/viewport sizes, not all browser or assistive-technology combinations.

## Findings

1. The guided “Symmetry and particle masses” tour inadvertently includes Carl David Anderson as well as Philip W. Anderson. The tour matches the common substring `anderson`; it should use unambiguous person IDs. This creates an incorrect thematic grouping and must be fixed.
2. The person inspector uses the same “Read the linked chapter” text repeatedly for distinct chapter destinations. This makes the choices hard to distinguish, including for keyboard and screen-reader users. Descriptive chapter names or numbers would resolve the ambiguity; I did not open those chapter links.

The builder has been notified. A successor requires a new hash-bound recheck; this report does not pass a mutable draft.

## Final successor — bounded PASS

The final HTML SHA-256 is `3342c4f4be290196fdb50f8b387b617b406fcbc59feb2d87499853e8f2cd2f7d`; the earlier repair-required disposition above is superseded for these exact bytes. The mass tour now selects Philip W. Anderson and excludes Carl David Anderson by explicit ID. Einstein’s book links now have distinct visible labels (Chapter 2, 3, 4, 8, and 10); no chapter links were opened.

I reran the independent 41-node/79-record, bundle-to-evidence and arrow-direction checks against the final bytes with no discrepancies or page errors. Keyboard arrow navigation selects chronology and evidence-table tabs, each showing all 79 records in the all-context view. The final 390-pixel check retained document width 390 and auto-scrolled the selected Politzer node completely into view. The final all-context print table has 79 rows; the independently generated A4 PDF has ten pages and no extracted text blocks outside page bounds. The three exports were regenerated for the final bytes. The evidence limits and tested-browser limitations above continue to apply.
