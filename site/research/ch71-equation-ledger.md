# C71 equation ledger

Candidate SHA-256 is bound in `ch71-author-checks.json`; all display equations are typeset locally with MathJax.

| Equation | Content | Proof location / status | Conditions and limits |
|---|---|---|---|
| (71.1) | Euclidean bubble difference with common centered cutoff | §71.1 defines the finite subtraction; absolute convergence established using (71.2). | Four-dimensional Euclidean momentum, common rotational cutoff, m>0.
| (71.2) | Large-momentum difference is O(|k|^-5) | §71.1 combines fractions and bounds the radial tail. | Fixed p and positive m; controls UV tail only.
| (71.3) | Finite radial difference equals -ln(Δ/m²)/(16π²) | §71.1 explicitly adds/subtracts a radial term, bounds the translated-domain shell O(|p|/R), then evaluates the four-dimensional antiderivative. | Not an independent shift of either divergent integral; same cutoff and R→∞.
| (71.4) | Parameter-integral formula for I_sub | Follows by substituting Δ=m²+x(1-x)p² into (71.3). | One scalar bubble; not an all-orders renormalization theorem.
| (71.5) | One-family ΨL/ΨR field assignment | §71.2 definition. | Declared SU(4)C×SU(2)L×SU(2)R Lie-algebra model; includes νR.
| (71.6) | B-L and normalized T15 | §71.2 verifies tr(T15²)=1/2 and B-L=√(8/3)T15. | Fundamental generator convention tr(TaTb)=δab/2.
| (71.7) | Y and Q embeddings | §71.2 declares; §71.3 substitutes component eigenvalues to prove all charges. | One family and chosen generator normalization.
| (71.8) | 4→3_(1/3)⊕1_(-1) | §71.3 separates the first three basis vectors from the lepton direction. | Under SU(3)C×U(1)B-L.
| (71.9) | SU(4) adjoint decomposition | §71.3 obtains off-diagonal charges as b_i-b_4 and counts the traceless blocks. | Under SU(3)C×U(1)B-L.
| (71.10) | SU(4)^3 anomaly cancellation | §71.4 counts two fundamentals and two antifundamentals in all-left-handed convention. | Declared chiral content; SU(2) Witten check is prose, four doublets per factor.
| (71.11) | Selected χR VEV | §71.4 computes X=-1/2, T3R=+1/2 and Y=0 on the VEV. | Chosen scalar (4,1,2); not forced by group alone.
| (71.12) | One-doublet gauge-boson mass terms | §71.4 expands |DμH|² and identifies charged and neutral quadratic terms. | Tree level after the first breaking; chosen (1,2,2) scalar and one-doublet low-energy limit.
| (71.13) | Canonical massless hypercharge field | §71.5 matches both commuting generator couplings term by term. | Canonical orthogonal gauge kinetic terms.
| (71.14) | Hypercharge coupling matching | §71.5 imposes unit norm on the massless-field coefficient vector and substitutes gX=√(3/2)g4. | Tree-level matching at the breaking scale; thresholds/running omitted.
| (71.15) | Conditional sin²θW=3/8 | §71.5 substitutes the extra boundary condition gL=gR=g4. | Not a prediction of the product group without the coupling equality.

## Remaining proof and source obligations

The chapter proves its selected finite-dimensional algebra and one-loop scalar integral. It does not prove the all-graph/locality theorem in Salam’s 1951 paper, reconstruct inaccessible original proofs, or establish the physical validity of the chosen Pati–Salam model. Exact limitations are recorded in the source and result ledgers.
