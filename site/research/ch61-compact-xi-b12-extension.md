# Compact positive-\(\xi\) graph reduction to B12

## Statement and boundary

This note develops a second, separate graphwise extension of the checked \(\xi=1\) reduction in `ch61-xi1-b12-reduction.md`. Fix a compact gauge interval
\[
K=[\xi_-,\xi_+],\qquad 0<\xi_-\le\xi_+<\infty,
\]
and a fixed connected one-particle-irreducible (1PI) graph of the same fully broken SU(2) model, with \(g,\lambda,v>0\), fixed finite-degree local polynomial interaction/source vertices (including dimension-five insertions if present), and external Euclidean momenta in a compact set. B12 permits arbitrary such polynomial vertices and assigns independent nonnegative auxiliary labels \(\Delta_v\); it does not require every canonical vertex deficit to be nonnegative. The proposed conclusion is a uniform-in-\(\xi\) integrable B12 majorant for each such connected 1PI graph after expanding each internal vector propagator into the two terms below and applying B12's stated forest operation term by term on the resulting split-line graphs. This is a graphwise convergence statement only: allowing a dimension-five insertion does not prove finite counterterm closure, QAP, or anomaly cancellation. No extension to disconnected or one-particle-reducible graphs is included here.

This is explicitly a **split-line graph prescription**. The algebraic propagator decomposition is exact, but the note does not claim that the resulting subtraction operation is identical to the unexpanded R\(\xi\) forest operation or to a conventional BPHZ prescription. It also proves no gauge-preserving regulator statement, QAP, loop Slavnov identity, anomaly result, cohomology/stability theorem, general-\(\xi\) equivalence theorem, or nonperturbative existence result. Those claims would require additional proofs.

The scalar-forest target is the frozen B12 companion `book/bridges/b12-forest-proof.html`, SHA-256 `cdeca89533685a833c6390754c8a4e9cd6f00c1af2a1e2c67b09e5ea1ff3acb6`; its convention is complete-independent-boundary, inside-first Taylor kernels at fixed original \(\alpha\), with a common linewise lower cutoff and its compatible forest. The B12 theorem's hypotheses and limitations are not reproved here.

## 1. Exact vector split and uniform positive masses

In Euclidean signature the R\(\xi\) vector propagator is
\[
D_{\mu\nu}^{E,ab}(q)=\delta^{ab}\left[
\frac{\delta_{\mu\nu}}{q^2+M^2}+
\frac{(\xi-1)q_\mu q_\nu}{(q^2+M^2)(q^2+\xi M^2)}
\right].
\]
The sign is fixed by the Wick-rotated convention: at \(\xi=0\) this becomes the transverse numerator \((\delta_{\mu\nu}-q_\mu q_\nu/q^2)/(q^2+M^2)\), and at \(\xi=1\) the second term vanishes. The two terms are represented graphically as follows:

1. An unsplit vector edge with denominator \((q^2+M^2)^{-1}\) and constant numerator \(\delta_{\mu\nu}\).
2. A two-edge chain with denominators \((q^2+M^2)^{-1}\) and \((q^2+\xi M^2)^{-1}\), joined by a bivalent local midpoint insertion \((\xi-1)q_\mu q_\nu\).

The new vertex has \(n=2\), momentum degree \(d=2\), and canonical deficit \(4-n-d=0\). Subdivision adds one internal edge and one vertex, so \(L=I-V+1\) is unchanged. In the superficial degree \(4L-2I+\sum d_v\), the new edge decreases the degree by two and the midpoint numerator increases it by two; hence the graph's degree is unchanged. The Lorentz indices are finite component labels, and \(q_\mu q_\nu\) is an ordinary polynomial numerator.

The other Euclidean denominators are
\[
D_\chi^{ab}(q)=\frac{\delta^{ab}}{q^2+\xi M^2},\qquad
D_{c\bar c}^{ab}(q)=\frac{\delta^{ab}}{q^2+\xi M^2},\qquad
D_h(q)=\frac1{q^2+m_h^2}.
\]
Thus every denominator mass is in \(\{M,\sqrt\xi M,m_h\}\), with uniform lower and upper bounds
\[
m_*:=\min(M,\sqrt{\xi_-}M,m_h)>0,
\qquad m^*:=\max(M,\sqrt{\xi_+}M,m_h)<\infty.
\]
The vector coefficient \(\xi-1\) is bounded on \(K\). These facts rule out massless denominators and singular coefficients throughout the interval, including at \(\xi=1\).

## 2. Local vertices and the auxiliary field

