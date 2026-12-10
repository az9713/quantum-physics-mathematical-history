# Yang portrait restart checkpoint

## Assignment
Author `book/lives/yang.html` and uniquely prefixed `book/research/life-yang-*` artifacts only. Do not edit shared metadata, chapters, stylesheets, or another author's files. Independent review by Terra is required; do not self-certify.

## Current source basis
- Tsinghua-hosted Chinese chronology, whose page 1 says it was originally published in a 2002 book and revised by Yang in 2010; downloaded to `book/research/life-yang-chronology-2010.pdf`, SHA-256 `B76098EFF9F3F2695D7C938EFB2F9726BD45F3FD8F4968F21518592B8B6BDE7C`. It is 12 pages and includes entries through 2021; post-2010 authorship is unestablished. A distinct 2011 English chronology exists but was not used or inspected. This is retrospective chronology, not an archive of contemporary records.
- Stephen L. Adler, “Chen Ning Yang Retrospective,” Institute for Advanced Study, 2026. Read online; cites Yang's 1983 and 2013 Selected Papers and Commentaries. Those volumes themselves were not inspected.
- Official Tsinghua older Nobel-derived biography, official Tsinghua 2025 obituary, Royal Society fellow record, APS article records, 1957 Nobel lecture, 1962 New Yorker article, and AIP catalogue for Lee oral history. See source ledger for source-specific read limits.
- Original-page images personally available and inspected: Lee–Yang 1956 parity article, printed p.254 (first page only); Yang–Mills 1954 source excerpt, page 1 visually inspected, rest of article not read here.

## Historical boundaries
- The 2010 timeline says Yang's birth was 1 October 1922; older Tsinghua/Nobel-derived English biography says 22 September, which it reproduces from the passport-era record. Use 1 October with an explicit discrepancy note and sources.
- The older Tsinghua biography says Yang taught at Chih-Li Tu's high school; the Chinese chronology says he chanced upon her in Princeton in 1949. The latter does not say it was their first meeting, so no incompatible first-meeting claim is made.
- Chinese chronology p. 4 says the friendship between Yang and Lee ruptured in 1962; it does not establish the formal end date of scientific collaboration. No cause or priority judgment is inferred.
- The Royal Society lists marriage to Weng Fan in 2005, while the Chinese chronology and Adler state 24 December 2004; the portrait selects the two-account date and discloses the conflict. Stony Brook records are phrased as offer/appointment in 1965 and start in 1966, consistent with Adler's attributed Yang recollection.
- Lee's 1964 oral-history transcript is catalogued at AIP/Columbia, but its contents were not accessed. Yang's 1983/2013 first-person writings are cited secondhand in Adler's retrospective, not directly inspected. The 2010 chronology notes Yang's response essays on the dispute, but the essays' arguments have not been read. Do not adjudicate the dispute.

## Current completed state
- Draft biography exists at `book/lives/yang.html`, with paragraph claim IDs LY01–LY23 and explicit citations/access limits.
- `life-yang-source-ledger.json` maps every claim to source IDs; `life-yang-event-ledger.json` records chronology and unresolved conflicts.
- Browser check at 1440 and 390 CSS pixels found zero horizontal document overflow, missing fragment targets, or page errors. All five local links resolve.
- A4 Chromium print produced 8 pages. PyMuPDF text bounds on all pages remain inside the page box; pages 1 and 8 were visually inspected.
- Current HTML SHA-256 before source repairs: `E3A7164DFDD546D1A0E3CED8C27E80B5AEE327365F2F0FE4EB9B2ABC0B30AE9D`; repair in progress; recompute after rerender.
- Print bounds across all 8 A4 pages: left 42.75 pt, right 554.21 pt, top 42.75 pt, bottom 796.97 pt, within page box 595.92 × 842.88 pt. Pages 1 and 8 visually inspected.
- Rerun the browser/print script and update the hash after any edit. Independent history review by Terra remains required.

## Repair checkpoint, 2026-12-09

The source listed above as an English timeline is actually the Chinese-language 12-page chronology, SHA-256 B76098EFF9F3F2695D7C938EFB2F9726BD45F3FD8F4968F21518592B8B6BDE7C. Printed pp. 1–12 were rendered; relevant pp. 1–5, 7, 10–12 were image-checked, including the later p. 11 image and p. 12 created under the unique `life-yang-luna-` prefix. A separate 2011 English chronology exists but was not used. The hosted Chinese copy includes entries through 2021, while its p. 1 states the subject revision occurred in 2010; later-entry authorship is unknown.

The biography now narrows the Chemistry-to-Physics statement to the chronology’s registration sequence and Adler’s account of enrollment; distinguishes Adler’s “abortive” experimental attempt from the chronology’s statements of year-and-a-half work and poor hands-on skill; attributes the medieval-cloister comparison to Fermi as recalled by Yang; reports the p. 4 friendship rupture without claiming that it dates the end of scientific collaboration; corrects the marriage and later-event page locators; treats the Tu high-school connection and Princeton chance encounter as compatible accounts; discloses the Royal Society 2005/2004 marriage and 1965/1966 Stony Brook date differences; and avoids assigning post-2010 chronology entries to Yang.

Source and event ledgers were updated and JSON-validated. The existing 1440/390 browser check and 8-page A4 PDF were regenerated after repair: no horizontal overflow, missing anchors, page errors, or local-link failures; all text remains within page bounds. Exact current HTML hash is recorded after the final rerun below.
Final current HTML SHA-256: E42D1946B40565C5E1D8AB7D12D8EB0C7C69EB52D6BD25A27DA394A6A907A6B5. Print bounds were regenerated with the final candidate.

## Latest print and source correction checkpoint, 2026-12-09

Terra identified that the Chinese chronology does not record Yang's mother's wartime daily labor, that the China/Chicago enrollment dates conflict rather than distinguish arrival from enrollment, and that the Chinese chronology ends in 2021. Repaired LY05 to attribute household-labor memory to Yang as quoted by Adler; repaired LY07 to report the late-1945 vs January-1946 enrollment accounts without reconciliation; removed the unsupported passport-origin explanation for the birth-date discrepancy; corrected the 2025 death source to the Tsinghua obituary/Royal Society only; and recorded the 1944 chronology master's-thesis vs 1945 Royal Society M.Sc. date discrepancy without choosing an explanation.

The print page background is explicitly white. Bibliography print font and spacing were reduced slightly with each source item kept intact, yielding an 8-page A4 PDF. Chromium recheck: 1440 and 390 viewport/document widths match exactly; no missing anchors, local files, or page errors. PDF bounds are in life-yang-print-bounds.json; all text lies within 595.92 × 842.88 pt pages, x=42.75–554.21 pt and y=42.75–792.91 pt. Pixel samples at all corners of rendered first and last PDF pages are pure white; both pages were visually inspected. Exact current HTML SHA-256: 4BB75DA28CC51F06848F558EB1D0579C2494A6CC2491B8978B6CA58347EDDFFD.

## Final review-ready successor

Removed the obsolete “independent historical review is pending” status from the reader-facing introduction and footer. Ledger fixes now also cite only Chinese chronology p. 11 for the 2015 citizenship-renunciation entry and describe the Chicago enrollment discrepancy as “year-end 1945” versus January 1946, without claiming a more precise day or reconciling the sources. Re-rendered: desktop/mobile widths match with no missing anchors or failed local targets; print remains 8 A4 pages with all text inside the page and white corners. Final HTML SHA-256: B6ADFA041C98F8FE2F8953F3733BFA79DFA87F59DA271FB1CA7CA84A6077B973.
