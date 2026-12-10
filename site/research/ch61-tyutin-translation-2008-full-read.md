# Tyutin 1975 preprint: inspected 2008 English translation

## Exact edition and access boundary

The only complete text inspected here is I. V. Tyutin, “Gauge Invariance in Field Theory and Statistical Physics in Operator Formalism,” arXiv:0812.0580v2, posted 15 December 2008. Its title page identifies the underlying document as Lebedev Physical Institute Preprint No. 39 (1975). The local file is `book/research/ch61-originals/ch61-tyutin-1975-translation-2008.pdf` (SHA-256 `69dd13c6355c3e3a668d45547d815cfffb1d767d9e318197938eef977a72e524`), 22 pages. All 22 pages of this 2008 English edition were rendered at 90 dpi and visually inspected in `book/research/ch61-tyutin-pages/page-01.png` through `page-22.png`.

The Russian 1975 preprint itself was not located or inspected. This reading therefore supports claims about the 2008 English translation’s contents and its identification of the preprint, not direct claims from the original Russian page images. The translation is an operator-formalism paper; it is not a paper proving all-orders renormalizability. The searched BRS 1976 publisher record exposes its abstract and marks the full article for purchase; a direct open attempt returned an internal access error. No alternate copy was used after that gate.

## Results and exact locators in the inspected edition

1. **Scope and method (abstract; §§1–2, pp. 1–4).** The abstract says the paper derives Ward identities and gauge dependence of Green functions for non-Abelian gauge theories using Heisenberg equations of motion and canonical commutation relations, for theories with or without spontaneous symmetry breaking. Section 2 introduces a renormalizable gauge-invariant interaction of spinless and fermion fields with a general Yang–Mills field, linear gauge conditions (t^a=\kappa^{\mu\nu}\partial_\mu A^a_\nu+\kappa_i^a\phi_i), and an interacting fictitious scalar-fermion (Faddeev–Popov) field sector. It sets up canonical momenta, equal-time brackets, and Hamiltonian equations.

2. **Operator-derived Ward identity (§3, equations (3.1)–(3.18), pp. 5–6).** The argument starts from a time-ordered vacuum matrix element with a ghost–antighost pair, differentiates the time-ordered expression, uses equal-time canonical commutators and the ghost equations of motion, and obtains
   \[
   \alpha_{ab}t^b(x)+\int dy\,Q_R^b(y)D^{ba}(y,x)=0
   \]
   in the generating-functional notation (3.18). The immediately preceding form is (3.16); the paper identifies earlier Abelian work by Fradkin and non-Abelian work by Slavnov and Taylor. Its derivation is specifically the paper’s canonical operator route, not C61’s source-extended antifield/Slavnov proof.

3. **Gauge-parameter dependence (§4, equations (4.1)–(4.9), pp. 6–7).** Varying the gauge-fixing matrices/parameters and using the Ward identity yields (4.8), an insertion proportional to (Q_R^aD^{ab}\Lambda^b), with the infinitesimal gauge parameter specified in (4.9). The text concludes that, in particular, the *non-renormalized* Green functions of gauge-invariant operators are gauge-independent. This is a bare/non-renormalized operator-formalism statement; it is not an all-orders renormalization or counterterm-restoration theorem.

4. **Thermal/partition-function extension (§5, equations (5.1)–(5.40), pp. 8–11; appendices D–E, pp. 15–20).** The paper explains why the ordinary indefinite-metric trace does not satisfy the needed Ward identities for temperature Green functions. It constructs a modified statistical average for fictitious fermionic scalars and chooses their frequency/statistics factors so that the Ward identity and gauge invariance of the partition function hold. It shows the construction in free Bose, Fermi, and gauge-field examples. This thermal-statistics subject is distinct from C61’s perturbative renormalization claim.

5. **Technical appendices.** Appendix A (pp. 11–14) derives ghost-field canonical momenta/anticommutators; B (p.14) verifies a ghost-equation cancellation used in §3; C (pp.14–15) derives parameter-variation insertions; D (pp.15–18) works out the generalized temperature average; E (pp.18–20) gives free vector/scalar examples; F (pp.21–22) derives Ward identities with fictitious fields included.

## C61 use and limits

This source is a distinct 1975 operator-formalism contribution that treats non-Abelian as well as broken theories. It is historically useful alongside (not as a substitute for) the BRS 1974 Abelian preprint and the 1976 BRS paper. The inspected edition supports the operator derivation of a Ward identity and a gauge-parameter variation formula for non-renormalized Green functions. It does **not** prove the all-orders BPHZ non-Abelian theorem, the QAP, source-extended local cohomology/stability, anomaly cancellation, equivalence with C61’s B12 subtraction scheme, or C61’s all-orders Slavnov restoration. The original 1975 Russian pages remain uninspected.

## Page-image manifest

The 22 page-image SHA-256 values are in `book/research/ch61-tyutin-pages/manifest.json`. Page locators above refer to the page numbers printed in the 2008 translation (which run 1–22), not the original Russian preprint’s uninspected pagination.
