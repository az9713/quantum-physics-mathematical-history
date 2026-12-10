# Independent mathematics review: C43 (working checkpoint)

## Status

Independent review is in progress. The original checkpoint in this file covered `book/chapters/ch43.html`, SHA-256 `c874705caca5ffd79ca1f129c5da15cc8c845c98ec3840d005` (134,091 bytes, 9 December 2026). The latest bounded delta check is bound to exact raw-byte SHA-256 `5df922e90797fe0fd8b328d06f414f3772991eb50f64086be45eaea5d4c515b7`; intermediate review checkpoints at `40e316be...`, `10a07d51...`, and `e797be69...` are recorded below. This remains an author draft, not a freeze or acceptance. The chapter HTML was not edited by this reviewer. Since no archived copy of the intervening HTML snapshots is present in the workspace, unchanged earlier proof bytes are author-log reported rather than independently established by a byte diff.

I am the independent Luna mathematics reviewer; the author is Terra. Review priority is the exact printed Fierz and Pauli–Weisskopf source expressions, followed by all chapter hypotheses, proofs, solutions, figures, and final frozen-hash rendering/print checks. Do not treat this checkpoint as a final verdict.

## Early mathematical findings

### Fierz 1939 rank-four expression

I inspected original printed pp. 5–6 (equations (1.2)–(1.3)) and pp. 14–16 (equations (4.2)–(4.4)); relevant image files are `ch43-source-fierz1939-pdf5.png`, `pdf6.png`, `pdf13.png`, `pdf14.png`, and `pdf15.png`. Fierz explicitly constrains the physical tensor to be traceless in (1.2). Under the unrestricted symmetric-tensor reading of printed (4.2), the rest-frame rank-four operator with coefficient `[2+f(f−1)/2]⁻¹=1/8` is

`Kp = p − r² Δp/16`.

For `p=r⁴`, this gives `Kp=−r⁴/4` and `ΔKp=−5r²`; it is therefore not the full STF projector on all of `Sym⁴(R³)`. The modern projector (43.27), including its double-trace term, sends this pure double trace to zero. However, `r⁴` is outside Fierz's imposed physical STF domain. On an STF input `Δp=0`, the single-trace term vanishes and the expression reduces to the identity. Therefore this calculation alone does not establish a physical inconsistency or a defect on the restricted field space. The source's pp. 15–16 direct kernel-trace argument remains under review; any comparison must specify whether it is an unrestricted tensor identity or equality modulo the imposed trace constraint.

The independent algebra is implemented in `book/code/math-ch43-luna-check.py`; results are in `book/research/math-ch43-luna-results.json`. This code checks the rest-frame polynomial action and modern STF projector through ranks 0–8, not the full Lorentz-distribution interpretation of Fierz's operator.

In a fresh source-context pass I visually reread the actual local images for printed pp. 6 and 14–16. Equation (1.2) on p. 6 explicitly places the physical (A) tensor in the trace-free domain before §4. The p. 15–16 trace count is made while establishing consistency of those constrained field commutators; the pages do not establish that (4.2) is the full orthogonal projector on arbitrary `Sym^f`. Thus the reviewer polynomial test remains an off-domain extension test. I find no basis here for a claim that Fierz's physical construction fails, nor for assigning a correction cause or priority.

### Pauli–Weisskopf 1934 Eq. (57)

I inspected original pp. 719–721, 726, and 730–731 (source images include `ch43-source-pauliweisskopf1934-pdf12.png`, `pdf19.png`, `pdf21.png`, `pdf23.png`, and `pdf24.png`; the p. 730 high-resolution scan is also inspected). From p. 720 equation (27),

`p_k=√(E_k/2)(a†_k+b_k)`, `q_k=i(a_k−b†_k)/√(2E_k)`,

and adjoints, direct substitution into the bilinear preceding (57) gives

