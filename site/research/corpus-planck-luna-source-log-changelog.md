# Planck corpus source-log change log

Updated 2026-12-09 after retaining an immutable recovery snapshot.

## Recovery evidence

- Recovery-era original and immutable snapshot: `corpus-planck-luna-source-log-recovery-a7000ee7.json`
- Snapshot SHA-256: `A7000EE7FFFFA3EB5C86421AD52F3C15F04DC553B40C069BF34D6A8479179D42`
- Mutable source log immediately before correction had the same SHA-256.
- The snapshot is unchanged. No row values are reconstructed from inference; this correction records newly performed inspection of pages already present in the local original scan.

## Change 2026-12-09 — BBAW-1911-JULY-ORIGINAL

Before: record said printed pp.723–724 and 729–731 were inspected, pp.725–728 were unread, and the mean-energy derivation audit remained open.

Evidence: rendered and visually inspected the four previously unread original page images, printed pp.725–728, from the already acquired `corpus-planck-luna-1911-sitzungsberichte.pdf`. Together with the prior page-image inspection of pp.723–724 and 729–731, this now covers all nine article pages. Equations (1)–(32) and the relevant narrative were checked. The new pages explicitly show continuous absorption at constant rate, emission at thresholds with removal of the oscillator’s whole current energy, density constant within each energy band, the recurrence in band number, and the continuous within-band coordinate. The average ε/2 is the mean of that within-band coordinate; it is not a discrete zero-point eigenlevel. Printed p.731 says the free-radiation relation requires an extra physical hypothesis.

After: updated only the `BBAW-1911-JULY-ORIGINAL` source-log record’s `inspection`, `read_limits` and `interpretive_limit` fields. Chapter and matrix now reflect the expanded source inspection and the reconstructed model. The distinct February DPG communication remains only partly read; the short/long source versions are not treated as interchangeable. Independent mathematics/history review remains pending.

## Hash receipts

- Source log before: `A7000EE7FFFFA3EB5C86421AD52F3C15F04DC553B40C069BF34D6A8479179D42`
- Source log after: `BFEABE9033A1FA9E48D01D9310C4F9E623017955EFA8233C7004489BC0327276`
- Matrix before: `6C3EF946AA9B87152D39F93FE2030C169E119B6DB2C1992BBB924323354C1624`
- Matrix after: `A67611012C6072EC4004DDBB54128923512D951AAC2DC77712D9E012E47BD4BE`
- Updated source packet: `64DA13CC53227F2397E62D271D130E9FE0BB0656FA609EE644792A381FA2D21A`
- Updated audit memo: `AE6395821411A0BB68D896ED33190EC338968EDE0A7B1BCBC093045AF6144E83`
- Original local volume SHA-256 is unchanged: `4CC373433246D895FB868C5C4BF900EBD70E0996DED8CEAA3FBCD41E6E38C81B`.

This is a source-inspection status correction, not closure of the Planck publication corpus or the C01-S01 review gate.

## Change 2026-12-09 — PRINCETON-1912-ANNALEN

Recovery evidence remains the immutable snapshot above; the mutable log and candidate matrix immediately before this correction were the post-1911 versions recorded below. The 1912 source was retrieved from Princeton's publicly accessible scan of the 1912 journal article; every original page image, printed pp.642–656, was visually inspected. Local scan: `corpus-planck-luna-1912-annalen.pdf`, SHA-256 `DF95B5EECCEE794B6348520590CE85D398B889D8BCE085D446F960CD0244F1CC`.

Verified bibliographic correction: the article is in *Annalen der Physik*, fourth series 37 (1912), pp.642–656; Wiley's DOI page describes the continuous volume 342, issue 4. The mutable source log and matrix previously called this fourth-series volume 42. DOI 10.1002/andp.19123420403 remains correct.

The updated source record distinguishes complete page-image inspection from derivation status. Equations (19)–(27) and their statistical assumptions were checked and reconstructed in C01-S01. The Fourier/resonance calculation in equations (4)–(18), pp.647–650, was visually inspected; its long-time/narrow-band approximations, discarded mixed Fourier terms and oscillatory averaging are logged, but the full calculation was not independently rederived. Planck's T=0 latent-energy interpretation is recorded correctly: he says it contributes to inertial/ponderable mass but not heat capacity and speculates about radioactivity. The short DPG version, pp.113–118, remains entirely uninspected and uncollated; the separately read pp.1–2 belong to the February 1911 proceedings item, not this 1912 version. No claim of version identity is made.

