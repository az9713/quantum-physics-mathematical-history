# C62-S02 independent proof and source review

**Reviewer:** Luna, independent of Terra and root.  
**Target:** `book/chapters/ch62-s02.html`, exact SHA-256 `1361f5f650763f910417f51b3e392170d4d2438fbfd5828e6e9072437f071918`; the preserved `book/research/ch62-s02-author-freeze-1361f5f6.html` matches.  
**Disposition:** bounded PASS for the finite-dimensional invariant-trace lemma, Cartan weight trace, Dirac determinant normalization and Politzer p. 1347 coefficient crosswalk under the supplement's explicit SU(N), finite-dimensional unitary, massless vectorlike Dirac and inherited one-loop background-field assumptions. This is not a proof for every compact simple group, chiral matter, higher loops, or an all-purpose determinant theorem.

## Independent mathematical checks

### Invariant trace form

For a unitary finite-dimensional representation of the real compact Lie algebra, the trace form on the complexification is symmetric and invariant: cyclicity gives
\[
\operatorname{tr}([r(A),r(X)]r(Y)) + \operatorname{tr}(r(X)[r(A),r(Y)])=0.
\]
The fundamental trace pairing is nondegenerate on \(\mathfrak{sl}_N(\mathbb C)\): off-diagonal matrix units detect off-diagonal entries, and pairings with \(E_{ii}-E_{jj}\) detect diagonal differences. It therefore defines a unique linear S by \(B_R(X,Y)=B_F(SX,Y)\). Invariance and nondegeneracy imply \(S[A,X]=[A,SX]\).

Commutation with every traceless diagonal H preserves each root space \(\mathbb C E_{ij}\), because the weights \(h_i-h_j\) are distinct as functionals on the traceless diagonal subspace. Hence \(SE_{ij}=s_{ij}E_{ij}\). The two bracket evaluations of \([E_{ij},E_{jk}]=E_{ik}\) force \(s_{ij}=s_{jk}=s_{ik}\); the two evaluations of \([E_{ij},E_{ji}]=E_{ii}-E_{jj}\) equate opposite-root scalars and fix the diagonal direction. For N≥3 the triangle relations connect every root; for N=2 the one opposite-root pair and its diagonal bracket suffice. Thus S=sI, so \(B_R=sB_F\). In the normalized Hermitian basis this is \(\operatorname{tr}_R(t_R^at_R^b)=T(R)\delta^{ab}\), with \(T(R)=s/2\). Hermiticity makes \(\operatorname{tr}[(t_R^a)^2]\ge0\); it vanishes only if every generator vanishes. The block-diagonal direct-sum trace gives additivity. No irreducibility or highest-weight classification is silently used.

### Cartan weight sum

For \(H=H^at^a\), diagonalize the Hermitian \(H_R\). Including multiplicities and zero eigenvalues, its eigenvalues satisfy
\[
\sum_j\lambda_j^2=\operatorname{tr}_R(H_R^2)=T(R)\sum_a(H^a)^2.
\]
This is exactly the trace identity, so zero weights contribute zero and repeated weights are counted with their multiplicity. On the commuting constant background \(F_{12}=BH\), each eigencomponent sees charge \(g\lambda_j\); signed weights enter the even kernel through \(z_j^2\), and the zero-weight case is the continuous free limit. The dimensional check \([B]=2\), \([s]=-2\) makes \(sg\lambda_jB\) dimensionless.

### Dirac determinant normalization

The inherited heat trace per weight is \((4\pi s)^{-2}(z/\sinh z)4\cosh z\). Since \(z/\sinh z=1-z^2/6+O(z^4)\) and \(\cosh z=1+z^2/2+O(z^4)\), the coefficient is \(4+(4/3)z^2+O(z^4)\). Summing weights gives \(a_{4,R}=(4/3)g^2B^2\sum_j\lambda_j^2=(2/3)g^2T(R)F^2\). This is the unweighted four-component Dirac heat trace. The real parity-even Dirac determinant contributes \(-1/2\) times it, namely \(-g^2T(R)F^2/3\). With vector and complex-ghost contribution \(+11g^2C_AF^2/12\), the combined coefficient is \(A_4=(g^2F^2/4)[(11/3)C_A-(4/3)\sum_fT(R_f)]\). The determinant sign, spin multiplicity, and (F^2/4) conversion are consistent with C62's stated conventions.

