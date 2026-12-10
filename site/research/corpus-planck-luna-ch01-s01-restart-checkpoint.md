# Restart checkpoint — Planck supplement C01-S01

Updated: 2026-12-09. Root authorized drafting in `book/chapters/ch01-s01.html` and owned `corpus-planck-luna-*` artifacts. Do not edit other chapters, shared styles, or indexes. The chapter remains an author draft. Terra completed a bounded interim mathematics/history review at the prior hash 6CB08399AF9334FD02A66BF21751169D7EA76783E80A60E26511F1B620DF238B, then rechecked the 1913 source-status successor 05D246E9CCF24801A54E870C68568FE1A012C0E7FC956F7305AB07F31CF3B7AE. Both reports are bounded, not whole-chapter acceptance. Terra also independently checked the stationary equation reconstruction note at SHA-256 `1659F5AA70C981E5CEB3BEF22E3A60836C1C9023FA0F0AB8A8C0122BA4B68B40`; no defect found in those bounded equations.

## Current chapter

- Title: “Planck after 1900: emission, phase space and statistical dynamics, 1911–1919.”
- Exact HTML SHA-256: `05D246E9CCF24801A54E870C68568FE1A012C0E7FC956F7305AB07F31CF3B7AE`.
- Scope: complete derivations of the 1911 stationary band law, its continuous within-band half mean, entropy maximum and temperature relation; the 1912 statistical band law, mean oscillator energy, entropy/temperature relation and radiation intensity; a conditional modern resonance-kernel limit; modern one- and multivariate Itô forward equations; the zero-current stationary solution; and source-limited 1917 jump-boundary matching.
- Two fully worked problems are included. The chapter distinguishes conditional mathematics from Planck’s models and speculation. It does not treat the 1911/1912 half term as a modern electromagnetic-field zero-point theorem.
- 1912 Annalen paper is fully inspected at page-image level; the 1912 DPG version pp.113–118 is entirely unread and uncollated. Only the separate February 1911 DPG paper pp.1–2 were read. This source-version distinction is corrected across chapter, log and change record.
- The chapter is selective, not a complete account of Planck’s quantum-relevant work. Most 1913–1919 originals and derivations remain obligations; 1923–1927 belongs in C01-S02.

## Source and correction receipts

- July 1911 original Academy article, printed pp.723–731: all nine article page images and equations (1)–(32) checked. Continuous absorption and threshold emission reset the oscillator after its whole current energy is emitted; the ε/2 is the mean of the continuous within-band coordinate. Printed p.731 requires an extra hypothesis for free-radiation coupling.
- 1912 Annalen primary scan: `corpus-planck-luna-1912-annalen.pdf`, SHA-256 `DF95B5EECCEE794B6348520590CE85D398B889D8BCE085D446F960CD0244F1CC`; all 15 images, pp.642–656, visually inspected. Correct citation is fourth series 37 (continuous vol.342), pp.642–656, DOI 10.1002/andp.19123420403. Equations (19)–(27) and statistical assumptions were reconstructed. The long-time/narrow-band Fourier estimate (4)–(18) was inspected but not fully independently rederived; discarded mixed terms and the oscillatory term remain proof obligations.
- Planck calls the 1912 T=0 residual latent energy; he says it does not contribute to heat capacity but does contribute to inertial/ponderable mass, and speculates about radioactive effects. These are his source-attributed interpretations, not results of the statistical proof.
- The 1912 DPG communication pp.113–118 has not been acquired or inspected. An earlier source-log wording accidentally attached the February 1911 paper’s pp.1–2 read to this 1912 item; corrected status and exact hash history are recorded in `corpus-planck-luna-source-log-changelog.md`.
- 1917 source audit: p.324–325 physical qualification; p.333 eq.(18) assumes s≪q; pp.335–336 eqs.(23),(26); pp.336–337 explicitly extrapolates the high-index matching relation to all n as a hypothesis. The apparent units tension in the NΣs_n jump-count wording is stated, not silently resolved. All 18 original page images were inspected.
- Immutable recovery-era source-log snapshot remains unchanged: `corpus-planck-luna-source-log-recovery-a7000ee7.json`, SHA-256 `A7000EE7FFFFA3EB5C86421AD52F3C15F04DC553B40C069BF34D6A8479179D42`.
- Current mutable source log SHA-256 `6F446939C6808096A9F5B0F18DACA3CCAE7F08E7029D1F9AA0DBD6C339F95A57`; current 96-row candidate/version matrix SHA-256 `4A5924BFB85B761C25812C09EE879D4AEC17DB31DA59FC926AED6AC06C8D2FDD`. Matrix count is a worklist, not a completeness denominator.
- Current proof ledger SHA-256 `4E09B6FFEBDF6176E31B73F2A7B8391B18A31845AAC6EAC5A0809A02E02558E9`. Current source packet SHA-256 `76179F423C3A45AAE919FAB7EEA84C14FC57CEBDEC0F6E7DDE1F55EFF4C758D1`; source-log change history: `corpus-planck-luna-source-log-changelog.md` (updated after the new 1913 image inspection).

## Figure and validation

- Figure `book/figures/corpus-planck-luna-1911-emission-model.svg`; generator and input/output hashes in `corpus-planck-luna-1911-model-figure-manifest.json`. It is an author-generated schematic, not data; its high-resolution render has been visually inspected.
- Reader validation uses the repository Playwright Chromium runner `python book/research/corpus-planck-luna-ch01-s01-reader-check.py`.
- Tested HTML hash matches the current HTML above. At 1440px and 390px: document fits viewport, 280 MathJax containers, zero math/raw-delimiter errors, page errors, failed images, broken local links or duplicate IDs.
- Mixed original solution states `[open, closed]` are opened for printing and restored exactly afterward. Actual PDF has 18 pages using the runner’s A4 setup with 15 mm margins and includes both solution texts. PDF SHA-256: `D1F6778F96F569EE7D1D8FA5F0184AAD0D678FA7F418E6CB9244FF1F3A49743A`.
- Current PDF pages 1, 7, 8, 9, 17 and 18 were visually inspected. All page margins render white after a chapter-local light print-color override; the contents list stays on page 1, the 1912 derivation and final source list render legibly, and there is no orphan return-link page. This is presentation validation, not scientific acceptance.
- Reader-check JSON SHA-256 `358C863C0AC102CF9B422C4F0DA549FD48FDB51B95E7251FC3625FD126A54090`.

## Next work

1. Finish the independent mathematics and history/source review of this exact HTML hash; repair material findings and rerun rendered/print checks after changes.
2. Continue original-source work: read the full distinct February 1911 paper; acquire and inspect the 1912 DPG communication and collate against Annalen; fully reconstruct the 1912 Fourier absorption estimate; integrate the independently rechecked 1913 stationary reconstruction while retaining its time-interval and entropy-proof limits; recover the three 1915 phase-space communications and derive Planck’s 1916 applications; inspect 1914–1919 candidate originals listed in the proof ledger.
3. Continue item-level publication/version reconciliation; do not infer career closure from the 96-row matrix.
4. Keep uninspected pages and unproved derivations as explicit author obligations. Do not freeze C01-S01 until independent reviews and required repairs are complete.

## 1913 stationary-reconstruction successor (2026-12-09)