`p†_l q†_k − p_k q_l = −i/[2√(E_kE_l)] [(E_k+E_l)(a†_k a_l−b†_l b_k) +(E_l−E_k)(a†_k b†_l−a_l b_k)]`.

At `l=k`, the two species' reordering constants cancel and the result is `−i(N_a−N_b)`, consistent with the separately printed total-charge relation (31), after its stated factor of `i`. By contrast, the visible p. 730 Eq. (57) prints `1/2`, an `(E_k−E_l)` coefficient on number terms, and `(E_k+E_l)` on pair terms. At zero transfer this literal formula removes the number term while retaining pair operators. Eq. (52) on p. 726 has the energy sum on number terms and difference on pair terms; Eqs. (58) and p. 731's induced-density sum also use the energy difference. This is a strong apparent internal mismatch under the literal Fourier and mode conventions. No cause, correction history, or effect on the cross section is inferred.

The p. 730 Eq. (57) crop used for exact glyph verification is `book/research/math-ch43-luna-p730-equation-crop.png`.

### Pauli–Weisskopf Coulomb Fourier and vacuum-response powers

The source defines `Φ₀(q)=∫d³x Φ₀(x)e^{iq·x}` on p. 728 and uses `Φ₀(x)=Ze/r`; the high-resolution p. 729 scan visibly prints `4πZe/q⁴`. With an exponential regulator, direct radial integration gives `4πZe/(q²+ε²)→4πZe/q²` for `q≠0`. Since the source defines vector wave-number transfer, this is a literal transform mismatch under that definition. No cause or downstream correction is inferred.

The p. 731 momentum-space asymptotic line visibly puts `ξ²` in the denominator of its logarithmic coefficient. The energy-difference sum immediately preceding it, with `l=k+ξ`, has a large-momentum angular average proportional to `|ξ|²∫dk/k`; the next coordinate-space statement `ρ(x)=K ΔΦ₀` also has Fourier multiplier proportional to `−|ξ|²`. This establishes an apparent source-level power mismatch, but its complete charge/volume/unit prefactor conversion remains separate.

The direct Abel-regulated transform and independent source-literal checks are in `math-ch43-luna-check.py` / `math-ch43-luna-results.json`. The high-resolution p. 731 audit crop is `math-ch43-luna-p731-uv-crop.png`.

### Baier–Fadin–Khoze 1966 cross-source comparison

The official indexed JETP text at `https://jetp.ras.ru/cgi-bin/dn/e_023_01_0104.pdf` gives, on printed p. 107, Eqs. (2.22)–(2.23), fermion bracket `28/9 log(2x₁/(mμ))−218/27` and scalar bracket `4/9 log(2x₁/(mμ))−26/27`. The 1966 scalar bracket is exactly one quarter of Pauli–Weisskopf's printed 1934 scalar bracket, while the displayed fermion coefficients coincide. The 1966 authors state the target-rest result agrees with Coulomb-field pair creation. Their text identifies `μ` as pair mass and `m` as target mass, so `x₁=mω` in the target rest frame reduces the log to `log(2ω/μ)`. The prefactor `α r₀²` is not defined in the accessible article body and is not yet normalized against the 1934 Gaussian conventions. Only indexed page-delimited text was inspected, not page images; the author discloses this limit.

My own small-transfer calculation independently checks the formal scalar `4/9` leading-log coefficient within the chapter's stated fixed-energy-fraction model. It does not prove endpoint/matching uniformity or the full cross section. The finite constant and historical cause remain unverified.

## Proofs independently checked so far

The following derivations check out as written within their declared hypotheses or limits:

