# Relationship atlas redesign — completed

The user found the original force-layout graph too busy and supplied `[local-home]/Downloads/my_history_book/heat-atoms-network.html` as the design reference. Root inspected its source and actual rendered screenshot, then replaced the network layout with five fixed scientific-era columns and a lower detail panel.

Current artifact: `book/scientist-relationships.html`.

- HTML SHA-256: `3342c4f4be290196fdb50f8b387b617b406fcbc59feb2d87499853e8f2cd2f7d`.
- Unchanged verified data SHA-256: `9b37d1acb4978d9021945357c261538549e2228b65ee869f1689e96461327c98`.
- Default: all 31 quantum names, six Einstein pair-links, ten source records. One line per pair; choosing it opens separate source claims. Fixed positions remain stable during selection. No general inference of personal contact or historical cause from a scientific citation.
- Other modes: Between eras and All connections. Full context: 41 people, 68 pair-links, 79 distinct source records. Clear selection returns a quiet map; choosing a name reveals its links. Advanced filters remain available in a collapsed panel.
- Mobile: horizontal scrolling inside the map; document stays at 390px. Choosing a scientist auto-scrolls that person's column into view.
- Dates group scientific eras, not lifespans; individual events remain dated in the chronology. Separate context shelf includes classical/relativity scientists.
- The mass thread uses explicit IDs and includes Philip W. Anderson, not Carl David Anderson. Chapter links have distinct numbers.

Root's `research/atlas-columns-check.py` completed 40 checks, all passed; report `research/atlas-columns-check.json`. Independent Terra review passed final exact bytes: `reviews/atlas-columns-independent-review.md`; its separate QA artifacts use `atlas-columns-qa-*`. All 79 evidence descriptions, evidence counts and directed flags were individually checked. Both reviewers verified mobile, keyboard, exports and 10-page all-context A4 source-table printing. No chapter links were opened.

Exports: `scientist-relationships-map.svg` is the quiet default map; `scientist-relationships-full-map.svg` is the optional full-context diagram; `scientist-relationships.csv` includes all 79 records. The underlying data and original evidence audit remain unchanged.

Canonical generation is `research/build-relationship-atlas.py` reading the current template and verified JSON. `redesign-relationship-atlas.py` and polish scripts are one-time migration history; do not rerun them over the canonical final template. The current template is the maintained source. The older `relationship-atlas-ui-check.json` applies only to the superseded force map; use the columns QA/review for current acceptance.

Current screenshots: `research/atlas-columns-desktop-final.png`, `atlas-columns-mobile-final.png`, `atlas-columns-mobile-higgs-final.png`, and `atlas-columns-full-context-final.png`.

Book production continues. C07-S01 received bounded mathematics/history PASS at `53fbe956847989d23d8bdf75b5b00f4cd0c86940411c9db37236ed2cf9603e3c`, making three reviewed supplements. Jordan life passed at `2102759c767a87e2c1f551e0afafbc010c959f1144ecdedeec7760553c5db45d`, making twelve reviewed full life portraits. C55 has an explicit new CUA preview refusal; add it to C43/C44/C46 restrictions, never bypass those resources. C55 author freeze `bd709a9e50da5576276ae8c5fa224be70667dd67c16f6765f4ade9ee4786b69a` needs independent review and allowed reader gates. C56 is under Luna review. New author assignments C59=author_ch48_terra, C60=author_ch43_terra; C57 independent reviewer math_ch36_terra, C58 reviewer math_ch39_ch40_terra. Other live assignments persist.