## Hash receipts for the 1912 correction

- Mutable source log before: `BFEABE9033A1FA9E48D01D9310C4F9E623017955EFA8233C7004489BC0327276`.
- Mutable source log after: `85962932A280B0E7BBEF538AB07C01F9E322D4DC19DA42EA65BC7BD3B0CBAE92`.
- Matrix before: `A67611012C6072EC4004DDBB54128923512D951AAC2DC77712D9E012E47BD4BE`.
- Matrix after: `6B43F8DFF1E2F5664D489445FF2E0AE0AB694D6723614121F17CA8C9D8A495C9`.
- Source packet after correction: `A9888AB6745EEDA66ED726B889D1CBCB92D15D8F45A35AA92E86D537739F2386`.
- Audit memo after correction: `FF045AD2C300611C8832996E146C016D80BE7216E646B5371D94E23A772E419E`.

This 1912 correction does not close the DPG comparison, the 1912 Fourier/resonance derivation, the wider publication corpus, or the independent C01-S01 review gate.

## Scope clarification 2026-12-09 — distinct 1912 DPG version

The source log previously phrased the 1912 DPG version as “unread beyond opening pp.1–2.” That wording conflated it with the separate February 1911 DPG paper, whose pp.1–2 were actually read. The 1912 DPG communication (*Verhandlungen der Deutschen Physikalischen Gesellschaft* 14 (1912), pp.113–118) has not been acquired or inspected at all. The Annalen article remains fully page-image inspected; its evidence does not establish identity with the short DPG version. The chapter, source log and matrix now preserve this boundary.

- Source log before scope correction: `85962932A280B0E7BBEF538AB07C01F9E322D4DC19DA42EA65BC7BD3B0CBAE92`.
- Source log after scope correction: `4ABCA802DEA951BFA4213997AA0F54576D1551AC4BE216A5D6AD1409E248DC02`.
- This clarification preserves the separate February 1911 pp.1–2 read record and does not mark the 1912 DPG source as inspected.


## Change 2026-12-09 — BBAW-1913-ORIGINAL page-image inspection

The official BBAW/DNB facsimile `corpus-planck-luna-1913-sitzungsberichte.pdf` was acquired locally (SHA-256 `B0C35E8F24446049840156A5680A7BB435D8194F2CB7DCCF96D10F78338DE04D`). Its title page and original printed pp.350–353 (PDF pages 1–5, where PDF page 1 is the institutional title/metadata cover) were visually inspected. Printed pp.350–351 frame the missing quantitative mechanism for exchange across different atomic frequencies, explicitly warn that deriving an element law would not establish it as nature’s law, and pp.352–353 begin the model assumptions including electron-capture/transfer conditions. Printed pp.354–363 remain unread at page-image level; no full model derivation is claimed. The source-log recovery snapshot remains immutable and unchanged.

Updated source-log, candidate-matrix, source-packet, and proof-ledger records now agree on this scope.

- Source log before: `4ABCA802DEA951BFA4213997AA0F54576D1551AC4BE216A5D6AD1409E248DC02`; after: `66167F665B2E86575E4888AEBA4DFAC83376E382FC753D423E9638CA97DEC772`.
- Matrix before: `6B43F8DFF1E2F5664D489445FF2E0AE0AB694D6723614121F17CA8C9D8A495C9`; after: `5131623996BC2415D694D021C0DC20EB2F3348A085A23644A4DE8740CE3D5843`.
- Source packet before: `A9888AB6745EEDA66ED726B889D1CBCB92D15D8F45A35AA92E86D537739F2386`; after: `3FCB35415B9E1340B326D2C94E28FB287C029600ABC7FFA3DA30C9369C26D670`.
- Proof ledger before: `24B421AC401E0219BD05848438FB89C10369C58C15E43BECB1046696E1DEE5A1`; after: `624CC0A1AFDC7F78E4E18E6D4DC46034122C1C38F5F337F3BA0EBFAD4832D149`.
- Original facsimile SHA-256: `B0C35E8F24446049840156A5680A7BB435D8194F2CB7DCCF96D10F78338DE04D`.