- Lemma 43.3's Schwinger representation and positive spacelike kernel.
- Lemmas 43.4–43.5: normalized symmetric-spin basis, irreducibility/commutant, positive covariant shell matrix and positive boost branch.
- Definition 43.6 / Lemma 43.7: explicit spectral regularity, temperedness and tube/spacelike bounds, including the exponential mass majorant.
- Theorem 43.8: transpose in the locality relation, spacelike component sign, positivity/strict spectral support, and cyclicity step to the trivial alternative.
- Proposition 43.9 massive Dirac chiral-block shell normalization and dense one-particle/Fock cyclicity argument.
- Proposition 43.10 STF recurrence, harmonicity, dimension `2f+1`, irreducible spin-f representation; rank-two constraints and spin-3/2 projector/Casimir.
- Proposition 43.13 single-mass and positive mass-superposition Fock models: spin-flip intertwiner, Wigner cocycle, domains, causal bracket and cyclicity.
- Finite periodic-box scalar energy/charge equations and pair-term cancellation under the stated finite cutoff.
- UV integral (43.41)–(43.42): `|q|²/(12π²)` logarithm coefficient and `O(Λ⁻¹)` tail.
- The two Dyson denominators in the Pauli–Weisskopf pair-production setup; scalar Born Ward identities, three-term angular bracket, phase-space coefficient, and the small-transfer transverse integrals. The latter remain a restricted approximation, not the full angular integration.
- Elementary positive-semidefinite quotient and two-/three-dimensional exchange configuration-space results.

For the Pauli 1936 current test, I visually checked the actual NUMDAM scans of printed pp. 145–149. Page 148 defines the three-current family with real (c_1,c_2,c_3) and notes reality for Hermiticity; p. 149 prints the same equal-time commutativity conditions as (43.43). Given those real coefficients, (c_1^2=c_2^2=-c_3^2) indeed forces all three to vanish. This verifies the stated source result and its algebraic consequence within that ansatz; it does not independently reproduce the full preceding operator expansion or generalize Pauli's conclusion beyond that ansatz.

These checks do not certify the whole chapter. All remaining propositions/solutions and current final artifacts still require review at the author's freeze.

## Current reviewer artifacts

- `book/code/math-ch43-luna-check.py` (rerun against the exact 40e316... raw HTML bytes)
- `book/research/math-ch43-luna-results.json` (records the same raw-byte digest)
- `book/research/math-ch43-luna-p730-equation-crop.png`
- `book/research/math-ch43-luna-p731-uv-crop.png`
- `book/research/math-ch43-luna-p730-bilinear-detail.png`
- `book/research/math-ch43-luna-print-pNN.png` (selected pages from the older A4 PDF)

Static algebra and local-link checks have been refreshed against the 40e316... draft. Final browser and print review remain pending; browser access to the local file was explicitly refused, and the inspected PDF predates this HTML snapshot.

## Open review items

1. Fierz pp. 6 and 14–16 source context and the off-domain (r^4) test are now checked. The current chapter correctly limits the test to the unrestricted extension; do not promote it to a physical inconsistency or a claim that the original is a full unrestricted projector.
2. Check all numbered proofs, modern worked solutions, original-source normalizations, and author additions against exact source pages; in particular the complete four-path pair-production amplitudes and full angular derivation are not yet reconstructed.
3. Finish Pauli–Weisskopf p. 731 charge, Fourier, volume and Gaussian-unit normalization crosswalk, retaining the printed Eq. (57), q⁴ and ξ-power findings as source candidates only.
4. Review the figure generators/data and inspect final SVG/PNG and final print pages; verify all 1440/390 browser behavior, MathJax, solutions-state restoration, local links/fragments and print output on the frozen artifact.
5. Re-run/update reviewer-prefixed independent scripts and artifact hashes only after the text is stable, then issue a bounded verdict against the exact final HTML hash.

## Supplementary checkpoint — fixed-x small-transfer normalization

The author paused substantive edits for this review. The exact chapter bytes checked for this checkpoint were SHA-256 `40e316be80395e84744a1d42c3a130cdea538cc6535fa3d8228a87b9dd60a22e` (9 December 2026). This remains an author draft, not a freeze; this note does not accept the chapter.

