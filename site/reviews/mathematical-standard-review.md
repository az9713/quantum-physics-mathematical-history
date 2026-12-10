# Mathematical standard review — specification only

Date: 2026-12-08. Reviewer: independent gpt-6.1-sol mathematical-standard pass.

## Verdict

**Yes after specification revision; no manuscript correctness verdict is possible.** This review examines the original `book/spec/book-spec.md`, `book/spec/house-style.md`, and supplied `transcript.txt`. There are no drafted textbook chapters in the inspected book inventory. The index is a planning artifact, not a mathematical manuscript. No chapter, equation, numerical result, or scientific figure is certified by this report. The brief was assembled from those project files and the parent-provided latest requirements; no project `EDITOR_DOMAIN.md`, `EDITOR_PROMPT.md`, or equivalent domain brief was found by the scoped file search.

The expanded request is a coherent long-term scholarly project if completeness means a documented inventory of scientific contributions with full derivations of every claimed derived result. Unlimited length removes a publishing constraint; it does not make empirical discoveries into mathematical theorems or make open problems solvable. A finite deliverable requires an explicitly enumerated contribution ledger and documented completion criteria. “All contributions” without an inventory is not a testable acceptance condition.

This applies the [science-editor five-part standard]([local-home]/.agents/skills/science-editor/SKILL.md): precise statement, defined terms, proof of the mechanism, hypothesis limits, and a concrete connection. The user's stronger requirement adds a full proof at the generality actually claimed; a smallest-case demonstration alone does not discharge it.

## Blocking defects in the original specification

Locations below identify the snapshot inspected before the parent’s concurrent revision. They must not be treated as defects in a later revision without comparing that revision. Proposed replacements are review text only; this report does not edit the specification.

### High — the completeness boundary contradicts the revised brief

`book/spec/book-spec.md:52`: “This is not the complete collected scientific output of each person.” The following paragraph excludes broad fields. These choices may have been reasonable originally, but no longer implement the user's expanded instruction. The missing science-editor part is a precise, assessable scope statement.

Replacement:

> Build a bibliography-backed inventory of the scientific contributions of every scientist named in the full transcript, including work outside the interview’s quantum-to-Standard-Model sequence. Give each contribution a result or evidence record, original-source trail, prerequisite links, derivation or experimental reconstruction, subsequent use, and limits. Group shared results into common technical treatments while preserving individual attribution. Record unresolved inventory questions explicitly. Completion means that every inventory item has been treated and reviewed; it must not be inferred from a target chapter count. The full-transcript roster and contribution inventory are separate deliverables and must each be independently checked.

The additional scientists outside 5:13–8:00 must not disappear because the earlier 31-person count is retained. This review does not independently certify the revised roster or historical relationship claims.

### High — omitted proofs contradict the requested derivation depth

`book/spec/book-spec.md:60`: “Wick's theorem if the full proof would obscure the main thread; mathematically rigorous spin-statistics and CPT theorems.” The missing part is proof at the claimed generality. A textbook citation is a source trail, not a supplied proof.

Replacement:

> Apart from an explicitly declared background mathematical baseline, every theorem or derived result used in the exposition receives a complete proof or derivation in the text or a linked, preceding prerequisite treatment. State the exact version proved. Small examples precede general arguments but do not replace them. No necessary step is assigned to the reader, an unsolved exercise, an unavailable supplement, or a citation. Every exercise has a complete worked solution. If a general theorem is discussed before its full proof, label that discussion provisional, and do not count its treatment as complete until the proof and dependencies are delivered. Foundational postulates, empirical facts, formal calculations, and open problems are labeled by their actual status rather than called unproved deductions.

This policy requires a proof of Wick's theorem, the selected spin–statistics/CPT versions, and any specialized Fourier, distribution, spectral, geometric, or representation-theoretic machinery used beyond the declared baseline. It does not require proving ordinary arithmetic from set theory. The baseline must be written explicitly so that foundational bookkeeping cannot hide a missing physics prerequisite.

### Medium — obsolete length and audience assumptions distort planning

`book/spec/book-spec.md:64`: “about 36 substantial chapters” and “900–1,200 conventional textbook pages.” These estimates are superseded. The original reader assumption also understates the advanced mathematical background while failing to distinguish that background from unfamiliar quantum/relativistic concepts.