This source acquisition expands the inspected portion of one 1913 contribution only; it does not close the 1913 model reconstruction or the Planck publication corpus.


## Scope supersession 2026-12-09 — BBAW-1913-ORIGINAL full article images

The preceding 1913 entry logged title page and printed pp.350–353 as inspected, with pp.354–363 unread. That was an interim checkpoint, not the final inspection scope. Subsequently rendered and visually inspected the remaining ten original article page images, pp.354–363, from the same locally acquired official facsimile. All 14 article pages pp.350–363 and the institutional title/metadata cover have now been visually inspected. Equations (1)–(35) and surrounding prose were read on the original images. The pages set out oscillator capture/emission and electron-kinetic hypotheses, stationary band populations, equilibrium balances and Planck’s proposed thermodynamic interpretation. Full algebraic rederivation, normalization checks and reconciliation with cited earlier equations remain outstanding; page coverage does not imply a completed modern proof.

The facsimile remains SHA-256 `B0C35E8F24446049840156A5680A7BB435D8194F2CB7DCCF96D10F78338DE04D`; the immutable recovery-era source-log snapshot is unchanged. Updated source log, matrix, source packet and proof ledger now state the superseding inspection scope.

- Source log before: `66167F665B2E86575E4888AEBA4DFAC83376E382FC753D423E9638CA97DEC772`; after: `6F446939C6808096A9F5B0F18DACA3CCAE7F08E7029D1F9AA0DBD6C339F95A57`.
- Matrix before: `5131623996BC2415D694D021C0DC20EB2F3348A085A23644A4DE8740CE3D5843`; after: `C45E86C25919A95151116F0EA99EECA68EFA6260091587797384E6EE724A7F3C`.
- Source packet before: `3FCB35415B9E1340B326D2C94E28FB287C029600ABC7FFA3DA30C9369C26D670`; after: `76179F423C3A45AAE919FAB7EEA84C14FC57CEBDEC0F6E7DDE1F55EFF4C758D1`.
- Proof ledger before: `624CC0A1AFDC7F78E4E18E6D4DC46034122C1C38F5F337F3BA0EBFAD4832D149`; after: `57347609C90A3BCEBDF12418C84840C992394F27F5EFBE3676CB58A8800BDAB3`.

This supersedes only the read-limit status for this original. It does not claim a finished derivation, physical validation, corpus completeness, or chapter freeze.

## Access-failure receipt 2026-12-09 — BHL 1923 proceedings item

The recovery-era immutable source-log snapshot remains unchanged. The mutable source log before this access receipt had SHA-256 6F446939C6808096A9F5B0F18DACA3CCAE7F08E7029D1F9AA0DBD6C339F95A57; after appending the refusal record it has SHA-256 0CE3CB3AF66B6680C920FDAC5A3B361C1B288F9AD147A6345F18719516B2EEFC. A direct request to BHL item 340914's PDF endpoint returned a Cloudflare block page. No pages or text were obtained; this route is closed and will not be retried through another BHL path. This does not erase or extend the earlier separately logged targeted Google Books reads of pp.350–358. Those remain selective page-viewer inspections, not complete transcription or full derivation.

The current C01-S01 chapter SHA-256 is EF3971CE067FF95D7BFAFBB833906B0278B0FD9E2A4B66A59A640E0D6049A896. Terra36's bounded successor review reported the 1917 equation insertion and presentation checks passed. This receipt is source-access bookkeeping; it does not upgrade the chapter's review scope or close remaining obligations.

## 1923 page-scope update and independent reconstruction — 2026-12-09

The mutable source log before this addition had SHA-256 0CE3CB3AF66B6680C920FDAC5A3B361C1B288F9AD147A6345F18719516B2EEFC; after appending the bounded Google Books OCR/page-image recheck it has SHA-256 E933E911C35697508DCDD745D55DF41D563894133128E69F5D0DEBA277DA6DDC. Newly recorded direct image observations are limited to original pp.350, 354, and 357; accessible OCR segments cover pp.350–358 but displayed formula images are missing from extracted text. No full page-by-page visual transcription is claimed.