I independently reconstructed the coefficient in §43.18, Proposition 43.15d and its following small-transfer comparison. Equation (43.15c) has already integrated the common azimuth. Converting its angular variables to full `d²a d²b` therefore contributes `1/(2π E_p² E_r²)`. With `dE_p=ω dx`, `|p||r|≈E_p E_r`, and `B≈4E_p²E_r²|F(a)+F(b)|²`, the cross-section prefactor becomes

`q_e^4 Q_s^2 x(1-x) / [2π(2π)^4]`.

Using the displayed exact integrals, `∫d²a |J(a)q|^2=2π|q|^2/(3m^2)` and the leading transfer integral `2π log(ω/m)`, this gives `q_e^4 Q_s^2 x(1-x)/(24π^3m^2) log(ω/m)`. Under the chapter's rationalized substitutions `q_e^2=4πα`, `Q_s=Zq_e`, it is `(8/3)Z^2α^3 x(1-x)m^-2 log(ω/m)`. Integrating the weight over `x∈[0,1]` gives the formal `(4/9)Z^2α^3m^-2 log(ω/m)` coefficient.

An independent SymPy run in `book/code/math-ch43-luna-check.py` now checks each rational prefactor and the `x` integral; the saved output is `book/research/math-ch43-luna-results.json` and records the current chapter SHA. I find no algebraic normalization error inside the stated model. The derivation fixes `x` away from the endpoints and retains only the small-transfer logarithmic region. It does not prove uniform endpoint control, matching to the rest of the angular domain, or a finite constant; the chapter states these limitations. Consequently this check does not resolve the different coefficients printed in the 1934 and indexed 1966 formulas.

## Reader and artifact checks — current checkpoint

I independently parsed the chapter's local `href` and `src` references against the project tree and target HTML fragments. The reviewer script found 33 local links/assets and no missing files or fragments. It also re-ran the polynomial STF checks through rank 8, the Coulomb transform, the ultraviolet coefficient, and both exact spectrum integrations; all assertions pass. The raw HTML SHA recorded by the JSON matches the file byte hash above. This is a static filesystem and algebra check, not a browser render.

I independently calibrated the three figures without rewriting the author SVGs. Each SVG SHA-256 matches its data JSON. STF total/physical/trace component counts match the exact binomial formulas at all ranks 0–8. All 200 pair-ratio points match the displayed formulas, with the 1966 curve exactly one quarter of the 1934 array and limits (4/7) and (1/7). For the spacelike kernel, all 180 massless samples match (1/(4\pi^2r^2)); at 25 selected massive samples direct Schwinger quadrature agrees with the Bessel formula to maximum relative error (2.42\times10^{-51}). These checks plus visual inspection found no figure math or calibration error. Results and the current raw HTML hash are recorded in `math-ch43-luna-results.json`.

I inspected the existing PNG renders of the three figures. Their plotted values, labels, limits, and captions appear mutually consistent with their stated models; these images are inherited author artifacts, not regenerated or hash-bound by this review. The existing author development report `ch43-development-checks.json` records hash `40e316be...`, 43 tagged equations, 712 MathJax segments, 53 links, and zero math/page errors or overflow at 1440 and 390 px. That report is evidence of the author's check, not an independent live-browser run. The print PDF SHA-256 is `ecae3e47c01565629df29c92fa72dea1d041c851434351eca269579bcf687b91`; its modified time predates the current HTML, so I do not bind its pages to this snapshot or claim a current print review.

The saved PDF is 49 pages and the author's continuation log associates it with the earlier HTML hash `43a512e2a64a169492ee86b9e4b6a1de10e5d3a2cdee025a1240456433f211f6`, before later ledger links. I inspected selected rendered pages from that PDF, saved under `math-ch43-luna-print-pNN.png`. On its p. 29, “Problem 4 — particle and antiparticle signs” is stranded as the last line; its prompt starts on p. 30. This is a concrete print pagination issue for a subsequent build, not a finding about the current HTML's live rendering. The sampled equations, figures and text otherwise appear legible.

