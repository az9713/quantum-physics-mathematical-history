# Gate A review — 2026-12-08

This reviews the scope, not a manuscript or an approved architecture.

## Defects found and resolved

1. Scope risk: “each scientist” could mean every scientific publication. Resolution in spec/book-spec.md, Boundaries: develop the discoveries in the interview plus selected major connected contributions; identify a further-study path for other work.
2. Dependency risk: a timeline alone introduces advanced concepts before the reader can use them. Resolution in Conceptual spine: historical navigation and mathematical teaching sequence are distinct, cross-linked paths.
3. Attribution risk: the transcript compresses collaborators and conflates results. Resolution in Scope and source ledger: preserve all 31, add necessary collaborators, separate spin/exclusion, asymptotic freedom/confinement, and global/gauge symmetry descriptions.
4. Exclusion risk: QFT and Lie theory are necessary for the later discoveries. Resolution in Reader and prerequisites: both are taught in scope.
5. Feasibility risk: a short article cannot support the promised results. Resolution in Scale: propose a multi-volume work and staged section drafting. Page estimates are planning assumptions, not achieved content.
6. Rigor risk: claims of full rigor for interacting QFT would exceed what is established. Resolution in Boundaries and Results assumed without full proof: identify perturbative, cited, operational, and unresolved material.
7. Format risk: local customer-facing Markdown conflicts with the user's parent AGENTS.md. Resolution: HTML prospectus and eventual HTML chapters; Markdown retained for internal planning only.

## Remaining decisions and limits

- Author approval of the proposed scope is pending.
- Exact chapter count and placement are not settled before the later architecture gate.
- The 900–1,200-page estimate may change after detailed derivation planning.
- Refresher sources and chapter-level primary references remain to be verified. No claim is made that the textbook's mathematics has already been checked.
- The Einstein general-relativity strand is substantial and must not crowd out the quantum and gauge-theory spine. The dependency phase must expose this tradeoff.

## Checklist

- Conceptual spine specified: yes.
- Outcomes assessable: yes, pending conversion to result nodes after approval.
- Specialized prerequisites taught rather than silently assumed: yes.
- Necessary mathematics excluded accidentally: none identified at scope stage.
- Format and numbering proposed: yes.
- Provisional choices identified: yes.
- Manuscript drafted or quality gates claimed passed: no.

## HTML verification

Executed Chromium checks: 31 scientist rows with 31 unique names; all internal navigation targets exist; topic search matches relevant rows; accent-insensitive name search works; empty-state feedback works; clearing search restores all rows. Page width has no horizontal overflow at 1440px and 390px viewport widths; the coverage table has its own scrolling container. Desktop and mobile screenshots saved beside this review. This verifies the prospectus interface, not textbook mathematical content.
