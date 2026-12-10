# Plan and dependency review

Date: 2026-12-08  
Scope: `plan/chapters.json`, `research/contribution-inventory.json`, `BOOK-STATE.yaml`, governing book specification and verification protocol.  
Status: architecture review only; no future proof, historical attribution, or completeness claim is certified. The separate results and notation files were not present when inspected.

## Findings

### High — C25 normal-mode eigenvalues are squared frequencies

C25's result target says that frequencies are eigenvalues of the mass-weighted dynamical matrix. For `M q̈ + Kq = 0`, the eigenproblem is `M⁻¹/² K M⁻¹/² e = ω²e`; the eigenvalues are **squared angular frequencies**. Specify positive masses, a real symmetric force matrix, nonnegative eigenvalues for stability, and treatment of translational zero modes. Distinguish angular frequency from cycles per unit time. This is a definite correction required before drafting or promoting the result.

### High — Claimed prerequisite order is not yet a proof dependency map

The chapter graph has no missing chapter references or forward edges and is acyclic (every declared edge points to a lower-numbered chapter). That structural fact does not establish mathematical sufficiency. The governing spec requires explicit baseline and complete prerequisite proofs, but chapter-level references alone omit or leave unlocated essential machinery:

- C14's spectral theorem and unitary evolution need a defined functional-analysis baseline and, beyond it, proofs of the precise spectral theorem version and supporting measure/functional-calculus results.
- C23's reduced states and local operations need composite tensor-product spaces, partial trace, density-operator and quantum-operation definitions and their relevant lemmas; C14 mentions density operators but does not explicitly allocate these composite-system constructions.
- C33's infinite random-operator localization theorem needs a selected model, probability and ergodic/transfer-matrix or other theorem-specific machinery. C35's circle theorem and exact Ising magnetization likewise need explicit model-dependent prerequisites and proofs. A finite calculation is not automatically an infinite-volume theorem.
- C43/C45/C53 require exact axioms and their analytic, distributional, spectral and complex-continuation lemmas. C61/C62 need an actual gauge-fixed quantization, ghost and symmetry-identity route; C48 currently says only to identify gauge fixing and ghosts. C57 uses SU(3) representation theory; C70 needs explicitly allocated worldsheet, constraint and anomaly machinery.

Fix by declaring the advanced mathematical/classical baseline and adding proof-level bridge/appendix nodes, result IDs, and edges to their consumers. Select exact theorem versions before treating any substantial result as draft-ready. These are gaps in the current mapping, not claims that any of these theorems is false or unprovable.

### High — Seven required classical figures have no explicit prologue placement

The inventory contains seven `classical_prologue_brief` figures, but none is assigned to a chapter in this map. The spec requires all 41 names in a historical index, with brief classical background; an inventory alone is not a reader-facing prologue or index. Add one concise, sourced prologue or equivalent explicit index entries for Galileo, Kepler, Huygens, Hooke, Wren, Newton and Halley. Preserve their brief role; do not expand this into a second classical textbook.

### Medium — C65 overstates independence and contribution of EFT operators

The target says all symmetry-allowed operators contribute with independent coefficients. Operator expressions can be redundant under integration by parts, field redefinitions/equations of motion, algebraic identities, and other applicable relations; an allowed independent coefficient can also vanish in a particular matched theory. Specify an independent basis modulo the applicable redundancies, state the truncation and power counting, and say coefficients are generally independent unless additional structure relates them, with values fixed by matching or measurement.

### Medium — C35 circle theorem and magnetization require precise separate scopes

The current `selected ferromagnetic Ising class` is explicitly a placeholder, not a verified theorem. Before drafting, specify a precise finite graph/model, coupling and field restrictions, partition-function variable, treatment of zeros/degenerate cases, and limiting procedure for the circle theorem. Separately specify the lattice, dimension, boundary conditions, order of field and thermodynamic limits, and temperature regime for the magnetization result. Allocate the separate prerequisites for each. Do not present either broad label as a proved claim until the selected version and its proof are checked.

### Medium — Coverage by scientist is not coverage by contribution