At 2026-12-09 18:58 UTC I attempted to open `workspace/book/chapters/ch43.html` in Chrome for independent layout/MathJax/solution-state inspection. The CUA browser tool refused with this exact message: “Browser Use rejected this action due to browser security policy. Reason: The browser URL policy blocks this action. You cannot control the requested page. Try a permitted alternate route that does not require this page. If you still cannot continue, tell the user in chat which step you reached and that you need them to take a look at that page. Browser use could not acquire authority to trigger network egress. The URL policy gate did not grant access. The requested URL protocol is not allowed. Allowed protocols: \"http:\", \"https:\". The agent must not attempt to achieve the same outcome via workaround, indirect execution, raw CDP or browser commands, alternate browser surfaces, or policy circumvention. Proceed only with a materially safer alternative that does not require this blocked browser action; if none exists, stop and request user input.” No alternate browser route was attempted. Independent live-browser rendering, current print output, and solution-state restoration therefore remain blocked/unverified. The chapter has no `<details>`/`<summary>` solution disclosures in this snapshot, so restoration is not applicable to the current static problem solutions.

## Bounded interim review — causal bracket and finite-box source oscillator construction

This additional scoped check applies to the exact raw chapter SHA-256 `40e316be80395e84744a1d42c3a130cdea538cc6535fa3d8228a87b9dd60a22e`. I re-read the §43.2–4 causal bracket passage with its Chapter 42 cross-references: the CAR contractions give the stated causal difference; applying the finite-order differential operator preserves support; the wrong-CCR alternative instead gives the positive-frequency sum. The spacelike nonzero claim is supported by the ordinary positive Schwinger integral in Lemma 43.3, including the massless derivative case. I found no error in this chain under its stated model and domains.

I also rechecked the finite periodic-box scalar field’s integrated energy and charge and the original Pauli–Weisskopf oscillator inversion in §43.13. The adjoint canonical relations yield `[a_k,a_l†]=[b_k,b_l†]=δ_kl`; the mixed terms cancel, the source charge is proportional to `Na−Nb`, and the negative-charge source label becomes physical momentum after the explicit `k→−k` relabeling. These equalities rely on the finite momentum set being closed under sign reversal, as stated. I found no error in the checked algebra.

The Fierz test-domain finding is unchanged: the original’s p. 6 Eq. (1.2) imposes trace-free physical fields before §4, so the `r^4` polynomial is an unrestricted-extension test, not a physical state. The fixed-x small-transfer and figure-calibration findings remain limited to their recorded scopes. This is a bounded interim result, not a chapter-wide pass. The author has been told the HTML hold is released for the queued historian correction; I will bind any subsequent delta review to the new exact raw hash. Still-open items include full four-path amplitudes, Pauli–Weisskopf source/unit/phase-space crosswalk and complete angular matching, remaining proofs and solutions, and live browser/MathJax/current print review. The explicit CUA local-file URL refusal remains in force; no workaround was attempted.

## Delta review — retrospective source correction and print CSS at SHA 10a07d51373d6d355511af8b5acafe2ea29b73cd89f0c9c1af3be4a4f51ad130

The author reported this as a historian correction plus a print-only heading rule. The exact prior HTML snapshot is not present in the workspace, so I could not produce a direct 40e316-to-10a07 byte diff; the change-scope statement is from the author continuation log. I inspected the current affected passages and re-ran the independent math/static-link script on the actual current HTML bytes. Its results JSON records this exact SHA; all recorded algebra, figure calibration, and 33 local-reference checks pass, with no broken references. This transfers the already-checked math findings only to the extent that prior math sections were unchanged as logged by the author; it is not an independent proof of bytewise sameness of every earlier section.