Replacement:

> Write for an advanced PhD-level reader in mathematics, engineering, or physics with strong classical-physics background and little quantum-mechanics or relativity background. Preserve mathematical depth while defining new physical concepts and building their specialized mathematical tools. There is no chapter or page cap. Architecture follows the verified result dependencies and contribution inventory. Do not claim a schedule or measured final length before those dependencies are mapped.

## Required proof and evidence contract

For every substantive scientific claim, attach an internal record with: unique ID; exact statement; category below; defined symbols and units; hypotheses and domain; prerequisite IDs; complete argument; original and modern sources; limiting or counterexample case; concrete calculation, experiment, or figure; and review state. Public prose should remain continuous exposition; this production ledger belongs in review metadata.

| Claim category | What must be supplied | What must not be claimed |
|---|---|---|
| Definition or foundational postulate | Exact content, motivation, independent assumptions, operational meaning, consistency checks and empirical role | That notation or a classical analogy proves a postulate |
| Exact conditional theorem | Quantifiers, spaces, domains, hypotheses, full proof, prerequisite proofs, and a case showing why assumptions matter | Unstated generality beyond the theorem proved |
| Exact result inside a model | Model assumptions and a complete deduction; distinguish exact model solution from accuracy for nature | That an exact hydrogenic/model formula includes omitted physical effects |
| Controlled approximation | Expansion parameter, retained order, regime, error bound where available, otherwise an honest error estimate and its basis | A rigorous remainder bound when only power counting is known |
| Formal or perturbative derivation | Regulator, prescription, coefficient-by-coefficient steps, perturbative order, scheme, cancellation checks, and known limitations | That a formal series is convergent or constructs a nonperturbative theory |
| Numerical result | Executed source, inputs, runtime, units, seed where relevant, resolution/convergence study, uncertainty and independent checks | That finite samples prove an identity or continuum limit |
| Measured result | Apparatus/model, calibration, raw or published data, uncertainties, competing explanations, controls, and inference chain | A mathematical proof that the measured particle or effect exists in nature |
| Historical relationship | Dated correspondence, records or reliable scholarship; distinction between direct documentation and inference | Friendship, rivalry, influence, or motive inferred from intellectual proximity alone |
| Open problem or heuristic | Precise unsolved target or heuristic inference, evidence, and scope of established partial results | A manufactured proof or promotion of plausibility to theorem |

“At least original-paper level” is a depth floor for physical reasoning, not a uniform modern mathematical standard. Original papers may use formal manipulations, restricted examples, or physical assumptions. Reconstruct their actual reasoning, label later notation and repairs, and add the mathematical qualifications needed today. Do not attribute a later rigorous completion to the original scientist. A modern theorem proof and a historically faithful derivation can coexist as explicitly different treatments.

The logical chain must terminate in declared postulates, definitions, the stated mathematical baseline, or measured inputs. For example, a Hilbert-space/Born-probability framework cannot be presented as an unconditional deduction from classical mechanics. Conditional reconstructions of quantum postulates must list their additional axioms and may not be relabeled a unique proof of the foundations of nature.

## Domain, regularization, and limit requirements

1. **Operators:** specify the Hilbert space, common dense domain, boundary conditions and any self-adjoint extension. Distinguish symmetric from self-adjoint operators. Verify that a commutator/product is defined on the claimed domain and that an asserted evolution preserves the relevant domain when required. State the version of a spectral or self-adjointness theorem actually used.
2. **Canonical relations:** demonstrate the finite-dimensional obstruction, `tr([X,P]) = 0` versus `tr(iℏI) = iℏn`. A truncated numerical oscillator has boundary defects and cannot establish an exact canonical commutator. State whether a relation is a domain identity or an exponentiated Weyl relation, and justify any passage between them.
3. **Distributions:** introduce test functions, smearing, delta normalization, Fourier conventions, and weak/distributional meaning. Products at coincident field points require a definition or renormalization; a delta symbol is not an ordinary function evaluated at zero.
4. **Limits:** justify exchanges of sums, integrals, derivatives, expectation values and limits, or mark the step formal. State the order of thermodynamic/infinite-volume, source-removal, ultraviolet, infrared and continuum limits. A theorem in finite volume or at nonzero lattice spacing is not automatically a theorem in the limit.
5. **Quantization and renormalization:** distinguish a classical action, a regulated model, perturbatively renormalized quantities, and a constructed quantum theory. State gauge fixing, constraints, ghosts where used, physical-state conditions, counterterms, renormalization conditions and scheme. Verify the relevant Ward/Slavnov–Taylor identities and anomaly assumptions rather than assuming every classical symmetry survives quantization.
6. **Relativity and geometry:** fix signature, orientation, curvature and Fourier conventions globally. Show coordinate domains, regularity, boundary data and singularity tests. Coordinate singularities and invariant curvature singularities must be distinguished by calculation, not by a drawing.