Every one of the 31 quantum-core names and all three relativity-support names appear in at least one chapter's scientist metadata. The inventory is explicitly an unaudited research seed: it does not establish exhaustive quantum-relevant career coverage, nor do chapter titles or scientist tags. Link each audited contribution record to its original source, precise result/proof target, chapter placement or reasoned outside-scope disposition, and review status. Retain the architecture as expandable; do not convert 72 chapters into an implicit cap.

### Medium — Ambiguous prerequisite edges can misstate history

The plan correctly declares mathematical sequencing separate from historical chronology and says an edge is not an influence claim. Preserve that distinction in generated reader navigation: e.g., mathematical bridges between later reconstructions and earlier papers should be tagged as pedagogical dependencies, while documentary influence must have separate dated sources. Review C08/C09, C53–C56, and C62/C63 particularly carefully so pedagogical order does not imply historical invention or priority. This is a safeguard rather than a verified historical error.

### Low — Broad optional extensions need explicit relevance decisions

C69–C72 include relativistic geometry, strings, unification and Born–Infeld theory. Some may be justified by named scientists' quantum contributions, but the current targets alone do not establish how much is needed under the quantum-centered, supporting-relativity scope. After the source audit, record the quantum connection and contribution-specific rationale, classify genuinely unrelated material out of scope, and keep applicable proofs complete. No blanket removal is recommended.

## Checks and strengths

- Parsed 72 chapter entries and 289 sections; all declared chapter prerequisites refer to existing, earlier-numbered entries. This establishes acyclicity of the declared graph only.
- Cross-compared all 31 core and three support identifiers against chapter scientist tags; every one appears. All seven brief-classical names are absent from those tags.
- The plan already separates historical events from mathematical dependencies, repeatedly identifies exact theorem selection and original-source audits as future work, and clearly marks confinement and other open problems as open.
- C35 correctly separates Lee–Yang zeros from exact magnetization; the finding above asks for the missing hypotheses rather than treating the placeholder as a false theorem.
- No independent reconstruction of planned proofs, primary-source audit, quantitative corpus-completeness assessment, results-ledger validation, or notation audit was performed in this review. Scores would imply a precision the available evidence does not support.


## Recheck of revised architecture — 2026-12-08

Inspected version 2 of chapters.json, results.yaml, notation.md, architecture.md, outline.md and check_plan.py. The prior C25 and C65 corrections are present. C35 now selects a finite ferromagnetic Ising circle-theorem target separately from square-lattice spontaneous magnetization; its full hypotheses and proof remain to be completed. A named seven-person prologue and twelve bridge tracks now exist. The bridges identify the major previously missing domains but remain undrafted proof obligations; their titles are not proofs.

Two consistency issues remain:

1. **High for navigation and drafting coordination:** chapters.json still calls section 1.1 “Entropy interpolation” and lists five C01 sections, while outline.md assigns 1.1 to the documentary opening and 1.2 to interpolation and lists nine sections. The authoritative JSON, rendered plan, outline and manuscript anchors should describe the same section sequence before links or status tracking depend on them.
2. **Low, notation:** R01-ENTROPY and R01-TEMP use x=P/N (or U/ε), whereas notation.md reserves y for this ratio and x for ε/(k_BT). Choose one consistent convention or define local reuse explicitly.

The opening result IDs' declared dependencies resolve by direct inspection. The precise finite count, entropy limit, curvature interpolation, scaling argument, mode density and conditional model statuses are appropriately distinguished in the plan. On the material inspected, I found **no fatal mathematical prerequisite omission that blocks beginning the first historical section**, assuming the stated advanced classical/mathematical baseline and local definitions. Starting a draft does not certify it; the actual prose, experimental data, sources, illustrations and derivations still require the specified independent checks. The bridge tracks and later theorem formulations remain future proof-planning work, not a reason to claim them complete.

The provided validator checks chapter/bridge graph cycles, reference existence, core-name tags and opening-result reference existence, but does not establish proof sufficiency, cycles among opening result IDs, consistency between the five-section JSON and nine-section outline, or quantum-contribution completeness. This recheck did not independently execute the validator or audit all later technical targets.