The new retrospective sentence accurately limits the claim to Weisskopf's own later account and expressly says the 1934/1966 formulas' domains have not thereby been matched. I checked the primary Russian scan linked from MathNet: the article is V. F. Weisskopf, UFN 138 (1982), no. 3, pp. 455–475; its opening note identifies the underlying text as June 1980. The relevant footnote begins at the bottom of printed p. 467, continues across the page break, and ends on printed p. 468; it states that Weisskopf's published, Pauli-unchecked results differed from the correct ones by a factor of four. Thus the chapter's pp. 467–468 and retrospective wording are supported. This verifies the bibliographic and factual correction; it does not identify which specific printed expression(s), normalization, or calculation scope the recollection means.

The added `@media print` selectors pair `.prop > strong` with its immediately following paragraph to avoid a page break between a problem heading and its prompt. This is a plausible CSS mitigation for the previously observed orphan heading. It is not a print pass: no browser or print generation was performed, the existing PDF predates this hash, and the explicit local-file CUA refusal still blocks live rendering. Mobile/screen behavior is outside this print-only rule and was not newly browser-tested.

This is a bounded delta result at the exact SHA above, not acceptance. Full angular matching, original scattering normalization, remaining solutions/proofs, and final print/browser gates remain open.

## Delta review — signed-metric oscillator and added source record at SHA e797be698d9fc5d847b83cf955d4b6700943acd9afe685e23c8c47e9d7dda218

The author reported a new source addition and one-mode signed-metric example. I checked the current source paragraphs and ran `math-ch43-luna-check.py` against the actual chapter bytes; `math-ch43-luna-results.json` records the SHA above. All earlier algebra and figure-calibration checks still pass, and the local-reference scan reports 33 checked references with no broken targets.

The oscillator example is algebraically correct on the standard bosonic ladder domain: with η=(-1)^N, ηb†η=-b†, so the η-adjoint satisfies [b,b♯]=-I. Its signed occupation norms alternate, (H=ωN) has eigenvalues ωn≥0 for ω>0, (H) is self-adjoint in the η form, and its evolution preserves that form. My reviewer script now checks the ladder commutator and signed norms for n=0…7 and verifies the finite diagonal identities (H^†η=ηH) and (U^†ηU=η). The manuscript expressly limits this to an illustration, not a local covariant field. No mathematical issue found.

I visually inspected the actual Pauli–Fierz German report pages 297–300 in `ch43-source-fierzpauli1939de-22.png` through `-25.png`, and the separate Brugg meeting record on p. 277 in `ch43-source-meeting1939-p277.png`. They support the authors and title, the report’s promise of a detailed Royal Society paper, its p. 298–299 spin-two auxiliary-field discussion, the massless/linearized-gravity comparison on p. 300, and the 6 May 1939 meeting date. The current prose keeps meeting, report issue, and English-paper receipt distinct and does not infer a nonlinear quantum-gravity result. I found no source overstatement in the checked sentences.

For Pauli 1950, the official OUP page-delimited PDF text was accessible. Its pp. 526–527 enumerate the three requirements and state that Feynman’s abnormal spin-1/2 Bose and spin-0 Fermi models preserve the first two while giving up positive metric, with negative probabilities. This supports the current paraphrase. The official PDF page-image screenshot was not available through the web viewer, so I did not claim raster inspection; the chapter accurately labels its consultation as indexed text. The added bibliography preserves that limitation.

The revised print CSS now targets the existing `.problem-intro` wrapper around Problem 4’s heading and prompt with `break-inside: avoid`; this is structurally aimed at the observed orphan heading. It remains an unverified print mitigation because no current PDF/render was generated. No archived prior HTML is available for a direct byte diff, so continuity of older proof sections is author-log reported. This delta result is bounded and is not chapter acceptance. Full pair-production matching, remaining proof/source items, and live browser/MathJax/current print gates remain open.

## One-hypothesis delta — signed-metric example at SHA 5df922e90797fe0fd8b328d06f414f3772991eb50f64086be45eaea5d4c515b7

