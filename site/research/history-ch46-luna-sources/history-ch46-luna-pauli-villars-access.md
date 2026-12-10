# C46 Pauli–Villars original access attempt — partial

Date: 2026-12-09
Reviewer: GPT-6 Luna
Scope: public access to Pauli and Villars, “On the Invariant Regularization in Relativistic Quantum Theory,” Rev. Mod. Phys. 21, 434–444 (1949), especially the printed p. 444 Eq. (58) discrepancy. This is not a full historical or mathematical review.

## Access attempts and evidence

- APS article record: https://journals.aps.org/rmp/abstract/10.1103/RevModPhys.21.434 . The APS web index identifies W. Pauli and F. Villars, publication 1 July 1949, receipt 10 May 1949, and pagination beginning at 434. Its extracted first-page text gives `REVIEWS OF MODERN PHYSICS / VOLUME 21, NUMBER 3 / JULY, 1949`, the title, author names, ETH Zurich, and receipt date. These are web-extracted text, not my inspection of an original page image.
- Publisher PDF link: https://link.aps.org/pdf/10.1103/RevModPhys.21.434 . Direct unauthenticated CLI requests to both `link.aps.org` and `journals.aps.org` returned HTTP 403. The Chrome page displayed APS “SECURITY CHECK / Checking your browser”; I did not bypass or interact with the check.
- APS Harvest API public probes returned HTTP 401 or 404: `https://harvest.aps.org/v2/journals/articles/10.1103/RevModPhys.21.434/fulltext` and `.pdf`.
- Internet Archive public metadata checks for guessed issue items `sim_reviews-of-modern-physics_1949-07_21_3` and `reviews-of-modern-physics-volume-21-1949` returned `{}`. Advanced search for the exact journal title and year 1949 returned zero records.
- CERN public search surfaced a PDF filename `RevModPhys.21.383.pdf` for another article in the July 1949 issue, but unauthenticated direct retrieval returned 7,129 bytes of error content, not a PDF. The targeted `RevModPhys.21.434.pdf` path did likewise. No image or PDF was recovered from CERN.

## What the APS text layer does establish (not image-verified)

The web PDF extractor returns the complete article text, including printed pp. 443–444. On the final printed page it extracts Eq. (58) as

`(I_2(0))_R = (π/(4m²)) ∫₀∞ x² dx Σ_i c_i { (Ω_i² + x²/3)/Ω_i³ − (2 + Ω_i² + x²/3)/boldΩ_i³ }`,

with `Ω_i=(x²+μ_i²)^(1/2)` and `boldΩ_i=(1+x²+μ_i²)^(1/2)`. The same text layer gives Eq. (59), the unregularized reported value `I_2(0)=π/(6m²)`, and the regularized reported value `(I_2(0))_R=π/(8m²)`. Substituting `μ_0=0` into the extracted Eq. (58) gives an integral whose antiderivative is `(2/3)[x²−x³/sqrt(1+x²)]`; its limit is 1/3, implying π/(12m²) with the extracted prefactor. That does not equal the neighboring prose’s π/(6m²). This arithmetic check is conditional on the web-extracted equation being faithful; without the page image, I cannot locate whether the discrepancy lies in OCR/text extraction, typography, or source notation.

The same extracted text contains additional remark A and an alternative integral for the regulated value. I have not collated those equations against a page image. No original-image claim, correction attribution, or resolution is warranted yet. C46 correctly marks the source/math issue unresolved.

## Status

Source collation remains partial and blocked on publicly accessible original page images or another lawful, readable facsimile. Do not promote the text-layer extraction to a facsimile check. No borrowing, login, or CAPTCHA/security-check bypass was attempted.

- Google Books search for `Reviews of Modern Physics` volume 21 (1949) and its July issue returned APS issue/article records but no matching Google Books volume scan. I did not access a borrow or sign-in flow.