- Updated chapter HTML SHA-256: `C9BD4BE4C1025232B21F886024C50223FAF057FB26394B0B881892F6B89DC528`.
- The 1913 subsection now includes the capture and kinetic-energy balances (16)/(20), derives a common inverse-energy parameter by their quotient for one fixed mixture, summarizes the threshold Jacobian and (24) Maxwell-kernel deduction, normalizes the speed law and verifies equipartition, distinguishes blackbody law (27) as input, and proves the finite-species unique stationary population closure from (33)–(35). Full equation-by-equation reconstruction remains in `corpus-planck-luna-1913-reconstruction.md` (SHA-256 `1659F5AA70C981E5CEB3BEF22E3A60836C1C9023FA0F0AB8A8C0122BA4B68B40`).
- Terra36 independently checked the reconstruction note and found its bounded stationary algebra sound. Terra then identified several unwrapped inline formulas in the first chapter insertion. These were wrapped; the current successor has been sent back for independent successor review. Do not treat the insertion as reviewed until that report arrives.
- Latest reader run against the exact HTML above: 322 MathJax containers, no MathJax/raw-delimiter errors, no page errors, no broken local links or duplicate IDs; 1440px and 390px widths fit; mixed solution states restore after print; all solution text appears in the 20-page PDF. Reader JSON SHA-256 `9980E661AFB45A10A5CEC4646271E22E7C64AFCC6B88C51F7298983C47A0364C`; PDF SHA-256 `74928328021FEC8B5A15EC3D15AEDBF259D7D3296862396D9E723C98E8F597E3`.
- Current proof ledger SHA-256 `90266B5908008C3ECB0DF051E151A9175B087A420B6481A054281D2B9D6087AC`; C01-S01-M12 now marks the reconstruction integrated, retaining the common-time/rate caveat and no-relaxation-theorem boundary.
- Still open for 1913: inspect Planck’s cited 1913 lecture equations for the imported intensity/absorption normalizations; formalize the frequency-specific `τν` aggregation as a time-dependent common-time model if possible. The article’s section 7 states a general entropy increase proof remains to be supplied and gives no complete evolution law or entropy functional; do not claim or invent that general theorem.
- Continue 1916 source acquisition from a distinct lawful source; Google Books’ attempted PDF download yielded a CAPTCHA and the reader is blocked, so do not solve or retry it. A separate publisher facsimile collection PDF was available to the text reader for contents metadata but its page screenshot tool returned inaccessible; no 1916 primary-page read claim was added.
## C01-S01 successor review receipt — 2026-12-09

Chapter hash EF3971CE067FF95D7BFAFBB833906B0278B0FD9E2A4B66A59A640E0D6049A896 incorporates the equation-matched 1917 multivariate passage and wrapped inline formulas. Terra36 independently checked the inserted source equations/algebra against corpus-planck-luna-1917-multivariate-reconstruction.md, hash 8599D5657CA7A6CC7D5A61E7179979700BC4374990681B8F51D48E03A198FB4A. The reviewer reports actual A4 pages 13–14 render without clipping; 335 MathJax containers, no math/page errors or document overflow; links/IDs pass; mixed solution details restore and both solutions print. This is a bounded successor check, not complete C01-S01 source/corpus acceptance.

Current chapter HTML hash: EF3971CE067FF95D7BFAFBB833906B0278B0FD9E2A4B66A59A640E0D6049A896. Remaining broader source/proof obligations are listed in the proof ledger and prior checkpoints, including 1916 and broader publication coverage.

## 1912 Fourier-reconstruction successor — 2026-12-09

- Exact chapter HTML SHA-256: `ABFF02138474D1106076731339F19BC18C9EB3864A7C7B4E296D18AF75454B8C`.
- Added `corpus-planck-luna-1912-fourier-reconstruction.md`, SHA-256 `E8E622902B73C4600CA1FD54A23442E70B85A837FB0BE3CD2737F5199FB81858`. It maps Planck (4)–(18), proves the exact finite-time driven-oscillator response, and derives `E[U(T)]/T → 𝔖ν(ν₀)/(4L)` under an integrable one-sided stationary spectrum continuous at resonance. The coefficient matches Planck’s source equation (18).
- Exact-byte bounded independent mathematics/source/presentation PASS: `book/reviews/ch01-s01-1912-fourier-terra-review.md`. Terra36 independently derived the frequency normalization, personally inspected original pp.646 and 648–650, and verified both 1440/390 rendering and actual 21-page print. The successor’s new equations use S01.F1–F4; an earlier duplicate-tag and clipped-long-display issue was repaired before the PASS.
- Reader JSON for current exact HTML SHA-256: `39E3753D06958EBE419643D87D27CBBCA1FF3193DE0E2A6EAF8945F8F749609D`. At 1440/390: 363 MathJax containers, no errors/raw delimiters/page errors/overflow/broken local links/images/duplicate IDs; mixed solution states restore; actual 21-page A4 PDF contains all solutions.
- Scope remains bounded: the modern stationary-spectrum proof justifies the long-time ensemble coefficient. Planck’s finite deterministic `J₂` discard is not proved for arbitrary coefficients; phase/time averaging or decorrelation is an explicit added assumption. The separate 1912 DPG text remains unread/uncompared; no full supplement or corpus acceptance is implied.
- Immediate remaining scientific work: reconstruct the 1916 phase-space source propositions from accessible inspected pages without pretending uninspected pages are known; bound the 1917 small-increment quantum-boundary model and state precisely which global convergence claims are absent from Planck’s source. Continue preserving source-read limits.

## 1916 measure and 1917 boundary successor — 2026-12-09

- HTML hash `369FBDA9238DD07CA18362A103392C9A449FACD2A99F2D227EDBAD4112C83E2A` received a bounded independent math/source/presentation PASS from Terra36, recorded in `book/reviews/ch01-s01-phase-boundary-terra-review.md`. The reviewer checked the modern Liouville-volume proof, the 1917 layer reduction/all-n hypothesis and the source attribution correction; 1440/390, 414 MathJax, links, mixed solution states, actual 24-page A4 PDF, and pages 13–14/18–19 passed. This is not whole-supplement acceptance.
- The 1916 insertion proves canonical invariance of the Liouville measure and gives conditional one- and multi-oscillator phase-volume counts. It is expressly modern mathematics, not a reconstruction of uninspected Planck pages. Original pp.385–386, 416, 418 are the only inspected page-image range; the three 1915 precursor texts and intervening derivation remain unread/open.
- The 1917 insertion derives the integrated boundary flux from the reduced thin-layer equation and derives the large-n match under slowly varying-cell assumptions. Planck’s p.337 all-n extension is identified as his hypothesis. It does not claim a global stationary normalization or convergence theorem.
- Added a post-review conditional recurrence/normalization section to `corpus-planck-luna-1917-action-boundaries.md`; new SHA-256 `39D91AE079CE78A6429F0CAC8293BE7420B09421D169C378C01C3CCE83005DEF`. Assuming specified coefficients and Planck’s all-n boundary postulate, it solves adjacent element constants and proves that a normalized piecewise stationary density exists exactly when the resulting weighted cell sum converges. Terra36 has been asked to recheck this addition before it is integrated into the chapter.
- Current next steps: receive the recurrence-note recheck, integrate its conditional formula, then continue the remaining 1916 source/proof gaps and the 1917 finite-jump/global-dynamics boundary. Keep the 1913 entropy-growth conjecture correctly attributed to 1913 and unproved.

## 1912 direct J₂ estimate successor — 2026-12-09

