# C61 SU(2) cubic invariant: a closed local algebra component

**Terra research draft; independent review pending.** In C61's scalar-only SU(2) doublet model, this note proves a finite-dimensional invariant-tensor statement used in analyzing perturbative gauge anomalies. It does not classify local BRST cohomology, establish a Slavnov identity, compute an anomaly coefficient for arbitrary regularization, or settle global gauge anomalies.

## Claim and elementary proof

Let d_{abc} be a real or complex completely symmetric rank-three tensor on the real adjoint representation of SU(2), invariant under the connected adjoint action. Then d_{abc}=0.

Set p(x)=d_{abc}x^a x^b x^c for x∈R³. The SU(2) adjoint action is the ordinary rotation action of SO(3): with T_a=σ_a/2, U T_a U†=R_{ba}(U)T_b, and the one-parameter subgroups exp(i θ n·σ/2) generate rotations about every axis. Thus invariance of d implies p(Rx)=p(x). For each x≠0, choose a π rotation about any axis perpendicular to x; it sends x to −x. Consequently p(x)=p(−x). But p is homogeneous of odd degree three, so p(−x)=−p(x), hence p(x)=0 for every real x. The coefficients of a polynomial vanishing identically vanish; since d is symmetric, its coefficients are precisely d_{abc} up to the usual nonzero permutation multiplicities. Therefore d=0. This argument applies equally to complex coefficients by considering real and imaginary parts.

For any finite-dimensional representation R, the symmetrized trace d^R_{abc}=tr_R[T_a{T_b,T_c}] is symmetric and invariant: cyclicity of trace shows invariance under conjugation, and cyclicity makes the expression symmetric in all three labels. Hence d^R_{abc}=0. In the defining doublet explicitly {T_b,T_c}=δ_bc I/2 and tr T_a=0.

## Consequence and strict boundary

For a Lie-algebra-valued curvature F=F^a T_a, the F^a are 2-forms and hence commute under wedge product. Thus tr_R(F∧F∧F)=0: its coefficient is the symmetric trace just shown to vanish. This eliminates that particular cubic invariant polynomial, often appearing in the four-dimensional perturbative anomaly-descent analysis. It is a statement about a local polynomial and holds independently of whether a chiral fermion is present; C61 itself contains no fermions.

No converse is asserted: disappearance of this polynomial by itself does not prove that every ghost-number-one source-extended local BRST cocycle is trivial, that a particular regulator preserves the Slavnov identity, that QAP/locality hold, or that any global/topological anomaly is absent. The model-specific complete classification and all-orders induction remain open.
