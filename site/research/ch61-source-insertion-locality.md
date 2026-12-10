# C61 fixed-cutoff locality for BRST-source insertions

## Scope

This is a C61-specific corollary of B12's fixed-cutoff complete-boundary Taylor-jet lemma. It shows how the external BRST sources `K_W`, `K_Phi`, `K_Phi†`, and `L` fit the local polynomial vertex class used by that lemma. It proves finite-cutoff locality of Taylor coefficients for graphs with finitely many such source marks, under the B12 momentum-routing and vertex-factorization hypotheses. It is not the Quantum Action Principle (QAP), does not show that a renormalized effective-action variation is local, and does not prove source-dependent counterterm closure or Slavnov restoration.

C61's extended action uses source-left products and no propagator for any source. A source is a fixed external polynomial coefficient at a local vertex. Its Fourier momentum is an external momentum injection and must be included in the complete boundary variables of every subgraph that contains the insertion. The Grassmann order of source and ghost factors is kept as in the C61 action; signs affect coefficients but not the polynomial/locality argument.

## Explicit source vertices

The two representative source vertices are

\[
V_K(x)=K_{W}^{a\mu}(x)\bigl(\partial_\mu c^a(x)+g\epsilon^{abc}W_\mu^b(x)c^c(x)\bigr),
\qquad
V_L(x)=-\frac g2L^a(x)\epsilon^{abc}c^b(x)c^c(x).
\tag{1}
\]

Their Fourier forms contain only polynomial momenta and the local conservation delta functions. For example, the derivative part of the K vertex is

\[
\int\!\frac{d^4p_Kd^4p_c}{(2\pi)^8}(2\pi)^4\delta^{(4)}(p_K+p_c)\,K_W^{a\mu}(p_K)\,i(p_c)_\mu c^a(p_c),
\]

with the analogous three-momentum delta function for the `K_W W c` term and the `L c c` term. The source fields carry no internal line and no source propagator. The other two source vertices, `K_Phi sPhi` and `K_Phi† sPhi†`, are also finite polynomials in the fields and have the same property. For a fixed finite collection of insertions, their full vertex numerators are therefore among B12's polynomial local vertex factors, with source momenta and indices included in the boundary data.

## Fixed-cutoff Taylor jet is local in the sources too

Fix one connected subgraph `gamma` with positive-mass Euclidean propagators, a linewise proper-time cutoff `alpha_e >= delta > 0`, and finitely many K/L marks. Let `p_gamma` be a complete independent set of its external half-edge momenta, including the momentum carried by each external source mark; impose total conservation once, and choose linear coordinates on that conservation subspace. The source fields themselves are not integrated or contracted. After all cycle variables and internal proper times of `gamma` are integrated, B12's Gaussian-times-polynomial domination gives a smooth kernel `K_{gamma,delta}(p_gamma)` in every component of this complete boundary vector.

For a nonnegative integer Taylor order r, its jet is

\[
t_{\gamma}^{r}K_{\gamma,\delta}(p_\gamma)
=\sum_{|a|\le r}\frac{p_\gamma^{a}}{a!}
\bigl(\partial_{p_\gamma}^{a}K_{\gamma,\delta}\bigr)(0).
\tag{2}
\]

At fixed delta, every coefficient is a finite number depending on the graph, masses, couplings, and source tensor labels, but on no remaining boundary momentum. Equation (2) is a polynomial in all external field and source momenta. Inverse Fourier transformation turns each momentum monomial into a finite derivative acting on the corresponding field/source factors at the common vertex. Hence it is a local polynomial insertion involving K/L as well as ordinary fields.

This use of a *complete* boundary is essential. If a source momentum is omitted from `p_gamma` and left as an unlisted spectator in the partially integrated kernel, (2) need not be a polynomial in that spectator and the locality conclusion does not follow. A source insertion wholly outside `gamma` remains an exterior factor and is not part of the subgraph's counterterm coefficient.

## Gluing into a quotient and the chain rule

After replacing `gamma` by its Taylor polynomial, its formal boundary momenta are identified with linear combinations of quotient line momenta, external field momenta, and source momenta by momentum conservation. If `p_gamma=A k_out+B p_ext+C p_src`, substitution into a monomial gives a finite polynomial in quotient momenta and source momenta. Its Fourier transform is exactly the local differentiated vertex at the contracted point, with the source factors in their original Grassmann order. No nonlocal source kernel is introduced.

If an outer Taylor derivative acts after gluing, it acts on the substituted polynomial by the ordinary product and chain rules, including every source-momentum term in `A k_out+B p_ext+C p_src`. One must not freeze a child boundary momentum during the parent derivative. Conversely, the inner Taylor operation is first taken on its own formal complete-boundary slot; identifying shared exterior-line momenta earlier would change the subtraction operation.

For a nested/vertex-disjoint forest, apply this construction recursively. At fixed delta, each child jet is a finite local polynomial, and the quotient sees it as another polynomial vertex. B12's fixed-cutoff Fubini/routing argument then applies inductively, provided each source-bearing vertex factor is assigned once and the quotient does not duplicate it. A source attached at a contracted vertex belongs to exactly one local vertex; a source outside the child remains an exterior mark. All source momenta are included in the relevant complete-boundary coordinate systems. This gives the same inner-first forest locality statement as for ordinary fields, with source labels carried as polynomial coefficients.

## Precise limits

The coefficients in (2) can diverge as delta tends to zero; this note does not assert they have finite limits independently. B12's fixed-graph forest theorem supplies convergence and local Taylor subtraction only under its exact connected-1PI, massive Euclidean, complete-boundary, inside-first, fixed-original-alpha prescription, and its graphwise estimates do not prove equivalence to conventional BPHZ prescriptions. The result also does not prove that the QAP holds for the renormalized functional, that all possible local source breakings lie in this polynomial class, that the full ghost-number-zero/one cohomology is trivial in the required way, or that a counterterm restores the Slavnov identity. Those remain separate C61 obligations.

## Verification checklist

- `K_W sW` and `L sc` are explicit local polynomial vertices; sources have no propagator.
- Source momenta are included in the complete boundary conservation coordinates, not hidden as spectators.
- The Taylor jet is shown polynomial in all field and source momenta; inverse Fourier transformation gives local derivatives at one point.
- Quotient gluing substitutes a linear momentum map and retains the full chain rule for parent derivatives.
- The conclusion is finite-cutoff locality only; QAP and all-orders source-cohomology claims remain open.