The equation-by-equation author reconstruction is in corpus-planck-luna-1923-fluctuation-reconstruction.md, SHA-256 0D29D5BCC0908412BC660A3BFA2BD54F0F89C6CEDE681EF9509033BF2F18C6BF. It independently derives (i) the random-phasor recursion and large-p exponential energy law and (ii) the negative-binomial finite-N quantum oscillator law, its exact variance and large-N Gaussian limit. It flags source-image/OCR gaps and historical comparison obligations. This note is not independently reviewed yet and does not close the original-source audit.

## 1923 reconstruction precision successor — 2026-12-09

Terra36's independent check confirmed the phasor recursion/moments and finite-N oscillator variance. The initial reconstruction note hash 0D29D5BCC0908412BC660A3BFA2BD54F0F89C6CEDE681EF9509033BF2F18C6BF was superseded with three precision repairs: (1) phrase the CLT result as weak convergence of E/(pε) to Exp(1), not pointwise convergence of energy densities; (2) include the adjacent two-mode tie when (N−1)x is a positive integer; and (3) assign the E′=0 phase-kernel case its correct Dirac law. Successor note hash 2DE80D6451BC5B3F0CDCE4A3721075824660871DD3E2D30AA658A8776EA541B0. This successor is awaiting Terra36 recheck.

## 1925 monatomic-gas source read and reconstruction — 2026-12-09

The recovery-era log snapshot remains byte-identical at SHA-256 A7000EE7FFFFA3EB5C86421AD52F3C15F04DC553B40C069BF34D6A8479179D42. The mutable source log before the 1925 inspection record was SHA-256 E933E911C35697508DCDD745D55DF41D563894133128E69F5D0DEBA277DA6DDC; its current hash is 901447C5C5A0611000D5809F8CCCC3465BE38B2CEC10AF43BB202F0E35F4D290. The new record distinguishes accessible OCR segments for pp.49–57 from the directly inspected original images pp.50, 51, 54, and 57; this is not a page-by-page visual collation.

The author-side independent reconstruction is `corpus-planck-luna-1925-gas-reconstruction.md`, SHA-256 E4C15B11BED65EF5DE526F7497C50DB1521BE6DBFDC67F43D9128A63AD5FD3BC. It derives the phase-cell state count and boundary energy, retains the arbitrary level offset and unit-weight hypothesis, derives the high-temperature correction using Mellin analysis, and records the source's general-weight/nonuniqueness caveat. Endpoint precision: the Mellin representation is used only for 0≤α<1; at α=1 the zero-energy state is separated before expanding the remaining sum. Terra36 has been asked for an independent mathematical check. Einstein-source comparison, alternative weights, and complete original equation-image collation remain open.

## 1925 gas reconstruction precision successors — 2026-12-09

The first reconstruction note, SHA-256 E4C15B11BED65EF5DE526F7497C50DB1521BE6DBFDC67F43D9128A63AD5FD3BC, was corrected after Terra36's independent review. Successor 30306D14DD8EA34B83DAD13C2CAB3CCA42EC31F7804B229414D860EB43115611 clarified that the N!-corrected phase volume is semiclassical and that n^N is Planck's effective-counting prescription, and added the next Mellin residue with derivative control. Terra36 correctly noted the contour must pass s=−2 to establish the claimed O(σ²) remainder. Current note hash BF927D1EA067BC5C8160BBD07E956F82471E30302C94B21D887BEB6390E636E7 explicitly includes the −2 residue, moves the contour to Re(s)=−2−δ, records the O(σ^{2+δ})/O(σ^{1+δ}) bounds, and includes the endpoint α=1 expansion. The source log itself did not change in this correction. Terra36 is checking this exact successor; no source-collation or whole-corpus pass is implied.

