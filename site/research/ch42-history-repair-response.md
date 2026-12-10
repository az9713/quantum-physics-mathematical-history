# C42 documentary repair: Jordan–Pauli sign and related source precision

Final repair hash: `c9b4675975ae602f83840837c0624548063f9416a84271dab70ed1c88a434549`. Substantive repair e0c45b17 passed both reviewers; final locator/symbol cleanup is separately checked.

Previous author hash: `ba13cf36a2e9c10eec57245c8a061f6191de2f8c9a5a7a994c50c68b9dc98dcb`. The old bounded mathematics pass does not by itself accept this documentary delta. Both reviewers were sent the actual new hash for substantive recheck.

## Located issue and complete correction

The historian correctly identified a false negative transcription in §42.22. Actual original JP p.163 (III) prints +ihc/(8π²), and p.164 (III′) agrees. Author actually viewed the enlarged controller images `book/reviews/history-review42-JP156.png`,157,162,163,164 supplied by the historian, in addition to the earlier chapter-owned source images.

The replacement gives the original mode `a cosθ+b sinθ`, phase θ=2π(q·x−|q|s), original p.157 `[a,b]=i_JP h`, and original p.162 bracket orientation EE′−E′E. Direct multiplication gives +i_JP h sin(θ′−θ). The sign is therefore consistent within the displayed original mode algebra; it was not to be silently corrected to our modern sign.

The normalization/event conversion remains Δ_JP(P′−P)=+4πΔ_modern(P−P′), h=2πℏ. Consequently the literal original kernel has +i_JPℏc times the derivative kernel, whereas our separately proved positive-energy Fock construction has −iℏc. The manuscript now explicitly states this difference under identical imaginary unit and phase conventions. With that identical i, the original coefficient `(a−ib)/sqrt(2h)` would have commutator−1.

An anti-linear dictionary i_JP→−i is offered only as an explicit MODERN comparison convention, not an assertion of an undocumented historical choice. After mapping the real cosine/sine algebra, re-extracting the modern positive-frequency coefficient gives the positive commutator and our negative kernel sign. The anti-linear image of the old analytic combination is separately identified as a+ib, avoiding confusion between conjugation and a new frequency split. No modern field theorem, equation1–64, problem, or figure was changed by this correction.

## Additional requested source precision

- Bose–Kar original p.102 closing suggestion χ=+1/σ is distinguished from χ=−1/σ obtained by retaining their earlier singular normalization in the κ→0 limit. Reversing the contour-functional normalization compensates the auxiliary sign. Neither is silently attributed as the other's literal print.
- HP1929 §3 begins p.17 and ends at the top of p.24; §4 begins midway down p.24.
- PW1934 p.714 explicitly cites Gordon1926 for the classical Lagrangian, energy–momentum tensor and current. That documented reference is now stated.
- Source ledger adds JP156–157 to actual image inspection; no new first-edition or full-corpus claim.

C44 was checkpointed before this authorized repair. C41 remains untouched at passed58eb3a03. Full browser/math-source checks, ledgers and handoff are refreshed against the repaired HTML; reviewers' verdicts remain their own separate records.