The only author-reported change from the previous reviewed checkpoint makes the required hypothesis ω>0 explicit in the one-mode signed-metric example. This is the correct condition for (H=ωN) to have nonnegative spectrum. I inspected the affected sentence and reran the reviewer script; the current `math-ch43-luna-results.json` records the exact SHA above and all assertions still pass. Because there is no stored prior HTML copy, this is a content-scoped review based on the author's one-change log, not a bytewise diff. No broader acceptance is implied.

## Supplementary source check — four intermediate occupations on p. 728

At the same current author hash `5df922e90797fe0fd8b328d06f414f3772991eb50f64086be45eaea5d4c515b7`, I visually inspected the original p. 728 scan `ch43-source-pauliweisskopf1934-pdf21.png`. Its Eq. (55) gives the second-order two-ordering expression, defines the vacuum/final/intermediate states, and lists exactly four intermediate occupation patterns. They match the source-label configurations transcribed in §43.18 (including the original negative-charge momentum labels). The printed Eq. (56) is the scalar three-term angular bracket discussed in the modern derivation. This confirms the chapter's source-level count and label transcription. It does not review all four source matrix elements, their phase conventions, or derive the original angular integration; the chapter explicitly leaves those calculations open.

## Bounded mathematical review — complete pair-production proof packet at SHA `77a5ce4acd0e9fb18e2f29df1b8fef44ec1c26438dc92ee41cbb4b88d69bbdbe`

I independently reviewed §§43.15a–d and the new oscillator, box-normalization, exact-angle, matched-asymptotic, and physical-endpoint calculations in §43.18 at the exact frozen HTML hash above. The frozen bytes match the author’s handoff hash. I did not open the chapter in a browser or generate a print file; live reader and print validation remain separate gates.

The four source oscillator paths are algebraically consistent with the source’s Eqs. (52)–(55), including its negative-charge mode label. Photon-first denominators reduce on shell to `E_l−E_j` and `E_k−E_i`; static-first denominators are negative intermediate energies, and removing those minus signs gives the displayed `C3` and `C4` terms. The pair-creation signs, particle/antiparticle scattering signs, and unit occupation factors then yield the two terms of the modern transverse numerator. I checked the exact path sum at 300 independently sampled on-shell momenta; the largest scaled discrepancy from the closed expression was `6.51e−18`. The author’s finite-mode checks also pass. The independent test is `book/code/math-ch43-luna-born-asymptotic.py`; outputs are in `book/research/math-ch43-luna-born-results.json`.

The one-photon box normalization is internally consistent: using `Aγ=√(2π/(ωV))`, the potential coefficient `Φ_s=Φ̃/V`, final-mode densities `Vd³p/(2π)³`, and flux `1/V` gives the Gaussian coefficient `e_G^4/(16π³)` for the stated angle/energy differential. The invariant phase-space expression in Proposition 43.15c converts to the same coefficient under `q_e=√(4π)e_G` and `A_0^HL=Φ_0^G/√(4π)`. The relative-azimuth to transverse-variable Jacobian carries the factor `1/(2π)`, producing Proposition 43.15c’s `/[4(2π)^5]` in Proposition 43.15d; multiplication by `|v|²=4E_p²E_r²|ρ_pF(a)+ρ_rF(b)|²` gives the forward-model prefactor stated in the following estimates.

The source-prefactor comparison remains conditional and explicitly unresolved. The literal p. 729 Eq. (56) coefficient is `e_G²/(8π³)` after the stated natural-unit conversion, while the independently box-normalized expression at the same physical external-potential Fourier transform is `e_G⁴/(16π³)`, a formal source-to-box ratio `2/e_G²`. I re-inspected the p. 729 scan `ch43-source-pauliweisskopf1934-pdf22.png` and p. 730 scan `ch43-source-pauliweisskopf1934-p730-hires.png`. The manuscript appropriately limits this to a comparison under explicit identifications of potential, photon flux, and polarization averaging. It does not infer an error cause, a correction, or an equivalence of historical conventions. The remaining source normalization question is material and stays open.