Terra36 completed a bounded mathematical review of the 1925 gas reconstruction at BF927D1EA067BC5C8160BBD07E956F82471E30302C94B21D887BEB6390E636E7 and reported PASS. The report is `book/reviews/ch01-s02-1925-interim-terra.md`. It confirms the phase-volume/Stirling coefficient, Mellin residues and differentiated remainder, α=1 split, energy coefficient, and numerical checks. It does not inspect the 1925 or Einstein originals and leaves source collation, alternative weights, low-temperature behavior, Einstein comparison, and corpus completeness open.

## Planck 1925 source-packet scope update — 2026-12-09

Updated `corpus-planck-luna-source-packet.md` to record the four added 1925 gas-page image reads and Terra36's bounded mathematical review, while keeping the complete equation-image collation and thermodynamic regimes open. The revised packet hash is 6FBDFF3B6E81A5ED4899FC34428A7CF6943576AD78D79B93BAD8697BF348194B. The 1925 entropy item remains limited to original pp.442–443 and 451. An attempted reader revisit on 9 December yielded only the Google Books page shell; browser-control failures occurred before new source text or page imagery was visible, so no read claim was expanded. The C01-S02 checkpoint now carries that exact limit and is SHA-256 76D5C51ED20E2559F4C03EFD385B4D14ABB1CBE456EF51EAF7A5334920A81FF0. No original 1925 entropy claims or source-log entries changed.

## 1925 gas asymptotics mathematical milestone — 2026-12-09

Conditional consequences of the source-read spectrum are written separately in `corpus-planck-luna-1925-gas-asymptotics.md`. Terra36 reviewed predecessor hash 83B18563B52432391DC891E0CC8BE806C33773C30E63DA5AA84774F80A765139 and reported bounded mathematical PASS (report `book/reviews/ch01-s02-1925-asymptotics-interim-terra.md`). The report checks unit-weight low-temperature tails and error exponents, the α=1 zero-ground state, and the weighted high-temperature Riemann-sum coefficient; it does not collate Planck §6. Successor hash 698A9A0AFB0812F4BE30FE9CEE8DD9E46B0438A211C75C1017988F8F1A3E5912 clarifies reindexing the first and second occupied excitation when an intermediate statistical weight vanishes. Terra36 was asked for a narrow edge-case status recheck. No source-log content changed.

Terra36's narrow successor recheck for 1925 gas asymptotics hash 698A9A0AFB0812F4BE30FE9CEE8DD9E46B0438A211C75C1017988F8F1A3E5912 passes. The occupied-level indices and remainder exponents correctly reindex when intervening weights vanish, including the single occupied-excitation case. This remains a bounded mathematical verdict under explicit weights, not an original-source collation.

## 1925 Academy entropy page-scope expansion — 2026-12-09

The mutable source log before this update was SHA-256 901447C5C5A0611000D5809F8CCCC3465BE38B2CEC10AF43BB202F0E35F4D290; after adding a separate source-item read record under GOOGLEBOOKS-1925-SITZUNGSBERICHTE-ORIGINAL it is 60CD7FDDD1601E7B7710DB1752251C45C5139715C8BCE6B964D97E208DFC3F6E. I opened the original Google Books page images for printed pp.442–451 in sequence. The new record separates the Academy entropy paper from the distinct 1926 journal paper, gives page-specific observations, and preserves the p.442 toolbar/read-limit and incomplete equation-transcription caveats. No local PDF was acquired, no 1926 article content was read, and this is not a full algebraic/source collation.


## 1925 Academy entropy article page-image expansion — 2026-12-09

Source-log before: `60CD7FDDD1601E7B7710DB1752251C45C5139715C8BCE6B964D97E208DFC3F6E`; after sequential page-image observations and corrected read limits: `6AA56532EB29F54069A3450CDABBA9B8B8412ACD5E74001E4FCEC27719FC38E0`. The original is the same 1925 Academy volume and access route already recorded; no new resource was contacted. Recorded pp.443–450 formula/page observations and p.451's future-clarification statement. Added the author reconstruction pointer and kept p.442 obscuration, incomplete intermediate-equation transcription, and separate unread 1926 versions explicit. The immutable recovery-era snapshot was not touched.


## 1925 entropy definition and modal-approximation precision — 2026-12-09