## Sensitive theorem and mechanism contracts

### Spin–statistics

Choose a precise theorem in a stated spacetime dimension and axiom system. List covariance, locality or the exact substitute used, positive state-space metric, spectrum condition and field regularity/domain assumptions as required by that version. Prove the necessary representation and analytic/distributional lemmas. Work free scalar and Dirac cases explicitly, including the failed alternative quantization, then prove the actual general claim separately. Do not derive exchange statistics from a picture of a 360-degree rotation alone. Treat lower-dimensional braid statistics and unphysical gauge-fixing ghosts as hypothesis/scope issues, not contradictions.

Tong's inspected Dirac-field notes explicitly title the relevant example “A Glimpse at the Spin-Statistics Theorem”; that is an appropriate mechanism example, not a substitute for the general theorem demanded here. [Tong, QFT §5.1–5.2](https://davidtong.org/pdfs/teaching/quantum-field-theory/qft5.pdf).

### CPT

Choose a precise conditional theorem rather than the slogan “all relativistic theories have CPT.” Specify the Lorentz-covariant field setting, locality/weak local commutativity condition, positive-energy spectrum, vacuum properties and distributional assumptions of the selected version. If using the Wightman/Jost route, supply the required analytic continuation and reconstruction/operator steps; if proving only a specified local Lagrangian class, state that scope. Distinguish an antiunitary combined symmetry from separate C, P and T symmetries. A check on one Lagrangian is a worked case, not a theorem about every interacting theory. [Roberts, *Notes on the CPT theorem*, §§4–5](https://personal.lse.ac.uk/robert49/teaching/partiii/2020-2021/pdf/cpt.pdf) was inspected for this distinction; it is contextual reading, not an independently verified complete proof for the future manuscript.

### Goldstone

Separate the finite-dimensional potential/Hessian argument from a quantum-field theorem. The latter needs an explicit conserved current for an exact continuous global internal symmetry, a nonzero local order-parameter variation, locality, vacuum/spectral assumptions and a controlled infinite-volume current limit for the chosen version. Define regulated charges or their action on local fields instead of casually assuming that an infinite-volume broken charge is a well-defined operator annihilating or acting on the vacuum. Derive the spectral or Ward-identity step and what it actually proves about massless spectral support and particle interpretation. Show why nonrelativistic counting, explicit breaking, lower dimensions and gauge redundancy need distinct arguments. Osborn's inspected §§1.3 and 2 show the spectral mechanism and explain the dependence on Lorentz covariance and positive norm. [Osborn, *The Standard Model*, printed pp. 27–29](https://www.damtp.cam.ac.uk/user/ho10/SM.pdf).

### Gauge symmetry and the Higgs mechanism

Distinguish gauge redundancy, physical global symmetries and boundary/asymptotic transformations. Derive the constraint, physical degree-of-freedom count, mass matrix, surviving scalar mode and an appropriate physical observable. A gauge-fixed scalar expectation value is not a gauge-invariant order parameter by itself. Do not teach that a redundant local description physically breaks in the same sense as a global symmetry. Elitzur's published abstract states the no-breaking conclusion without gauge fixing and explicitly identifies its Abelian lattice demonstration; only the abstract was inspected here, so no full-proof certification is claimed. [Elitzur, 1975](https://journals.aps.org/prd/abstract/10.1103/PhysRevD.12.3978). A full manuscript proof requires full-text source inspection and its exact mathematical assumptions.

### Asymptotic freedom, confinement, and mass gap

Derive the chosen one-loop beta coefficient with group normalization, matter content, regulator, counterterms and coupling convention; solve the running equation and identify its perturbative range. Do not extrapolate that calculation into a confinement proof. Define confinement criteria and distinguish pure Yang–Mills from QCD with dynamical quarks, where string breaking changes the interpretation of a static-potential picture. Separate lattice measurements and controlled special-regime results from a continuum theorem. Clay's current official page still lists the Yang–Mills mass-gap problem as unsolved; the official problem statement asks for both existence and a positive gap and lists confinement as an additional extension. [Clay status](https://www.claymath.org/millennium/yang-mills-the-maths-gap/); [Jaffe–Witten, printed pp. 6–7](https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf).

## Source and visual acceptance contracts

**Sources:** every derivation has an original-paper source where available and a reliable modern treatment for cross-checking. Read the cited pages, inspect equation signs, conventions and errata, and record version/edition, stable identifier, page, equation/theorem locator and access status. Abstracts verify only abstract-level claims. Translations, editorial commentary and original wording must be distinguishable. A source ledger records disagreements and unresolved access; it does not hide them behind a bibliography. History and technical correctness are separate review tracks.

**Visuals:** each scientific figure has a claim it supports, a mathematical/data source, explicit coordinates/units/conventions, generating source or construction specification, regime, and an independent verification record. Quantitative plots must reproduce the stated functions/data with convergence and uncertainty checks. Diagrams must preserve relevant geometry, causal orientation, conservation rules, labels and topology. A curved rubber-sheet analogy does not establish four-dimensional Lorentzian curvature; a Bloch-sphere arrow is not literal spatial spin; a gauge orbit picture must not be presented as distinct physical vacua without qualification. Schematic distortions and omitted dimensions must be captioned. Verify both the underlying numbers/geometry and the rendered output, including clipping, labels, MathJax and mobile/print behavior. A visually polished image is not evidence of mathematical accuracy.

## Independent review contract and limits

The authoring model produces a frozen, identified section, result ledger and source bundle. A different model first attempts an independent derivation from the stated problem and assumptions, then compares line by line, checks dependencies, searches for counterexamples and tests alternate conventions. It reviews the full actual manuscript rather than its summary. Symbolic algebra, independent numerical implementations and source comparison supplement reasoning. A visual review also inspects rendered figures.

Every finding records severity, exact file/result/line, reproduction, correction and verification status. Revisions trigger targeted re-review of the changed result and its dependents. Unresolved disagreements remain visible. Passing means “no unresolved defect found within the recorded scope,” not “absolutely correct.” Cross-model diversity can reduce shared blind spots, but models may share training data, source errors and reasoning failures; agreement is not probabilistically independent confirmation. CAS verifies encoded algebra, numerical tests sample cases, and formal proof assistants verify formalized propositions under encoded assumptions. None alone certifies correct physical modeling or empirical truth. Important technical claims still benefit from qualified human specialist review; no external contact is authorized by this contract.

The present independent pass verifies standards and identifies feasibility boundaries. It cannot serve as the requested independent verification of chapters that have not been written.

## Structural notes and what already works

Build the contribution inventory first, then a result-and-proof dependency graph, then the exposition. Keep historical chronology linked to that graph without forcing mathematical prerequisites into chronological order. Prove shared machinery once and link exactly to it; do not duplicate it for each scientist. Give exercises complete solutions, but keep every argument required by subsequent exposition in the main text or a preceding linked proof.

The original house style already distinguishes definitions, assumptions, measured results and derivations; requires local symbol definitions, dimensions and limiting cases; and rejects finite-matrix canonical-commutator claims. The original spec correctly separates general relativity from flat-spacetime QFT prerequisites and refuses to manufacture confinement or universal Born-rule proofs. Retain those commitments while removing the superseded coverage and proof exceptions.

## Recheck — 2026-12-08, after specification revision

**Verdict: the revised specification resolves the original blocking mismatches.** This recheck directly read the revised `book/spec/book-spec.md`, `book/spec/house-style.md`, `book/spec/verification-protocol.md`, `book/BOOK-STATE.yaml`, and all candidate titles and status fields in `book/research/contribution-inventory.json`. It remains a standards/planning review, not a chapter proof audit or a primary-paper audit of 197 candidates.

| Original finding | Revised evidence | Recheck status |
|---|---|---|
| Coverage excluded broad scientific contributions and subjects outside the central passage | Specification lines 7–8 and 21–25 require full-transcript coverage, corpus reconciliation, broad scientific dossiers, and honest treatment of rejected/open proposals | Resolved at specification level; corpus audit remains future work |
| Wick, spin–statistics, CPT and other specialized proofs could be omitted | Specification lines 10 and 29–39, house-style proof rule, and verification protocol mathematical-acceptance items 1–6 require chosen theorem versions, full dependencies and steps, and prohibit citation/exercise outsourcing | Resolved at specification level; no such proofs are drafted or reviewed |
| Length and audience limits contradicted the new brief | Specification lines 12–13 explicitly state advanced PhD/classical background, quantum/relativity bridges and no length cap; state-file caps are null | Resolved |
| Prior gate wording could imply reapproval of requirements already supplied by the author | Specification lines 3 and 61 identify Gate A as author-defined, preserve subsequent planning gates, and forbid reasking the settled scope | Resolved |

The revised verification protocol correctly distinguishes mechanism examples from general proofs, formal perturbation from nonperturbative construction, source access from source certification, and mathematical review from empirical/history/visual acceptance. Its domain, regulator, limit-order, anomaly and special-theorem checks implement the central contracts above. The state file accurately reports corpus/exact-result planning, null current chapter/section, and empty drafted/completed chapter arrays. No serious new mathematical overclaim or contradiction was found in these revised files.

The 41-person roster is reported as independently checked by the historical reviewer; this recheck confirms the inventory's count and internal state, not a second independent historical certification. Model-separation assignments are recorded in the protocol. Future actual drafting/review identities and inspected content still need per-section records.

### Candidate inventory sanity check

Parsing the JSON returned 41 scientist entries and 197 candidate topics, with no duplicate scientist or topic IDs. All 197 topics have `status: research_seed`, `proof_status: not_drafted`, and `review_status: not_reviewed`. Their `original_publications`, `source_passages`, and `exact_results` arrays are empty. Those states agree with the file's explicit warning that it is neither a complete corpus nor an accepted technical plan. Empty arrays at this stage are accurately reported research debt, not evidence that the publications or results have been checked.

No obvious category error in the candidate titles requires blocking this research inventory. The following are instructions for converting seeds into exact records, not claims that the primary papers have been audited:

- Keep `halley-C06`, “Scientific communication and the publication of the Principia,” in the historical-facilitation/relationship track. It need not be a theorem, original scientific discovery, or separate mathematical proof obligation to deserve treatment.
- When expanding `bohr-C03` (complementarity), `schrodinger-C04` (entanglement and measurement), and `einstein-C08` (completeness/EPR/no-signaling), split mathematical propositions, physical postulates, empirical statements and interpretive claims. Do not turn every philosophical proposition into a purported theorem or conflate EPR's original reasoning with later no-signaling results.
- When expanding `kepler-C04` (sphere packing), separate the historical proposal from any proof supplied by later authors. A contribution record must not imply that the named proposer proved a subsequent theorem. The current neutral candidate title makes no such assertion.
- Keep the explicitly qualified rejected or unresolved programs, such as `bohr-C04`, `de_broglie-C04`, `einstein-C09` and `heisenberg-C06`, in the model/history/open-status categories warranted by their sources. Full reconstruction can expose a failure; it does not require rehabilitating the proposal as true.
- For `fermi-C08` and other computational or empirical seeds, distinguish observed numerical behavior, finite-system recurrence theorems under precise hypotheses, approximation mechanisms, and physical universality claims. The title alone establishes none of these.
- Generic “other contributions requiring corpus audit” entries are reminders to research, not substitutes for bibliographic reconciliation or evidence of exhaustive coverage. Shared topics under multiple scientists remain acceptable leads; later records need a shared result ID and exact individual attribution to prevent duplicate or inflated contribution counts.

The remaining work is substantive research and production: audit the corpora, inspect original and modern sources, write exact result statements and prerequisite proofs, construct and verify figures, draft the manuscript, and independently review the frozen content and repairs. The standards can now govern that work. They do not certify its future outcome.