- The isolated continuum J₂ kernel now has a direct conditional proof in addition to the full stationary-spectrum response proof. For compactly supported (F\in L^1([0,\infty))) locally Hölder near resonance, the product-to-sum identity expresses (J_2(T)) as the difference of principal-value Fourier transforms (P(T)-P(2T)); both tend to (i\pi G(0)), so the mixed continuum term tends to zero. Arbitrary finite deterministic Fourier sums and nonsmooth spectra remain outside the proof.
- The standalone note now includes the repaired (F\in L^1([0,\infty))) hypothesis. Terra36 bounded math/source checked the exact note SHA-256 `2FEBC52847B19AA3E78CDD9E432D03C3A0AEE4BFEF6B113823D1903905B7A14F` and verified the direct (J_2) transformation and cancellation. The review receipt is `book/reviews/ch01-s01-1912-fourier-terra-review.md`.
- Current chapter hash `A01BA72078F4D81AC1DDEDB9BBBC8747E977B2F0CFE28490ABC3B7144FD50E13` received the matching bounded independent PASS. S01.J2 integrates the same assumptions and proof. Terra’s actual reader/print check: 1440/390, 444 MathJax containers, no math/raw-delimiter/page errors, overflow, broken local links/images or duplicate IDs; mixed print state restored; 25-page A4 PDF contains all solutions and p.9 J₂ proof is legible. Reader JSON SHA-256 `3AD8D1807B789836C138C23D1CEF1C825CCE04E75D2C9969989848AC7FCB2A53`.
- Proof ledger now records both conditional 1912 results and the exact reviewed HTML/note hashes; latest ledger hash follows this checkpoint update.

## 1916 action-angle successor — 2026-12-09

- Current S01 HTML hash `2A31F16DA454CF05D8228FF1DA9F5A77B126858E4C66A6AB10B82ABDBBE377A9` received Terra36 bounded mathematics/source/presentation PASS; see addendum in `book/reviews/ch01-s01-phase-boundary-terra-review.md`. It includes the modern Liouville-volume theorem, oscillator phase-volume examples, and P16.M4: under standard cotangent/exact symplectic assumptions, regular Liouville-integrable torus and local action-angle chart, an extra action-lattice spacing (h/(2\pi)) gives phase volume (h^f) per box. Terra checked the normalization and visually checked page 14; viewport, links, mixed print states and actual 25-page A4 PDF passed.
- This is a modern conditional bridge, not a reconstruction of the unread intermediate 1916 derivation. The original inspected range is still only pp.385–386, 416, 418; three 1915 preliminary texts and full source correspondence remain open. The full original remains inaccessible from prior authorized path after Google Books returned a CAPTCHA; no alternate route was used to bypass it. Wiley metadata page was opened; it reported full text unavailable due technical difficulties.
- The root chapter and ledger continue to state the source limits. No claim of whole S01 completion or full corpus acceptance follows from this bounded pass.
- Continue remaining 1916 original derivation only from lawful accessible copies; do not retry or route around the previously challenged Google Books access. 1917 recurrence has a separate bounded review and remains conditional on Planck’s all-index postulate; outer matching and dynamical convergence remain open.

## 1912 source-boundary successor — 2026-12-09

- Updated the 1912 source notice and bibliography to match the work actually completed: original equations (4)–(27) source-mapped; the 1912 coefficient (18) and continuum J₂ are modern proofs under stated assumptions; Planck’s arbitrary deterministic termwise estimate remains conditional; distinct DPG text remains unread/uncompared. Current HTML hash `785069690B3CC5410C9B6878FECF7A1829E4A79ECB6915770C79DD4301ACA398`, awaiting Terra’s exact-successor review.
- Reader check on this exact HTML passed: 1440/390, 448 MathJax containers, no raw delimiters/math/page errors, overflow, failed images, broken local links or duplicate IDs; mixed print state restored; actual 25-page A4 output contains all solutions. JSON hash to be recorded from current reader output.
- Current owned chapter remains an author draft, not whole-supplement acceptance. Outstanding immediate scientific tasks are the lawful 1916 original derivation (page limits and Google Books access challenge remain) and 1917 unspecified global dynamics/outer boundary conditions. No challenge bypass was attempted.

## 1913 common-time rate comparator milestone — 2026-12-09

The source limitation is now paired with one explicit modern closure, without attributing it to Planck. On this turn I visually inspected the original 1913 page images printed pp.358–360, especially the frequency-dependent absorption interval and balances (16)–(24). Planck counts each band over its own interval τν; the source does not specify a single common-time event process.

A conditional rate comparator assumes (i) each band’s one-element interval is a cycle of duration τν>0, (ii) its long-time mean flux is its per-cycle capture/emission count divided by τν, and (iii) band fluxes add linearly in the shared electron pool. Dividing both source (24) contributions by their own τν yields a rate balance. Using (16) and the common β from (16)/(20), its two sides reduce to the same capture-weighted factor times [N''q/q − μβq I₋₁ exp(−βμq²/2)]; finite positive moments and nonzero finite capture weight therefore recover the Maxwell-shaped stationary density. The derivation does not prove that Planck intended this convention, define a unique finite-frequency stochastic process, or establish relaxation.

Updated files and exact SHA-256:
- `book/chapters/ch01-s01.html`: `7424542990BF2EB6B0A1436895623F1A949991585E3FCE36C05E6DB547E8BF26`.
- `book/research/corpus-planck-luna-1913-reconstruction.md`: `AFB037AD2955959A3DEBA089FA40E2E64B93357875C7AF4472862F34F7DB2E1E`.
- `book/research/corpus-planck-luna-ch01-s01-proof-ledger.md`: `3124C30237D9673B2A074D73ADBD0F0DF77629F39915462909A0367D9BDCB821`.
- Root reader result: `book/reviews/root-reader-integration-current.json`, SHA-256 `0D384605A9777936AC2856957D584F58E93185890E54763EB8CB308F8788F3BB`.

Reader check on the exact chapter bytes: 1440/390 viewport width, 469 MathJax containers, zero math errors/red math/page errors/failed images/document overflow/broken local links/duplicate IDs, mixed solution states expanded and restored. Scientific review of this successor is pending Terra36. Remaining 1913 source obligations include the cited *Wärmestrahlung* equation checks (205), (233), (249), (265), (268), (273); no unique source-level interpretation of the τν aggregation; and no evolution law/entropy functional for Planck’s explicitly unproved general entropy-increase assertion.

## 1913 cited-textbook source-check successor — 2026-12-09

This entry supersedes the earlier 1913 checkpoint text saying the cited lecture equations remained uninspected. Through the public Google Books full-view scan of Planck, *Vorlesungen über die Theorie der Wärmestrahlung*, 2nd partly revised edition, J. A. Barth (1913), I visually inspected selected original page images: printed p.135 eq.(205), p.148 eq.(233), p.155 eqs.(247)–(250), p.159 eq.(265), p.160 eq.(268), and p.162 eq.(273). The scan is catalogued as the University of Michigan copy and has 206 pages. I did not collate the entire textbook. The pages support the article’s cited oscillator energy, differential absorption balance, energy-absorption rate, emission probability ratio/proportionality factor, and spectral-intensity input. The article’s own p.354 footnote attributes L=μ/e² to combining textbook (205) and (233); those originals were inspected, but the independent algebraic matching is still an open author obligation.

The 1913 article’s exact equations (1)–(35) remain fully image-inspected. Its conditional stationary reconstruction and Terra’s bounded math check remain distinct from Planck’s own unproved general entropy-increase claim. The modern common-time cycle-flux convention still is an extra model; neither source intent nor a full process/relaxation theorem is established.

Current files:
- Chapter HTML SHA-256: `62A91A928B967A74181C9CE0504BEA90229FF3BDF69C67700C6E1EA68C1A789A`.
- Reconstruction note SHA-256: `0ED80793D61B30752BC7251F065B69DC57797F98570CA31BEA4B1AB8448149A6`.
- Proof ledger SHA-256: `88E638D99184E2947E71FA160B0DCDC1002A45D4768C95B2E1BB848A21F07D2B`.
- Reader report `book/reviews/root-reader-integration-current.json` SHA-256 `0D384605A9777936AC2856957D584F58E93185890E54763EB8CB308F8788F3BB`.