The source-free Yang–Mills and shifted-scalar vertices are the same local vertices listed in the \(\xi=1\) proof: \(W^3\) and \(W\phi\partial\phi\) have \((n,d)=(3,1)\); \(W^4\) and \(W^2\phi^2\) have \((4,0)\); \(WWh\) and scalar cubics have \((3,0)\) with dimensionful coefficients; quartic scalar vertices have \((4,0)\). The gauge condition \(F^a=\partial\cdot W^a+\xi M\chi^a\) remains linear, so eliminating its square adds no interaction vertices.

Direct variation of this \(F\) with \(\delta W_\mu^a=(D_\mu\alpha)^a\) and \(\delta\chi^a= M\alpha^a+(g/2)h\alpha^a+(g/2)\epsilon^{abc}\chi^b\alpha^c\) gives
\[
(\mathscr M_{\rm FP}c)^a=(\Box+\xi M^2)c^a
+g\epsilon^{abc}\partial_\mu(W^{b\mu}c^c)
+\frac{\xi gM}{2}h c^a+\frac{\xi gM}{2}\epsilon^{abc}\chi^b c^c,
\qquad \mathcal L_{\rm gh}=-\bar c^a(\mathscr M_{\rm FP}c)^a.
\]
The ghost derivative vertex has \((n,d)=(3,1)\); the two scalar-ghost vertices have \((3,0)\), with coefficients bounded on \(K\). The quadratic ghost, Goldstone and longitudinal vector denominators all have positive mass \(\sqrt\xi M\).

Before eliminating the Nakanishi–Lautrup field, the gauge-fixing part is \(b\cdot F+\xi b^2/2\). The following contact identities use C61's Minkowski time-ordered functional integral with weight \(e^{iS}\); Wick continuation to the Euclidean forest kernels changes the conventional factors of \(i\), but not the local contact support or the bounded \(1/\xi\) coefficient used in the convergence argument. Completing the square,
\[
b\cdot F+\frac\xi2b^2=\frac\xi2\left(b+\frac F\xi\right)^2-\frac{F^2}{2\xi}.
\]
For a b-free time-ordered insertion \(O\), functional integration by parts gives
\[
\langle T(b^a(x)+F^a(x)/\xi)O\rangle
=\frac i\xi\left\langle T\frac{\delta O}{\delta b^a(x)}\right\rangle.
\]
Consequently a single unmatched b gives \(-F/\xi\), and a pair contact is \(+i\delta^{ab}\delta^{(4)}(x-y)/\xi\). For \(m\) b insertions and b-free \(O_0\), induction over the first remaining insertion gives
\[
\left\langle T\prod_{r=1}^m b_r O_0\right\rangle
=\sum_{P} \left(\frac i\xi\right)^{|P|}
\left(\prod_{(r,s)\in P}\delta^{a_ra_s}\delta^{(4)}(x_r-x_s)\right)
\left(-\frac1\xi\right)^{m-2|P|}
\left\langle T\prod_{r\notin\operatorname{supp}P}F_r O_0\right\rangle,
\]
where \(P\) ranges over partial pairings. Each term is a finite sum of local polynomial insertions or local contacts; no b propagator remains. Since \(1/\xi\) is uniformly bounded by \(1/\xi_-\), the contact coefficients are uniform on \(K\). Derivatives of insertions differentiate the delta contacts and remain local.

## 3. Subdivision and the 1PI subgraph family

Fix one vector edge \(e\) replaced by the two-edge chain \(e_1-w-e_2\), where \(w\) is a new internal bivalent vertex carrying the polynomial midpoint factor. In a connected edge-subgraph \(H\), if exactly one of \(e_1,e_2\) is present, then \(w\) has degree one in \(H\); that edge is a bridge and cannot belong to a loop-bearing 1PI subgraph. Therefore every loop-bearing 1PI subgraph contains either both half-edges or neither.

When both occur, collapse \(w\) and the two half-edges to the original edge \(e\). This operation lowers the edge and vertex counts each by one, so preserves the cycle rank. An edge of the chain is a bridge in \(H\) exactly when the original edge is a bridge after collapse: any cycle traversing one half must traverse the other, and these cycles correspond one-to-one to cycles using \(e\). This also covers an original self-loop: after subdivision the loop is a pair of parallel edges from its endpoint to \(w\), and either both form a loop-bearing part or neither does. Parallel original edges and overlapping subgraphs obey the same argument edge by edge.

