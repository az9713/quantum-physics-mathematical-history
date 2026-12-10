# Independent verification protocol

This specifies required future checks. It does not certify unwritten chapters.

## Roles and model separation

The initial independent mathematical reviewer is `gpt-6.1-sol`. The initial independent historical/source reviewer is `gpt-6.2-astra`. They receive separate assignments without inherited drafting conversation. These are explicitly different reviewer models. Do not invent an unavailable model identifier for the root authoring agent. For future sections, record the actual drafting and review model IDs and ensure the mathematical reviewer differs from the drafter; if the drafter's identity is unavailable, use both explicitly different reviewers.

The initial reviews cover standards and the historical roster, not chapter mathematics. Chapter review requires the actual frozen section, complete source passages, result statements, notation, figures, and computation outputs. Model agreement is not formal certification.

## Claim ledger

Every contribution and substantive claim has stable IDs and separate states for inventory, source access, draft, proof review, numerical checks, history review, visual review, and acceptance. Fields include exact statement; claim category; original publication/page/equation; notation translation; definitions and units; hypotheses/domain; dependencies; complete argument; known boundary; empirical inputs; influence evidence; figures/code; reviewer/model; findings; repair; recheck.

Categories: definition or postulate; exact conditional theorem; exact result within a model; controlled approximation; formal perturbative result; numerical result; measured result/inference; historical claim; open problem or heuristic. The exposition states status in natural language. Internal metadata must not overwhelm the scientific narrative.

## Mathematical acceptance

1. Give the exact claim, full hypotheses and definitions, and an explicit generality. Choose the version to be proved before drafting.
2. Map every dependency to a preceding complete proof or the explicit advanced mathematical/classical baseline. No quantum or relativistic prerequisite is silently assumed.
3. Supply every required proof step, including auxiliary lemmas, algebra, integration, limiting processes, and the conditions justifying them. No required argument is left to an exercise or a citation.
4. Reconstruct the original paper's actual argument and label the modern repairs. Do not attribute later rigorous work to the original author or call a formal physical argument a theorem.
5. The verifier independently derives the result before comparing the draft, tests special cases and counterexamples, checks source conventions, and records precisely which parts were inspected.
6. Record located defects, proposed repairs, unresolved assumptions and disagreements. The author fixes them; substantive changes and affected dependents receive independent re-review.

An example proves an example, not a general theorem. A correct model calculation does not prove the model describes nature. Numerical tests and symbolic algebra support rather than replace the analytic argument.

## Required technical checks

- Algebra: matrix order, index contractions, signs, factors, traces, normalization, hermiticity and convention changes.
- Analysis: domains and self-adjointness, boundary conditions, existence/uniqueness where claimed, convergence, test-function spaces, distributional identities, and valid interchange of limits, sums, derivatives and integrals.
- Quantum and relativistic physics: state spaces, probability measures, representations, locality, spectrum conditions, covariance, causal structure, coordinate versus physical singularities, and gauge redundancy versus physical global symmetries.
- Field theory: regulated versus continuum theory, quantization constraints, gauge fixing, ghosts and physical states where needed, renormalization prescription/scheme, perturbative order, Ward or Slavnov–Taylor identities where used, anomalies, infrared limits, and nonperturbative claims.
- Approximations: expansion parameter, retained order, valid regime, error bounds where proved or explicitly qualified estimates where not. State thermodynamic, zero-source, continuum, infrared and ultraviolet limit ordering.
- Theorems such as spin–statistics, CPT and Goldstone: selected exact formulation and complete prerequisite proofs. A free-field mechanism or Hessian calculation alone cannot discharge a more general theorem claim.
- Open questions: give their precise status and established partial results. Do not relabel asymptotic freedom as a confinement proof or claim a complete nonperturbative construction from a perturbative series.

## Experimental and historical acceptance

For empirical contributions, derive apparatus response, measurement equations, inverse inference, uncertainty propagation, selection/background effects and control tests. Identify alternative explanations and what the data discriminate. Retain sourced observations as observations, not mathematical deductions.

For a relationship or influence claim, supply the exact assertion, dates, contemporaneous document or identified later testimony, source location, competing accounts, and warranted strength. Distinguish friendship, mentorship, coauthorship, correspondence, rivalry, parallel work and direct influence. Do not infer personal feelings from technical disagreements or infer influence from similar formulas.

Inspect original pages for mathematical and historical assertions. An abstract, search snippet, bibliography, or archive finding aid verifies only what it actually contains. Record source access and gaps. Verify quotations word for word. No invented dialogue or motives.

## Numerical and visual acceptance

Save executed code, actual output, inputs, units, constants and sources, precision, tolerances, random seed where needed, environment, convergence and analytic checks. A finite sample does not prove a universal relation; a CAS identity does not justify its unstated domains.

Every scientific figure has a scientific purpose, explicit mathematical/data definition, parameter set, domain, unit system, coordinates or projection, approximation, generation code or construction, independent scientific checks, caption, and textual reference. Inspect both the construction/data and rendered output. Record uncertainty or schematic distortion.

Specific checks include light-cone orientation and causal domains in spacetime drawings; normalization and Jacobians in probability plots; conservation rules, labels, perturbative order and symmetry factors when claimed in field diagrams; and typed sourced edges in historical networks. A polished illustration is not evidence. Generated decorative artwork cannot supply quantitative physics. First examples of new figure classes receive the review required by the applicable skill.

## Acceptance meaning

No unresolved material defect may be hidden by a global “verified” label. Passing review means no unresolved defect found within the recorded scope, not infallibility. Models may share training errors; two-model agreement is not independent proof. Formal verification may be claimed only for actually formalized propositions under their encoded assumptions. No external specialist is contacted without authorization.

The book is complete only after contribution coverage, sources, all required derivations, history, figures, computations, exercises/solutions, navigation, notation, and unresolved-review status have passed their respective checks.