Reader check after the chapter source-status additions: 1440/390 widths; 469 MathJax containers; no math errors, red nodes, page errors, overflow, failed images, broken links or duplicate IDs; mixed solution state expands/restores. Terra36 has been asked to recheck the exact current hash. Next S01 work: derive the textbook L identification from the inspected (205)/(233) and continue only source-supported open results; preserve the explicit limits around 1916 and 1917.

## 1913 absorption-coefficient derivation successor — 2026-12-09

This section supersedes the prior statement that the algebraic identification of L=μ/e² from cited textbook equations (205) and (233) remained open. I visually checked article p.354, which explicitly gives the footnote relation and absorption equation (3), plus cited textbook image pages 135, 148 and 155. Textbook (205) writes oscillator energy U=K f²/2+L ḟ²/2. Its (233) work term is electric field times df, so f is the dipole coordinate ex for physical displacement x. Therefore the electron kinetic energy μẋ²/2 equals μḟ²/(2e²); coefficient comparison gives L=μ/e². Substituting into textbook (249), dU/dt=𝔍/(4L), gives the source article’s dU/dt=e²𝔍/(4μ) and τν=4μhν/(e²𝔍ν). Selected cited textbook pages and this matching derivation are now recorded in the note and chapter. Only these selected textbook pages were inspected; the full book remains uncollated.

Exact current files:
- Chapter `book/chapters/ch01-s01.html`: SHA-256 `BB9B808828FA42684B2F5B43CC5D417C498A8B8CEF2F6C98A8FAA1FDD567D031`.
- Reconstruction note: SHA-256 `1C6B19B7FAD7822DBFF73CB94A8F28D8D00F306B0A914FE6953E8A493E057ECC`.
- Proof ledger: SHA-256 `C4425F2B1C022BB8D340C8500BC01C9C8664AD8DEB42DDBAAB8791D1F8B99F2C`.

Reader check on the exact chapter: 1440/390 widths; 482 rendered MathJax containers; zero errors, red nodes, page errors, overflow, failed images, broken local links or duplicate IDs; mixed solution states expand and restore. Terra36 has been asked to recheck the source derivation and rendered successor. Remaining 1913 limitations: common-time rate convention is still modern and conditional; Planck’s general entropy-rise claim is explicitly unproved; the cited full textbook and other versions remain outside inspection.

## 1913 dipole-sign precision successor — 2026-12-09

Terra36 flagged that a charge \(-e\) displaced by physical (x) has physical dipole (d=-ex). The chapter and reconstruction note now state that Planck's signed oscillator coordinate is chosen with opposite orientation, (y=ex=-d). Because the kinetic comparison is quadratic, (\dot y^2=e^2\dot x^2), the coefficient conclusion (L=\mu/e^2) and downstream absorption rate are unchanged. This is a coordinate-sign clarification, not a change to the derivation.

Exact successor files:
- Chapter: `book/chapters/ch01-s01.html`, SHA-256 `36AC190B9C0C5B5E64C23CC62991B977E6526515569C6EAEC084C004475CE164`.
- Reconstruction note: `book/research/corpus-planck-luna-1913-reconstruction.md`, SHA-256 `D0ACB5B7872F9E0CBD9EAF4F87084646B5BF8D14E6772BAB22A63618180CA7C2`.

Reader check rerun on the exact chapter bytes: 1440 and 390 widths fit, 483 MathJax containers, zero page/math errors, red math nodes, overflow, failed images, broken local links, or duplicate IDs. Terra36 was asked to independently recheck this sign-only delta. Other open 1912 and 1916 source/proof obligations remain.

## 1913 physical dipole convention supersedes prior sign note — 2026-12-09

The preceding checkpoint entry's phrase (y=ex=-d) was insufficiently clear because (x) had already been defined as the physical electron displacement. The current chapter and reconstruction instead consistently state (y=-ex) (and (f=-ex)): for a charge (-e) displaced by (x), the physical dipole is (-ex). Since the oscillator kinetic term depends on the square, this convention leaves (L=\mu/e^2) unchanged. The immediate pre-correction HTML and note are preserved under the filenames ending `pre-dipole-sign-correction-36AC...html` and `pre-dipole-sign-correction-D0AC...md`.

Current exact bytes:
- Chapter SHA-256 `91EA95ECA539AFE23C06B2C8993264D48213902DEDC0C3986574E4608113CABE`.
- Reconstruction note SHA-256 `3146EBB1A15ED948C1C8F001C868985962AD5E8D1C9C134238EFC43A31945177`.
- Reader check: 1440/390 viewport widths; 482 MathJax containers; zero errors, overflow, broken local links, failed images or duplicate IDs. Terra36 is asked to review the exact wording.

## 1912 DPG proceedings source comparison — 2026-12-09

I obtained the publicly accessible Internet Archive scan of *Verhandlungen der Deutschen Physikalischen Gesellschaft*, vol.14 (1912). Its official scan metadata supplies the 1,172-page volume, page-number map and OCR. I visually inspected every page image of Planck’s printed contribution pp.113–118 (PDF leaves 129–134), plus used OCR only as a locator. The title/byline and presentation date on p.113, assumptions and emission rule on pp.113–116, the explicit promise to publish detailed calculations in *Annalen der Physik* (p.116), and emission/accumulation formulas and caveats on pp.117–118 are documented in `corpus-planck-luna-1912-dpg-comparison.md`. The separate Annalen version’s first page identifies the same DPG meeting of 12 January 1912; it is the longer derivation, not treated as line-for-line identical. BBAW’s bibliography independently records the Braunschweig offprint from Verh. DPG 14(1912)2, pp.113–118. No issue distribution date is asserted.

The DPG scan files and hashes:
- Original scan PDF `corpus-planck-luna-1912-dpg-original-scan.pdf`: `62A59F51D8FF32CA43B4B5590EFFEDFEC678C297D0F61BF68AAE995FF204EA7C`.
- OCR text (locator only): `AE827313233D87C76DE5318F1D2DE553CB26169048B0A2EFA9EA0ECF828A6BB0`.
- Page-number mapping: `A22086060E5F8BF467F78F7A6F4640DD07E5D0B54E4BFFB05C2AD64A32B7001B`.
- Page-image renders under `corpus-planck-luna-1912-dpg-p1.png` … `p6.png` correspond in order to printed 113–118.

Exact successor artifacts:
- Chapter `book/chapters/ch01-s01.html`: `751CABE1DC7CAFB9EC7703C6EAA669F1B705B84E310E5B8BC61579882E35E4E5`.
- Proof ledger: `662573ED0DC78E2282339689A7EFC94F8B63CE2ACECE2405DB7F95AF5FD14CE8`.
- DPG comparison note: `3AC815AD1D100E6176676CAF3ACBE5A4E0F8D522934476B59A90379BB68EFADB`.
- Reader report `root-reader-integration-current.json`: `8B4780638C9A3F67D49E67BDE7DDDEBEB95103D60388943339D15713594F3AB2`.

The chapter reader check passes at 1440/390: 482 MathJax containers, zero errors, overflow, broken local links, failed images or duplicate IDs; mixed solution-state restoration passes. Still open: issue-context reference on DPG p.113 (“see above p.43”), independent derivation of the DPG pp.117–118 formulas from that version’s own notation, and sentence-level collation if required. This work does not establish 1912 corpus completeness.

## 1912 DPG rate reconstruction successor — 2026-12-09