Source-log before: `2A70D7220776E5E378F0E783C994DF01DF51F55ED42B7366065192F903028591`; after clarifying that p.451 postpones the definition of P in (1),(3) and recording pp.447–448 equations (22)–(24) as nearest-integer modal approximation: `B5C413A085DE2A3CBBA40991FE14FEDA5F52D44FDC5BBDE341A404D394BE42CF`. This update preserves the exact-shell multiplicity as g(E), separate from Planck's P, and distinguishes Planck's real root/rounding instruction from the exact integer mode derived from the ratio. No new external item was accessed; the original page images were reread in the existing full-view copy.


## 1927 German light-quanta original read — 2026-12-09

Added source record GOOGLEBOOKS-1927-NATURWISSENSCHAFTEN-ORIGINAL after reading the complete three-page German item (pp.529–531) through Google Books accessible text and inspecting page images. Dedicated note: corpus-planck-luna-1927-light-quanta-source-read.md, SHA-256 bc88075b25062f5a22d944383689269be6d1a31a03d32ddc919ff7b5b8f2d638. Updated matrix row P-1927-49 from metadata-only to source-read with quantitative reconstruction and English-version collation obligations. Matrix retains 96 candidate/version rows. No local scan retained; no claim of diplomatic transcription or English/German collation.


## 1927 fluctuation reconstruction and Einstein source lead — 2026-12-09

Added a narrowly scoped source-log record for Einstein’s 1909 *Über die Entwicklung unserer Anschauungen über das Wesen und die Konstitution der Strahlung* (printed pp.817–825), recording only accessible text extraction around pp.821–825; no page images were inspected and formula OCR is explicitly not relied on. Updated Planck’s 1927 record to point to the author reconstruction and preserve its limits. The source-log recovery-era snapshot remains immutable at A7000EE7FFFFA3EB5C86421AD52F3C15F04DC553B40C069BF34D6A8479179D42. The mutable source-log predecessor hash was not captured at the mutation boundary; current hash is D241427466F7F09EDDF839FB8C7626FFD0C70BFB6EEF272FED914BD94B98EDE0. Source packet hash DD6EA42D60FDD6BE90661E56181DCEC2A4FC364CBBB7409BFF33DC6C269CC75B.

Added the author-side quantitative reconstruction `corpus-planck-luna-1927-fluctuation-reconstruction.md` (SHA-256 97423C2847ED5768A40DDC5DDA58ACEECF7A8F4C1D1F137E95A7346BCD6CDFB9) and updated matrix row P-1927-49 with independent-review, Einstein-page-image and English-version collation obligations. Matrix remains 96 candidate/version rows; current matrix hash 4F909E7DDA5448C084D65FF5CA5E779A931E215DE77C69F93D6A4A7C308F1B65. The formula is derived from the exact canonical identity and Planck spectrum under explicit modern assumptions; the 1927 communication prints no calculation, so this is not a claim that Planck gave this derivation. No corpus-completeness claim is made.


## 1927 variance reconstruction precision successor — 2026-12-09

Terra36 reviewed the preceding reconstruction and confirmed the variance algebra, mode count, and asymptotic ratios; the exact canonical variance does not imply a Gaussian energy law. Repairs clarified the exact finite-band integral before the narrow-band expansion, moved the continuum/thermodynamic limit before the band-density limit, corrected the entropy exponent parentheses, and distinguished factorizing partition functions from additive log partition functions. The current note is `corpus-planck-luna-1927-fluctuation-reconstruction.md`, SHA-256 FA87AB65889F14F107AB0FAB3CF7C848C88291ABC105D7EEC1C23D85A7BCF64D, sent to Terra36 for final bounded successor confirmation. The 1927 original still supplies no printed calculation; all reconstruction assumptions and source limits remain explicit.


## 1926 second-law access failure and conditional comparator — 2026-12-09