When neither half-edge occurs, the part is unchanged. Thus collapse/expansion gives a bijection on loop-bearing 1PI edge-parts, preserving inclusion and nesting. Two parts containing a split line share both half-edges; no 1PI part can overlap another in exactly one half. For B12's vertex-disjoint forest compatibility, a part containing the chain also contains its two original endpoints; the inserted vertex \(w\) cannot create a new vertex-disjoint pair, and a part avoiding the chain has no \(w\). Hence vertex-disjointness and the compatible forest relation are preserved as well. If a contraction contains both half-edges, it contracts \(w\) into the contracted part and removes the decoration; if it avoids them, the decorated chain remains. The image of each nested or vertex-disjoint forest is therefore a forest in the corresponding contracted graph.

The complete boundary of a part is also identified canonically. If the part contains both half-edges, the inserted vertex is internal and disappears on collapse, leaving the same external half-edges and momenta. If it contains neither, the two sides of the omitted chain are the same two endpoint ports of the original omitted edge (one port if the other endpoint is outside the part); their complete boundary labels are unchanged. Thus the independent boundary variables used for Taylor kernels are the same at each corresponding part. A Taylor jet is taken on those boundary variables before the outside line momenta are glued. In this split-line prescription it is not necessary to identify that jet with a Taylor operation performed after replacing the two denominators by a single unsplit rational propagator; no such prescription equivalence is asserted.

With multiple split vector edges, apply the argument one edge at a time. A part must contain both halves or neither for each midpoint, so the induced bijection preserves all nesting and vertex-disjointness relations. The finite index set of choices of longitudinal terms introduces only a finite sum of such split graphs.

## 4. Uniform B12 majorant

For a graph with \(I_W\) internal vector edges, expand its exact propagator product by choosing the constant term or the split longitudinal term on each edge. This gives at most \(2^{I_W}\) scalar-denominator graphs; a selected subset \(A\) of vector edges contributes the bounded coefficient \((\xi-1)^{|A|}\). The split vertex has \(n=2,d=2\) and canonical deficit zero, so each expanded graph lies in B12's local polynomial numerator class. Finite Lorentz, color, species and ghost contractions produce only finitely many scalar components and signs. Source insertions remain fixed nonpropagating marks as in the \(\xi=1\) reduction; source canonical weights are tracked separately from B12's auxiliary labels \(\Delta_v\). For a dimension-five local insertion, use its actual vertex polynomial degree in \(\omega(G)\); the forest theorem's Taylor degree is the adjusted degree it prescribes, and every quotient label remains subject to B12's proved nonnegative-label condition.

To make the estimate uniform, in every Schwinger factor replace the actual mass by the common lower bound \(m_*\):
\[
e^{-m_e^2\alpha_e}\le e^{-m_*^2\alpha_e}\qquad(m_e\ge m_*,\ \alpha_e\ge0).
\]
All coefficients from split vertices, ghost vertices, b contacts, and dimensionful couplings are bounded on \(K\) by the finite interval and the mass upper bound \(m^*\); external momenta lie in one compact set. The B12 fixed-\(\alpha\) sector estimates then use the same exponential bound, polynomial numerator degrees and compact boundary-momentum bounds for every \(\xi\in K\). For each of the finitely many expanded component graphs, its compatible B12 forest remainder and each fixed finite external derivative are dominated by the same integrable sector majorant, with a graph-dependent constant multiplied by the finite coefficient suprema. Summing the finitely many terms preserves an integrable majorant \(G(\alpha)\) independent of \(\xi\). The fixed-\(\alpha\) forest kernels do not depend on the cutoff; the common linewise indicator \(\mathbf1_{\{\alpha_e\ge\delta\ \forall e\}}\) is independent of \(\xi\) and tends pointwise to one. The uniform tail estimate \(\sup_{\xi\in K}|I_\delta(\xi)-I_0(\xi)|\le\int_{\min_e\alpha_e<\delta}G(\alpha)\,d\alpha\to0\) then proves cutoff removal uniformly on \(K\), with the same argument for every fixed external derivative.

The conclusion is only: **for each fixed connected 1PI graph, the explicitly defined split-line B12 forest sum is absolutely convergent after subtraction, uniformly for \(\xi\) in the stated compact positive interval, together with every fixed finite number of external-momentum derivatives.** The regulator is imposed on the two split denominators independently; it is not literally the regulator of one unsplit vector line. The proof therefore does not show that ordinary R\(\xi\) BPHZ counterterms, their gauge identities, or another forest convention coincide with these split-line subtractions. No result for disconnected or one-particle-reducible graphs is claimed. That comparison, plus QAP and anomaly/cohomology/stability work, remains a separate obligation.

## Review status

This is an author derivation candidate only. It awaits independent checks of the Euclidean sign, subgraph/boundary/quotient map, B12 uniform-majorant dependence, and general-\(\xi\) b-contact factors. It must not be integrated into C61 HTML or described as a completed general-\(\xi\) renormalizability theorem until those checks pass.