The original DPG pages p.117–118 print the emission rate, accumulation time and intervening-oscillation count without deriving them on those pages. The chapter now proves these expressions as a modern cross-version reconstruction: starting from the DPG fixed conditional emission/no-emission threshold rule, use Annalen (18), (22)–(25), and (28)–(31) to obtain η=1-e^{-hν/(k_BT)}, the single-element accumulation time, the total emission rate, and its reciprocal mean waiting time. The calculation explicitly uses the Annalen's high-intensity Rayleigh normalization and thermal oscillator energy; it does not claim the DPG printing itself contains these steps or that this phenomenological model is microscopic dynamics. The standalone note was also corrected to say the DPG text anticipates the longer Annalen derivation, not to claim publication precedence; the DPG issue's distribution date remains unverified.

Current exact files:
- Chapter `book/chapters/ch01-s01.html`: SHA-256 `124116E93C9FB0038ABD55392EAD9A09219A5485AC5007FF4CF8F7D6E49CFF00`.
- DPG comparison note: SHA-256 `6366D2D96548960D8F7D72D441B032CEC7AD3DEFEB1213F283FEEC4647304E41`.
- Proof ledger: SHA-256 `51B912B76AD0DAACAA643DB025755C87245DE4B58365EABE387C93454EE5F5CB`.
- Reader report: SHA-256 `C2A0E2BEDF78359099BEB1B33DB1646361DDBEDD5AE1BD13A73054ED73033BB0`.

Reader check on exact chapter: 1440/390 fit; 497 rendered math containers; zero MathJax errors/red nodes, page errors, overflow, failed images, broken local links or duplicate IDs. Terra36 has been asked for independent source/math review of the exact candidate. Remaining obligations: verify the DPG p.113 “see above p.43” context and any full sentence-level collation if needed; the wider Planck corpus and 1916 source reconstruction remain incomplete.


## 1916 nonrelativistic Coulomb action reconstruction — 2026-12-09

The chapter now includes an independent derivation of Planck's 1916 nonrelativistic Coulomb equations (27)-(36). I inspected original pp.398-401 as images, including p.398's Hamiltonian and ellipse constants, p.399's radial boundary, p.400's angular boundary and phase measure, and p.401's quantized ellipse outputs. With eccentric anomaly, the radial action integral evaluates to 2 pi (sqrt(m k a)-L); applying Planck's additional integer boundary rule reproduces his energy, semimajor axis, and eccentricity (36a)-(36b). Collision/circular endpoints are separately marked singular; the derivation is not presented as a wave-mechanical spectrum.

The initial successor had two specific defects found by Terra36: the semimajor-axis denominator carried an erroneous k^2 instead of k, and some inline math spacing/comparison signs were not safely typeset. These were corrected together. Terra36 independently derived the anomaly integral, inspected pp.398-401, checked the source formulas, and inspected print p.17. Bounded source/math/reader PASS is recorded in `book/reviews/ch01-s01-1916-coulomb-terra-review.md`; report is scoped only to this derivation.

Exact files after correction:
- Chapter: `book/chapters/ch01-s01.html`, SHA-256 `B916B0A1E7F1AB0CF11791D5D88AE1885A3BEF516D3BD8576CBE418422B49560`.
- 1916 reconstruction note: `book/research/corpus-planck-luna-1916-reconstruction.md`, SHA-256 `0D2A8033088C2E7381F844B3CA314DA57A6E240A5729E9D8546547655899793F`.
- Proof ledger: `book/research/corpus-planck-luna-ch01-s01-proof-ledger.md`, SHA-256 `B89711E1C8CF426ABA750E0C77FA9DE2BC19F9966E1A80982AA0AB92997F5695`.
- Reader report: `book/reviews/root-reader-integration-current.json`, SHA-256 `2885A57068431B38A7D00DFCDD220CB98089044A0EEA2254086212E9083215B0`. It records 1440/390 fit, 565 MathJax containers, and zero reported errors, red math, overflow, broken local links, or duplicate IDs.
- Natural A4 print PDF: `book/research/root-reader-ch01-s01-coulomb-print.pdf`, SHA-256 `0B061122194A71DC3151B27FE29D7B4A469DEB842E22979FD7635E2B875468F0`; 27 pages. Mixed details [open, closed] expanded before print and restored after; extracted PDF text contains both complete solutions. Print p.17 was visually checked.

Still open within 1916: relativistic Coulomb derivation and its precise comparison with Sommerfeld; remaining central-force/Euler-top/hard-wall derivations; the three separately cited 1915 communications. This bounded PASS does not imply complete 1916 reconstruction, C01-S01 acceptance, or corpus completeness.


## 1916 relativistic Coulomb, spherical top, central-force measure, and circular wall — 2026-12-09

This successor carries several source-order derivations into the actual C01-S01 chapter. Terra36 independently PASSed the integrated text at chapter SHA-256 `5DDB421C5894AB6DB2CA93C76A71563B69CC957E6EC128FF4FE2F261F78E522E`; reports are in the Coulomb, spherical-central, and wall review files. This is not whole-supplement acceptance.