The 1926 proceedings volume’s Google Books PDF link returned an automated-traffic page requiring browser JavaScript/CAPTCHA; no content was received and the source is marked not to be retried through another route. Source-log SHA-256 before receipt: D241427466F7F09EDDF839FB8C7626FFD0C70BFB6EEF272FED914BD94B98EDE0; after: FA705A167A559790F1E3745B4A47E5D27DD7C8D41768045E426C1BA8C7EA7A81. The immutable recovery snapshot remains untouched. A separate modern conditional Markov entropy theorem is in `corpus-planck-luna-1926-conditional-markov-h-theorem.md` (SHA-256 265557b1c45b011bb7bd430b86ee58b16a86ef2fe63115b0d7b72e2cbb5b98d7); it does not purport to reconstruct Planck’s paper or source its hypotheses.


The conditional Markov theorem was independently reviewed by Terra36: the log-sum proof, equality criterion, Gibbs/free-energy identity, and entropy-versus-energy qualifications passed. A wording correction distinguishes the excess free energy F−F_eq, which tends to zero under irreducible/aperiodic convergence, from F itself, which tends to F_eq. Current theorem SHA-256: 619C57EB171E3F4AF7704412AE514ABB37BFEC8CF4C0088A06E32E24F937D5FD. This remains a modern conditional comparison, not a reconstruction of Planck’s unread 1926 paper.

Terra36 then issued bounded mathematics PASS on the corrected exact hash 619C57EB171E3F4AF7704412AE514ABB37BFEC8CF4C0088A06E32E24F937D5FD; independent report: `book/reviews/ch01-s02-1926-conditional-markov-terra-review.md`. No Planck original text was accessed, and the comparator remains unconnected to the unread 1926 source.


## 1915 phase-space precursor original-page read — 2026-12-09

Source-log before: `FA705A167A559790F1E3745B4A47E5D27DD7C8D41768045E426C1BA8C7EA7A81`; after: `99E58A51BD099525206D31BD3AFACA3FAD6A6A67019DE38A6598CD4621D424B6`. Added separate original-page-image records for Google Books DPG volume `7MfiAsHbP5IC` (Harvard scan) and Academy volume `n0g8AQAAMAAJ` (Cornell scan), with exact URLs, page ranges, viewer method, formula read limits, and explicit non-download provenance. Updated the BBAW pagination-conflict item after visually inspecting pp.407-418 and adjacent p.419: the first DPG communication closes on p.418; a separate Planck entropy-constant note begins lower on p.418 and continues on p.419. Whether the catalogue span includes a combined offprint or is a citation error remains unresolved. The immutable recovery snapshot was not modified. Reconstruction note: `A33CAC14B652D94A5F777A87446ABC9C05A1EAC5AD02E70B8AD404BE32AB1142`. No chapter HTML or navigation block was edited.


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

## 1915 second DPG reconstruction progress — 2026-12-10

Created corpus-planck-luna-1915-second-dpg-reconstruction.md, SHA-256 14B84B7808730AD0B3202203A8A9AB0826BB0F250EF74B88CEC5DE55BCEB3F67. Original page images pp.438–451 were read in the already documented visible Harvard-attributed Google Books viewer for volume 7MfiAsHbP5IC; no PDF or alternate endpoint/client was used. The note maps the displayed equations (28)–(69), reconstructs the boundary-function and assigned cell-weight framework, derives the canonical statistical formulas under finite-sum/partition-function hypotheses, independently derives the regular-bound central-force phase-volume formula (58)–(60) by action variables, and derives oscillator cell means/multiplicities and high-/low-temperature limits (61)–(69). It does not claim to derive all source coordinate Jacobians (51)–(57), prove global existence/uniqueness of Planck’s general boundary families, or diplomatically collate every line.

Updated source-log entry to record the actual equation-level work and residual limits; recovery snapshot remains unchanged. Source-log SHA-256 changed from 99E58A51BD099525206D31BD3AFACA3FAD6A6A67019DE38A6598CD4621D424B6 to A7BB27DBA999183D0FCBE9DCFA06F7C637F7F7389C0E15D91C625339D60D8707. Proof-ledger SHA-256 changed from F5D5709F2EFE0B131AAA4B689F75A628F8597DFD1B51ABB1C978F917EC70979E to 23FA80018011F5217EDB6FD2D05FDB10067307F9D2D48AD40C6C5335E960BE10. This is a bounded reconstruction note, not an independent review or chapter/corpus acceptance.

## 1915 second DPG full-Jacobian and energy-moment successor — 2026-12-10