The exact all-angle representation and Jacobians check out. For `a=p⊥`, `b=r⊥`, the hemispheric measure satisfies `dΩ_p=d²a/(P|p_z|)`; factoring out the common azimuth gives `dcosθ_p dcosθ_r dφ = d²a d²b/(2πPR|p_z||r_z|)`. The energy-shell Coulomb transfer has squared magnitude `|a+b|²+d²`, with `d=ω−p_z−r_z>0` for `m>0`. I evaluated the exact directional integral
`∫dΩ_r |p+r−k|⁻⁴ = 4π/(|p−k|²−R²)² = π/[ω²(E_p−p_z)²]`
at 100 independently sampled kinematics; the largest relative numerical discrepancy was `1.1e−14`.

The asymptotic estimates close under the stated fixed-`m`, fixed-coupling Born-model limit. The matched transverse calculation has the trace moments `∫tr(JᵀJ)d²a=4π/(3m²)` and `∫tr(JᵀJ)log[(m²+|a|²)/m²]d²a=13π/(9m²)`. Its high-transfer convolution is finite after the difference is formed; the Feynman-parameter moments are `∫Xdx=1/6` and `∫Xlog(X)dx=−5/18`. Adding the low/high regions cancels `Λ` and gives `4π²/(3m²)[log(2ωX/m)−1/2]`. Multiplication by `8Z²α³X/(3m²)` and integration over `x` gives the stated `(4/9)log(2ω/m)−26/27`.

For matching to the exact integral, the growing-disk square-root error `κ=O(h^(3/2−2β))` and the three absolute error powers in its estimate tend to zero for `0<β<1/8`. The low-transfer regulator replacement, `L²` Taylor remainder, high-transfer regulator removal, and `a,b` tails in the central-matching estimate have the stated smallness. The equatorial complement’s angular estimate integrates as `O(1/(ω²η²)+L²/ω²)`. With the theorem’s final cutoffs `η=hL⁶`, `M=mL`, and `Λ=m/L²`, the recorded growing-disk errors are bounded by `C m⁻²(hL⁴+h²L⁷+h²L⁶)`; the regulator, Taylor, transverse-tail, and interior-correction terms also vanish. The exact full-angle endpoint bound uses `|v|²≤4E_p²E_r²/m²` and the exact angular integral above, giving `dσ/dx≤C E_p³E_r³/(m⁴ω⁴)`. Integration over the physical endpoint strips is `O(L²⁴/ω²)=o(1)`. The model endpoint strips are `O(η²[1+L])=o(1)`. I found no gap or incorrect exponent in this chain.

The independent script, the author’s `ch43-four-path-check.py`, `ch43-matched-integral-check.py`, and `ch43-matched-numerics.py` all execute successfully. The matched numerical examples converge toward the stated asymptotic, but are corroboration rather than proof. The bounded mathematical result for this packet is PASS within its displayed hypotheses and stated model. It does not resolve the literal Eq. (56) normalization comparison and does not constitute chapter-wide or browser/print acceptance.

## C43 exact-status-cell transfer — static only

The held predecessor `5aacde0c2c783c960e611a712426d420c6db983840d3d11d9b25eea80441c8b8` is preserved as `book/research/ch43-candidate-5aacde0c.html`. Successor `book/research/ch43-candidate-6c91d852.html` and live `book/chapters/ch43.html` both hash to `6c91d852b45718c23d0f3d7b6edcf668ffff51e8176879205144e78c2b739a15`. The author diff `ch43-6c91d852-successor.diff` and independent line comparison show one changed table cell only: “await independent review” is replaced with “have a bounded independent mathematical review,” while the literal printed prefactor and p. 729 transform remain unresolved. This accurately reflects the bounded §§43.15a–d/43.18 PASS recorded above at exact hash `77a5ce4a…`; it does not claim a historical normalization resolution or full chapter review. I did not render the C43 HTML or inspect a current print artifact.