- Planck §11 (pp.401-404): relativistic Coulomb radial momentum and roots, orbital precession, radial action integral, Planck's shifted angular boundary, and energy under his integer-boundary model. Terra independently checked the turning points, both actions, energy, and a 35-digit quadrature, and inspected equations (44)-(45). Sommerfeld's own original pages remain uninspected; the chapter only reports Planck's own p.404 comparison.
- Planck §§12-13 (pp.404-407): the spherical rigid-top momentum transformation, Jacobian, 8 pi^2 Euler-angle factor, three-momentum ball, phase volume, and g boundary (47)-(49); then the central-potential angular-momentum shell measure with two radial branches and the phase-volume differential (54). Terra derived the spherical-top factor and central 8 pi^2 L dL measure independently and inspected these original pages. The canonical singular/scattering cases and the asymmetric top remain open.
- Planck §16 planar disk (pp.416-417): two radial-momentum branches yield the exact shell measure (91a); differentiation of g(E,L) verifies dg dg'=dG; Planck's integer boundaries give the chord-angle condition and speed, with uniqueness for positive index ratios. The regular domain is 0<L<R sqrt(2mE). p.407 equation (54) establishes p.418's repeated-angular notation as dG=dg d[(g')^2], not (dg')^2; the 3D angular canonical-coordinate derivation remains a separate obligation. Planck's interior-versus-boundary occupancy uncertainty and incomplete ideal-gas count stay explicit.

Current exact files:
- Chapter: `book/chapters/ch01-s01.html`, SHA-256 `5DDB421C5894AB6DB2CA93C76A71563B69CC957E6EC128FF4FE2F261F78E522E`.
- Proof ledger: `book/research/corpus-planck-luna-ch01-s01-proof-ledger.md`, SHA-256 `2B56EA9CAED2E5982108D2CECC992929C693224409322ECB074887A3DFDCDA00`.
- 1916 equation map: `book/research/corpus-planck-luna-1916-reconstruction.md`, SHA-256 `F01C974AD42F404AF4BCA2D4D08CD516751AB818DD37D749A553F92EEB502925`.
- Spherical-top/central-force work note: `book/research/corpus-planck-luna-1916-spherical-top-central-work.md`, SHA-256 `80B92184AA0DC53A83DE693C56AE60B2AAD4EA14A94CC8FC2A17132EE2AC7DE1`.
- Reader report: `book/reviews/root-reader-integration-current.json`, SHA-256 `531B5DD260FA7535EC2041D784790204737A740CC43E8545671B89163F0E893E`. 1440/390 pass; 691 math containers; no reported errors, overflow, failed images, broken local links, or duplicate IDs.
- Natural A4 print: `book/research/root-reader-ch01-s01-section12-13-print.pdf`, SHA-256 `8A1082299DFC1D29611A8F4270837125B21885FAB894E1D4663E95A6D1DCD97C`, 31 pages. Mixed solution states [open, closed] are opened before print and restored after; extracted text contains both complete solutions. Pages 18-19 were visually inspected by Terra and author.

Next 1916 work in source order: §§14-15 (pp.408-415), including the free asymmetric rigid body, Euler-top integrals, singular surfaces, symmetric limits and quantization; retain assumptions and leave no global uniqueness claims unsupported. Then return to still-open precursor communications/corpus work and any S01 proof obligations, not a whole-supplement PASS unless the complete scope is actually reviewed.


## 1916 section 14 opening asymmetric-top phase measure — 2026-12-09

This bounded successor derives the opening of Planck section 14 (pp.408-409, equations (55)-(59)): Euler body-velocity matrix, momentum Hessian determinant JKL sin^2(theta), resulting canonical Liouville element JKL sin(theta) dtheta dphi dchi d alpha d beta d gamma, 8 pi^2 Euler-angle integration, and total energy ellipsoid volume 8 pi^2 sqrt(JKL) (4 pi/3)(2E0)^(3/2). It stops before Planck's g,g' boundary functions and singular-surface analysis (60)-(79). The corrected work note is `book/research/corpus-planck-luna-1916-asymmetric-top-measure-work.md`; Terra36 independently checked source pp.408-409, determinant, measure, ellipsoid and actual A4 page 20. Bounded report: `book/reviews/ch01-s01-1916-asymmetric-measure-terra-review.md`.

Exact current artifacts:
- Chapter SHA-256: `125459D748A3EE6C627F70B36118969EEBB072719541661CE8F527FD10E571CD`.
- Proof ledger SHA-256: `8DFB53A3C49BAF7FD1CA0B8ED61BBBCFFF9AAD66A98FF0EA27C0BB01120EB53B`.
- 1916 source map SHA-256: `BFF3D8376E074068C347251EADC1CF91474726E68967C40261A35BDD8DF9F169`.
- Asymmetric-top measure note SHA-256: `FA45FFFB34491FBE71E3850591471A0CE31520808FFDDA4176B62607998810B8`.
- Reader report SHA-256: `7F02D0B56726C41AB7E2FADBBB1684DB17A82FF697AAF082606492E68960CC21`; 1440/390, 715 math, no reported errors, overflow or broken links.
- A4 natural print SHA-256: `3E089284E5EB3A52B15917F6A492F6C4FA578A8885CF7E48A5375C985217A8BB`; 31 pages; mixed solution state restored; both solution texts present. A4 p.20 was inspected.

The next source-order author obligation is the remainder of §14: derive Planck equations (60)-(79), the asymmetric Euler-top singular surfaces, coordinate transformations, angular integration and g,g' boundaries under exact source assumptions. Then §15's symmetric-top specialization (80)-(89). Do not infer regularity or uniqueness beyond the proved domain.

## 1916 asymmetric-top boundaries and symmetric-top case — 2026-12-09

Sections 14–15 are now reconstructed in the chapter through Planck equations (55)–(89). The §14 note independently derives the source intercepts, discriminant/volume factor, singular surfaces, ε substitution, Jacobian, elliptic integral and constants p,p′ for the selected regular component `J>K>L`, `2Ku-v>0>2Lu-v`, `gamma>0`. The §15 note treats `J=K>L` in its own polar coordinates and derives Planck's measure, both boundaries, and (88)–(89). Terra36 independently PASSed the standalone §14 boundary note (pp.409–412), checked the exact integrated predecessor, and independently derived/checked the §15 Jacobian and boundary algebra against pp.413–415. The small scan makes the exponent in source (85) visually ambiguous; the chapter transparently states that the coefficient is derived from (59) and (86)–(87) and does not claim a diplomatic reading of that exponent.

Final chapter bytes after the explicit correction separating §15 from the unequal-inertia separatrix:
- `book/chapters/ch01-s01.html` SHA-256 `71A8F4354694E7BDBA3233DC61B6B23A8CC6C339ED861B0AD027CE5C54E0ABF3`.
- Terra's bounded integrated math/source/reader review covered exact predecessor `26F94C4B5C7FA265A83BF87BF046EEA39AB684136459A672CB6045FCCFA94C08`; review file `book/reviews/ch01-s01-1916-asymmetric-boundaries-terra-review.md`. I sent final exact bytes for a successor recheck.
- Author-side `root-reader-check.py chapters/ch01-s01.html` passes 1440/390, 793 rendered math containers, no errors, overflow, failed image, broken link, or duplicate ID. Report SHA-256 `7FAA238F2D7AE9D5DAE4AD134B447D26F1DD3CC9A81DEBC49731381D1823A01C`.
- Natural A4 PDF `book/research/root-reader-ch01-s01-section14-15-print.pdf` SHA-256 `FAAB7AC1BB523E53275A1A78075CD5AD75321A4E7C761BF29ACDEF7360525A80`, 34 pages. Mixed solution states `[open, closed]` are restored after printing; both complete solutions and sections 14–15 are present. Pages 21–23 were visually inspected.
- Print report `book/reviews/root-reader-ch01-s01-section14-15-print.json`, SHA-256 `B02E276E2740BC464DEF0740087FC1592ADA898B43C7CC29D0FDCFEB886A0BB5`.
- Boundary note `corpus-planck-luna-1916-asymmetric-top-boundaries-work.md`, SHA-256 `69924146712BE9989C82672C3283C567D3D7FD878245FF056792A54D9B98F5E8`, Terra36 bounded PASS.
- Symmetric-top note `corpus-planck-luna-1916-symmetric-top-work.md`, SHA-256 `DC2A48724928F77CC4116E24ACD6F4C716DF44EE8B98C09BB5F089849FC7635A`.
- Updated 1916 equation map `corpus-planck-luna-1916-reconstruction.md`, SHA-256 `AA06048BD75E42A1E54E626AD85392754655CCCF0FD886D5013D8A4C8816D9E2`.
- Updated proof ledger `corpus-planck-luna-ch01-s01-proof-ledger.md`, SHA-256 `D81316C96723CE2575365828973CAE052BA44BBFC703BE6E0B8D188331222BE3`.

Remaining 1916 work: other asymmetric component, intermediate-axis separatrix and remaining endpoint limits; unresolved central singular cases; direct reconstruction of the three-dimensional hard-wall canonical setup; comparison with Sommerfeld's primary derivation; and the three precursor communications cited on p.385. Full C01-S01 and Planck corpus acceptance are not implied.

## 1916 §14 complementary sector and §16 three-dimensional wall — 2026-12-09

The complementary asymmetric-top sector is independently derived in `corpus-planck-luna-1916-asymmetric-top-complementary-work.md`, hash `92168AB6D24B1C0A558A40717F62160884153675E6785ED26B1AA72F5E5E0E4A`. It uses positive gaps `U=c-a`, `V=b-c`, derives the same `C0` Jacobian and elliptic-integral kernel, and fixes both boundary constants from the J-axis rotation and Planck's equation (54). Terra36 bounded math/source PASSed this note; report `book/reviews/ch01-s01-1916-asymmetric-complement-terra-review.md`. This is a modern counterpart to Planck's p.412 statement that the other sector follows analogously; the paper does not print these functions. It does not prove separatrix dynamics.

The three-dimensional canonical spherical-wall derivation note `corpus-planck-luna-1916-spherical-wall-work.md` (hash `B88D78DADD792D33B98D7677FAED0D446B7F7D8BBBE186B79B41A1B1601F88B9`) is integrated into the chapter, with angular measure `8π² L dL`, radial shell and action factorization `dg d[(g′)²]`, explicit free-sphere boundaries (94)-(95), and an independent six-dimensional sublevel-volume check. The p.418 cell-occupancy ambiguity remains intact. Terra36 bounded math/source/reader PASSed chapter predecessor `F753CAA56A449199C90965E9FFCF084DD7BF39649B1C9479C4223C8760C108A5` and note; report `book/reviews/ch01-s01-1916-spherical-wall-terra-review.md`.

The current science bytes, before root's authorized chapter-navigation insertion, are frozen at `book/chapters/ch01-s01.html` SHA-256 `825FF06D302750F0A93D0958FBC14549EE1313B55905DE25C0F2D125DD619E67`. This includes the complementary-sector integration. Root has requested a temporary HTML hold for navigation edits; I have acknowledged and will not mutate the chapter until release. The previous §14–15 integrated PASS at `71A8F435…` remains valid for its then-current bytes; the newer combined chapter will need exact-hash rerender/review after navigation insertion.

Current separate author-render evidence for the preceding 3D wall candidate `F753CAA5…`: 1440/390, 811 MathJax nodes, zero reported MathJax/page errors, overflow, failed images, broken links, duplicate IDs; natural 34-page A4 print showed §§14–16, both complete solutions, and restored mixed solution state. Pages 23–24 were visually inspected. Print artifact hashes: PDF `F4638568E5D70D89480891E46FB9F9B7F8B13B4472E605767DC4E5029B266F60`, report `890FD4B9E2BB16DF284C7539B6BCF14973957B11C7F3C408D2E9FF63A66032BA`. These checks predate complementary-sector insertion and root's nav.

The §14–15 scientific content through (89), selected regular sector, and distinct symmetric top had Terra bounded PASS on exact `71A8F435…`; its updated review is in `book/reviews/ch01-s01-1916-asymmetric-boundaries-terra-review.md`. Remaining 1916 tasks are singular/endpoint limits and separatrix dynamics, source-level comparison with Sommerfeld, selected central singular cases, and the three p.385 precursor communications. Whole C01-S01 and Planck-corpus acceptance remain open.


## 1915 phase-space precursor source milestone — 2026-12-09

- Current chapter raw-byte SHA-256 remains `9A5039CC9C7146ADAFCFB9807A83D2CB5623B331BAA228FA42D47275CB70E72B`. No chapter HTML was edited during this source pass; all six `CHAPTER-NAV` markers remain present.
- New source/reconstruction note: `corpus-planck-luna-1915-communications-reconstruction.md`, SHA-256 `A33CAC14B652D94A5F777A87446ABC9C05A1EAC5AD02E70B8AD404BE32AB1142`. It records original page-image access, read limits, a derivation of the 1915 one-dimensional oscillator mean, and a conditional derivation of Planck’s Kepler-orbit frequency formula.
- Direct original page-image sources are distinct 1915 volumes: DPG Google Books `7MfiAsHbP5IC` (`https://books.google.com/books?id=7MfiAsHbP5IC&pg=PA407`, scan metadata: Harvard), and Academy Google Books `n0g8AQAAMAAJ` (`https://books.google.com/books?id=n0g8AQAAMAAJ&pg=PA909`, scan metadata: Cornell). Each opened in the normal visible page-image viewer without a challenge; no download control or alternate client was used. The prior 1916 Google Books PDF challenge was not revisited.
- Visually inspected original pages: DPG first communication pp.407-418 and second pp.438-451; the adjacent p.419 was checked only to confirm it belongs to a separate entropy-constant note beginning lower on p.418. Academy article pp.909-913. Exact source pages and incomplete equation transcription are itemized in the note.
- Pagination correction: the first DPG paper ends on p.418 in the original scan. BBAW lists 407-419, while the visible lower p.418 title and p.419 running head identify a different Planck note. Whether the BBAW span represents a combined offprint/boundary or a catalogue error remains unresolved. Do not assert it is a stand-alone article on p.419.
- Current mutable source-log SHA-256 before this update: `FA705A167A559790F1E3745B4A47E5D27DD7C8D41768045E426C1BA8C7EA7A81`; after adding the two original-source records and updating the boundary finding: `99E58A51BD099525206D31BD3AFACA3FAD6A6A67019DE38A6598CD4621D424B6`. The immutable recovery-era snapshot remains untouched.
- Proof ledger SHA-256 after sync: `F76402AB9AEF3B636248A15936E5C38D07E278CD548FED6C2C63EED71067EDB7`. 1916 equation map SHA-256 after sync: `2AA2E766207E057C2CF2D7040AD8B9438EEFD2871CEC93A11795E7CBFB729C70`.
- Open: full equation-by-equation reconstruction of second DPG communication (28)-(69); Academy equations (12)-(15) and exact action-boundary normalization; the separate 1915 rotating-dipole article; source collation and wider corpus.


## 1915 ledger reconciliation correction — 2026-12-09

A prior proof-ledger edit accidentally attached the 1915 Academy paper (pp.909–913) to candidate P-1914-21, which is the distinct 1914 Göttinger Vorträge item. Corrected the ledger: P-1914-21 is again metadata-only pending inspection of its own original; P-1915-24 now records the visually inspected Academy scan. Updated P-1915-25’s original first-paper range to pp.407–418 while preserving BBAW’s discrepant 407–419 listing and the unresolved bound/offprint question. P-1915-25 and P-1915-26 now carry bounded original-page-read status and exact viewer provenance.

The 96-row candidate matrix was synchronized for P-1914-21 and P-1915-24 through P-1915-26. Exact post-correction hashes: proof ledger `CBF6B910A020E49AED43C11B3BB4A5641216E4A487E7EBAFE8403ADAD15A208D`; matrix `2D9DA2A25791E5073E75B1F2539CE03C3A0C322C41083D3C236E11B908F12B85`. The source-log records and immutable recovery snapshot were not changed by this ledger correction. Chapter HTML was not changed.


## 1915 inline-math typesetting successor — 2026-12-10

Terra36 sampled the first source/reconstruction note and found several inline mathematical expressions displayed as plain text. The formulas were given Markdown math delimiters; no source claims or algebra were changed. Successor note SHA-256: `A1289D007FDF5A9A51766A104380C63050DE751E2C47F3981929011CFA10B6FC`. Sent to Terra36 for exact-hash successor review. The chapter HTML remains unchanged at SHA-256 `9A5039CC9C7146ADAFCFB9807A83D2CB5623B331BAA228FA42D47275CB70E72B`.


2026-12-10 date correction: the proof-ledger row’s note now records the actual date of its P-1914-21/P-1915 source-status correction. The ledger successor SHA-256 is `D742C13F6BFBAAA24DC09D399F903A832F5F3392F949961E5F7BFEC0662E6DED`. The 96-row matrix and source log are unchanged by this date-only correction.


## 1915 phase-space material integrated and bounded review passed — 2026-12-10

Integrated the independently checked oscillator-mean reconstruction from the first 1915 DPG communication and conditional Kepler line-frequency derivation from the 1915 Academy note into `#phase-space`, with distinct source entries, exact viewer links, and retained equation-level limitations for the second DPG paper and Academy equations (12)–(15). The 1915 sources are distinct Google Books volumes: Harvard-attributed DPG `7MfiAsHbP5IC`, direct visible page viewer at `https://books.google.com/books?id=7MfiAsHbP5IC&pg=PA407`; Cornell-attributed Academy `n0g8AQAAMAAJ`, direct visible page viewer at `https://books.google.com/books?id=n0g8AQAAMAAJ&pg=PA909`. No PDF download or alternate client/endpoint was used; the previously challenged 1916 resource was not revisited.

Final current HTML SHA-256: `BC2D8503903FC0A3FE85B6FFFAFF78CE8FF16CBD5EB93B133EF8597D846C57BF`; Terra36 bounded integration math/source PASS for those new passages at exact bytes, report `book/reviews/ch01-s01-1915-integration-terra-review.md` (review SHA-256 `195DDD44BA2E2A3B553742D1B8F9E3F60D8D4041459C4FDF09BFE0CA90F7AE0A`). Terra reports navigation-stripped science hash `0AA8731E…`; all three marked navigation blocks remain byte-identical. Exact-hash local reader check: 1440/390, 915 MathJax containers, zero errors, overflow, broken links, duplicate IDs or failed images. Actual A4 PDF is 38 pages; pages 14–16 contain the new material. Mixed solution states `[open, closed]` restore after print, and PDF text includes the new source/proof prose. PDF SHA-256 `49BDE260917AEDCB35EA4DC50EB1E19E6CABAA681536EB664F8327717D96D100`; report `corpus-planck-luna-ch01-s01-1915-print-check.json`.

The chapter remains an author draft. Whole-chapter proof/history/source review and corpus acceptance are not implied. Updated proof-ledger SHA-256: `F5D5709F2EFE0B131AAA4B689F75A628F8597DFD1B51ABB1C978F917EC70979E`.

## Successor status — 2026-12-10

The chapter was further corrected after Terra36’s cumulative findings. Its exact current bytes are tracked below; the review must bind to this exact candidate. The ζ-domain comparison now uses MathJax-safe \lt. The emission-model SVG now has an accessible label, keyboard-focusable horizontal scrolling, focus outline, and narrow-screen swipe/arrow hint after Terra36 identified clipped mobile content.

Current C01-S01 HTML SHA-256: 137C6C6D5611CDCEC552FB9D9C6FB7B06BCBB21D619208F10264730FD3718A2E. The root reader check passed at 1440/390 with 918 rendered MathJax containers and no errors, document overflow, missing local links or images. Dedicated mixed-state print and visual checks for the new scroll affordance are being rerun. All three CHAPTER-NAV blocks were compared before/after the chapter edit and remained unchanged. Terra36’s cumulative exact-hash review is requested. This chapter is still an author draft.

The 1915 second DPG equation reconstruction note is at SHA-256 14B84B7808730AD0B3202203A8A9AB0826BB0F250EF74B88CEC5DE55BCEB3F67; independent Terra review requested. Source Jacobians (51)–(57), full diplomatic collation, and global boundary-family existence/uniqueness remain open.

## 1915 second DPG mathematical successor — 2026-12-10

Exact reconstruction-note SHA-256 is now 8FDBDB79646E8E5E781EE6B840C313306C696A3805409801626F97A9824E806C. The p.446 source transformation (51)–(57) is reconstructed with an explicit full angular Jacobian and radial factor, yielding the source phase-volume result. The high-temperature oscillator energy limit uses a weighted first-moment Riemann sum, not differentiation of a partition-function asymptotic. Terra36 requested and is performing exact-hash recheck. Source equation-level work is bounded; full diplomatic collation and global boundary-family existence/uniqueness stay open.
C01-S01 candidate remains SHA-256 C57E4CCE42753A6C9F8300C22C14D2D903CEF59F60707A94D4D1ED86ADCE2D20; Terra36’s narrow presentation check confirmed the mobile figure scroller, reader/print check result reports 918 formulas and 40 A4 pages, and mixed solution states restore. Whole-chapter review remains pending.


## 1915 second DPG reconstruction integrated and boundedly reviewed — 2026-12-10

The full author reconstruction of the second DPG communication equations (28)–(69) is now included in `book/chapters/ch01-s01.html` as an expandable section following the three-source introduction. Terra36 independently checked the standalone reconstruction at exact SHA-256 `8FDBDB79646E8E5E781EE6B840C313306C696A3805409801626F97A9824E806C`; report `book/reviews/corpus-planck-1915-second-dpg-terra-review.md`, SHA-256 `D6A9C1D46DFC0CD04D8277C7284E7CA8ADAF24B9FB3236F1E384D6305F8A9A75`. The review checks the full angular wedge Jacobian, radial factor, angle integration and two radial branches, regular-sector action-angle derivation, oscillator cell mean/multiplicity and high-temperature first-moment Riemann-sum limit. Terra's independently inspected source page for this note was p.438; the author reports visual page-image inspection of pp.438–451. The report is a bounded math review, not full-source or chapter acceptance.

Integrated chapter candidate SHA-256: `7078B5D214371BDC5630CEAEEC1CD48021F246C2B1A4BE479C3F20C161F51A71`. Delta from C57 is this expandable reconstruction plus source/status wording and ledger updates. All three marked `CHAPTER-NAV` blocks were programmatically verified unchanged. Reader check SHA-256 `0C842D6EE2BD2829A2B9762669AF8DA3026D668327B44E68DD0BF525B9DE5A27`: 1440/390 viewports, 1068 MathJax nodes, zero math/page errors, raw delimiters, document overflow, broken images/links or duplicate IDs; mixed solution states restore; PDF text includes all solutions; 41 pages. Exact-byte Terra integration/presentation recheck requested.

Updated proof ledger SHA-256 `AAA1DA178514316215A1CDF30F7BDE84A738C2551DFD20A38E2E10E769331A36`; source log SHA-256 `07AA7DE50D1605401E90BD13757E7FDF95358A69D89674DF1855EEBD006F890D`. Global existence/uniqueness for Planck's five general boundary-selection conditions and full diplomatic/reprint collation remain open. The separate Academy equations (12)–(15), rotating-dipole contribution, singular 1916 endpoints, Sommerfeld comparison, and overall chapter/corpus review also remain open.


## DPG-II print and markup successor — 2026-12-10

Terra inspected further original DPG-II page images pp.446–448 and 450–451 (in addition to p.438): the p.446 coordinate equations and two-branch phase-volume factor, p.447 (60), p.448 (62)–(65), and pp.450–451 (66)–(69) agree with the bounded reconstruction. Review report SHA-256 is now `7B3410FE693F5704B859E9FD5E227B11A07BCDCC1242DD1FB0715533182AD540`. The note’s current SHA-256 is `6AED56FD09747A74603E9356EAE9C797102A0A4EB353053629071D10CA3E45E1`; it changes only three raw comparison signs in math to `\lt` from the mathematically reviewed predecessor `8FDBDB79646E8E5E781EE6B840C313306C696A3805409801626F97A9824E806C`.

C01-S01 current HTML SHA-256: `E93D547CD0AE0FEF7DCC5311B5CB52E8AA208F82E397B406B1DCFC6EE7F8B308`. The bounded review paragraph now links to the exact review record without exposing an internal reviewer name/hash to readers. Print handling opens every `details` element, saves its original state, and restores it after printing, so the DPG-II derivation is present in a default print. Current reader-check JSON SHA-256 `EF38D917DA1385380FFB7A30FBC8181AAB3A764413AD3D9AB025899C5D2FE4F0` binds this chapter hash and reports 1440/390, 1071 MathJax nodes, zero rendering/raw-delimiter/overflow/link/ID/image errors, mixed solution states restored, all problem solutions in PDF text, and 47 print pages. Author visually inspected actual print pages 19 and 22; they show the full six-dimensional Jacobian and high-temperature first-moment proof with comparison signs intact. Terra exact-byte all-closed/mixed state print recheck requested.

Proof ledger SHA-256 `4EB5E2E8C190A2DDC4BE0ACDD0850A1D27A815937A885CF838DEC1CE69DFD719`; source log SHA-256 `6BD43D6EC1B8E0A58C3DEDF6C43121FA85F97F51C4027116520C9A3071C08403`. Marked navigation blocks remain byte-identical. Global boundary-family existence/uniqueness, complete diplomatic collation, remaining Academy equations, rotating dipole, 1916 singular endpoints/Sommerfeld comparison, and whole-chapter/corpus acceptance remain open.