Terra36 reviewed the first DPG-II reconstruction candidate and requested two explicit proof steps: derive the whole six-dimensional measure rather than cite only a 2×2 determinant, and justify the high-temperature energy limit by a first-moment argument rather than differentiating Z~a^-3. Both are now supplied in corpus-planck-luna-1915-second-dpg-reconstruction.md, exact SHA-256 8FDBDB79646E8E5E781EE6B840C313306C696A3805409801626F97A9824E806C. The angular Jacobian is obtained from |dη/dv| and the angular-coordinate map; multiplying by dρ/du gives D=mv sinθ'/|ρ|. Angular integration and both radial branches reproduce 16π² v du dv ∫m dr/|ρ|. For the oscillator high-temperature limit, the partition sum and weighted first moment converge separately by Riemann sums, yielding the energy ratio 3. Terra recheck requested. Full diplomatic collation and global boundary-family existence/uniqueness remain open.


## DPG-II reconstruction and integration correction — 2026-12-10

The source-log DPG entry's `use` field now points to the actual author reconstruction of equations (28)–(69) and its bounded mathematical review, instead of describing those equations as wholly unworked. The page-image read scope remains pp.407–418 and pp.438–451, with no distribution-date inference and no claim about the adjacent entropy note's content. DPG entry source-log SHA-256 changed from `2A9875362C407D28A584E86C341B253C60F430BDD88B6488A42914B326A60335` to `07AA7DE50D1605401E90BD13757E7FDF95358A69D89674DF1855EEBD006F890D`. Proof-ledger M05/M15 now distinguish the bounded reconstruction and Terra's limited source sample from still-open diplomatic collation and global existence/uniqueness; ledger SHA-256 changed from `74A0F559ACAA861CAC05417B8D938596FEB29936D69EE30B271747D8E4DD9676` to `AAA1DA178514316215A1CDF30F7BDE84A738C2551DFD20A38E2E10E769331A36`.

The complete reconstruction is integrated in C01-S01 as a details section. Chapter SHA-256 changed from `C57E4CCE42753A6C9F8300C22C14D2D903CEF59F60707A94D4D1ED86ADCE2D20` to `7078B5D214371BDC5630CEAEEC1CD48021F246C2B1A4BE479C3F20C161F51A71`; the three `CHAPTER-NAV` marked blocks are byte-identical. Terra36 bounded math PASS on the source note at `8FDBDB79646E8E5E781EE6B840C313306C696A3805409801626F97A9824E806C`; exact integrated chapter recheck is requested. Root local browser/print check recorded 1440/390, 1068 MathJax nodes, zero errors/overflow/broken links/duplicate IDs, mixed solution states restored, all solutions text present in the PDF, 41 pages.


## DPG-II markup, provenance, and print successor — 2026-12-10

The source reconstruction note now escapes three strict inequalities with `\lt` to prevent HTML parsing from swallowing parts of the math. Its hash changed from reviewed algebraic predecessor `8FDBDB79646E8E5E781EE6B840C313306C696A3801626F97A9824E806C` to `6AED56FD09747A74603E9356EAE9C797102A0A4EB353053629071D10CA3E45E1`; no algebra or source claim changed. Terra's report records direct inspection of pp.438, 446–448, 450–451, but complete pp.438–451 diplomatic collation remains open.

C01-S01 successor SHA-256: `E93D547CD0AE0FEF7DCC5311B5CB52E8AA208F82E397B406B1DCFC6EE7F8B308`. The inserted reconstruction now links to the review report without exposing internal agent identifiers or hashes to readers. `beforeprint` opens all details elements and `afterprint` restores the original open states; this repairs omission of the closed DPG-II reconstruction from print output. Exact reader-check report SHA-256 `EF38D917DA1385380FFB7A30FBC8181AAB3A764413AD3D9AB025899C5D2FE4F0`: 1440/390, 1071 MathJax, zero errors/overflow/failed images/broken links/duplicate IDs, mixed problem solution state restored, all solutions in PDF text, 47 pages. Actual pages 19 and 22 visually inspected for the Jacobian and Riemann-sum proof. Exact-byte Terra print recheck requested.