Differentiating \(g_0=\mu^\epsilon g[1-\beta_0g^2/(32\pi^2\epsilon)+O(g^4)]\) at fixed bare coupling gives \(\beta=-\epsilon g-\beta_0g^3/(16\pi^2)+O(g^5)\); retaining the leading \(-\epsilon g\) when differentiating the pole is necessary. The SU(N) specializations and examples also check: (C_A=N), (T(F)=1/2), (T(\mathrm{adj})=N), (T(\mathrm{Sym}^2F)=(N+2)/2), and (T(\wedge^2F)=(N-2)/2). For SU(3), one symmetric-square Dirac field gives (\beta_0=23/3); one adjoint Dirac field gives 7. The integer bound in Problem 1 and the direct-sum bookkeeping in Problem 2 follow.

## Original Politzer crosswalk

I visually inspected the original Politzer PRL printed p. 1347 from `book/research/ch63-politzer1973-2.png` (image SHA-256 `2768a81a241570428b6fe094e5b5067908729cf6e08cb9e2f88d353718d6caa3`; source PDF `book/research/ch63-politzer1973.pdf`, SHA-256 `e4497a7d0301f905483d4f332764649e9de4fee6a5364391d8a69bb4a24062a6`). The printed page defines
\[
f_{acd}f_{bcd}=2c_1\delta_{ab},\qquad \operatorname{tr}(T^aT^b)=2c_2\delta_{ab},
\]
and gives \(\beta(g)=-[(22/3)c_1-(8/3)c_2](g/4\pi)^2g+O(g^5)\). For SU(N), (f_{acd}f_{bcd}=N\delta_{ab}), hence (c_1=N/2). For a fermion multiplet whose generators act on the direct sum of the stated Dirac representations, the normalized trace is \(\operatorname{tr}(T^aT^b)=\sum_fT(R_f)\delta_{ab}\), hence (c_2=\tfrac12\sum_fT(R_f)). Substitution gives
\[
\frac{22c_1-8c_2}{3}=\frac{11N}{3}-\frac43\sum_fT(R_f)=\beta_0,
\]
because \((g/4\pi)^2=g^2/(16\pi^2)\). The original page's (c_2) is defined through the fermion multiplet trace; the aggregation over multiple possibly distinct (R_f) uses the supplement's proved direct-sum additivity, not an assertion that Politzer separately listed those representations.

This crosswalk matches the printed p. 1347 normalization and does not claim that Politzer's individual gauge-dependent two-point and vertex integrals were rederived here. The supplement correctly limits its conclusion to the combined one-loop coefficient under the background-invariant prescription inherited from C62; it does not generalize the proof to all simple groups or chiral representations.

## Scope and remaining obligations

The proof inherits C62's one-loop heat-kernel coefficient and background-field renormalization relation; it does not independently re-prove all of C62. The constant commuting field is a UV extraction with the IR/stability qualifications in that chapter. Scalar matter, chiral/Weyl determinants, anomalies, thresholds, higher-loop terms, confinement, and nonperturbative existence remain outside scope. The original Gross–Wilczek and Politzer claims are source-reported through the page scopes recorded in the parent ledgers; this review's visual source check is specifically Politzer p. 1347. No source or proof defect found within this bounded target.

## Exact successor transfer: f2a034bc

**Successor target:** `book/chapters/ch62-s02.html` and preserved `book/research/ch62-s02-author-freeze-f2a034bc.html`, both SHA-256 `f2a034bc3c84eaa216a4b8799db5fdde5df62eaf685c4c3551889299ce7acb2a` (verified in this review).

The exact diff from the reviewed `1361f5f6` predecessor changes only (1) the pending-status eyebrow, (2) scroll-region accessibility attributes on the representation table, and (3) the bounded-scope footer text. It adds no proof, equation, citation, or historical-source claim. The prior bounded proof/source PASS therefore transfers to this successor, retaining every scope limit above. This is not a new reader/print review; the author’s reported 1440/390 and six-page print checks are not independently replicated here.
