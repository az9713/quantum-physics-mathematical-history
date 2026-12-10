# C46 renormalization author checkpoint

## Current scope and status

book/chapters/ch46.html is now an author manuscript for Pauli–Villars regularization, a one-loop QED vacuum-polarization coefficient, subtraction, threshold behavior, and one-loop scale dependence. The selected one-loop calculation has passed Terra's bounded independent math review; the chapter is not fully history-reviewed, browser validated, or complete at the source-image level. The replacement opening scalar toy is no longer the chapter's main result.

Current author snapshot SHA-256: 75005259C39355211A4573263E34E7EE1E08115323D05155C83FBB042F1C036B; 33,692 bytes. This is an author checkpoint, not a frozen acceptance hash. Recompute after every repair.

The chapter uses two algebraic Pauli–Villars moment conditions, applies the same regulator species to both fermion lines of the complete loop, derives a finite-regulator Ward contraction, combines denominators, Wick rotates for spacelike external momentum, evaluates the subtracted radial integral, takes a fixed-momentum regulator limit, and derives low/high-energy scale behavior. §46.6 now reconstructs original §2 and §3 methods. Original §5 magnetic-moment result remains source-reported, not independently derived, because an APS text-layer formula/value discrepancy is documented pending page-image collation. It explicitly does not claim all-orders identities, a full Callan–Symanzik system, nonperturbative QED, or an exact physical Landau pole.

## Primary source access

Pauli and Villars, Rev. Mod. Phys. 21 (1949), 434–444, DOI 10.1103/RevModPhys.21.434. The APS public PDF text layer was opened and read for pages 434–444. The direct PDF download returned 403. The controlling source text supports their distinction between formalistic auxiliary masses and physical auxiliary particles, the discrete mass conditions, and the whole-expression/no-factorization rule for vacuum polarization. The publisher's scanned page images were not saved or visually inspected. Do not claim visual primary-page verification.

Ward (1950), Gell-Mann–Low (1954), Weinberg (1960), and Bloch–Nordsieck (1937) are bibliographic/abstract leads only in this author pass; original pages need acquisition and inspection before a detailed history reconstruction. Pauli–Villars's named antecedents are recorded without independent technical claims.

## Supporting records

- ch46-source-ledger.json
- ch46-claim-ledger.json
- ch46-equation-ledger.json
- ch46-figure-ledger.json
- ch46-threshold-results.json
- ch46-remaining.md
- book/code/ch46_threshold.py
- book/figures/ch46-threshold.svg

## Immediate independent checks

Independent math review by Terra is complete for the selected one-loop mass conditions, Euclidean tensor reduction, scalar sign and 2α/π normalization, fixed-path subtraction, low/high limits, beta coefficients, and truncated ODE. Independent Euclidean tensor quadrature supports transversality and normalization but is not a proof. Terra found the §3 first-order generator equation correct after revision. The §5 extracted-text I2 discrepancy remains open. The historical reviewer should check exact original paper wording/pages and the distinction among Ward, Gell-Mann–Low, and later RG formulations. The static source and visual review statuses are separate.

## Presentation status

The chapter's MathJax and print minimum-width rules are present. The figure code executed successfully: low-x ratio b(10^-3)/10^-6 = 0.042441309063272606 versus expected 0.04244131815783876; high-x b(10^6)=0.21220659078792056 versus 2/(3π)=0.2122065907891938. Browser 1440/390, print 794/673, A4 PDF and solution-open restoration remain pending. C46 local-file browser preview was explicitly rejected: `cua.createBrowserTab("chrome", "workspace/book/chapters/ch46.html", {sessionName:"📘 C46"})` returned: `Navigation blocked: file protocol is not allowed. Only http: and https: URLs are permitted.` No alternate preview, server, or rehost was attempted. Browser/print validation is BLOCKED / UNVERIFIED pending root-handled permitted preview or user step.

Static source checks on the current author snapshot: 15 display opens/closes and 204 inline opens/closes match; no duplicate IDs or missing local links; all 12 numbered equation tags are present; all five JSON ledgers and the SVG XML parse. The local-file browser preview was blocked by browser URL policy, so no browser or print-render claim is made.

## Freeze protocol

Run targeted static, browser, print, figure, and source-link checks after mathematical repairs. Obtain separate mathematics and history reviews. Save actual final HTML SHA-256, byte count, code result, actual browser/print outputs, and unresolved defects. Do not call author checks independent acceptance.

## New §5 source/math discrepancy

Terra identified that PV1949 §5 uses an extra-mass regulator convention with unshifted physical species M0=0; do not mix this with the chapter loop convention M0=m. Under the text-extracted Eq. (58), the unregulated I2 integrand has antiderivative (2/3)[x^2-x^3/sqrt(1+x^2)] and limit 1/3, which with the prefactor in the extracted text gives π/(12m^2); adjacent prose states π/(6m^2). Equation (58a) J2 is consistent for M0=0. This may be a text extraction, notation, or source-print issue. No original page image has been visually inspected. §46.6 now records this explicitly, treats Δg=α/π as source-reported rather than independently derived, and leaves original-image collation/independent reconstruction open.

Final Terra bounded recheck requested for raw SHA-256 75005259C39355211A4573263E34E7EE1E08115323D05155C83FBB042F1C036B after fixing a duplicated TeX backslash in the continuous-spectrum moment bound. Browser/print remain blocked/unverified; §5 source-image reconciliation remains open.
