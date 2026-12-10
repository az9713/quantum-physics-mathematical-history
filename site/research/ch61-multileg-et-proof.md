# C61 multi-leg tree equivalence theorem: proof record

**Status: author derivation submitted for independent review.** This result is deliberately narrower than an all-orders equivalence theorem. It concerns connected tree amplitudes in the scalar-only, fully broken SU(2) model of `ch61.html`, in Feynman gauge ξ=1. It does not prove the BPHZ forest theorem, the quantum action principle, anomaly cancellation/restoration, local BRST cohomology, or a nonperturbative continuum limit.

## 1. Theorem and hypotheses

Let the gauge-fixed classical action be the chapter's action with the auxiliary field retained,

\[
S=S_{\rm inv}+s\Psi,\qquad
\Psi=\int d^4x\,\bar c^a\left(F^a+\frac12b^a\right),\qquad
F^a=\partial\cdot W^a+M\chi^a,
\]

where (s\bar c=b), (sb=0), the BRST transformations are (61.13), and (M=gv/2>0). Eliminate (b) only by its algebraic equation (b=-F). Take (m_h>0); all vector, Goldstone and ghost poles then have mass (M), and the radial pole has mass (m_h). Assume:

1. The classical gauge-fixed action is BRST invariant, the invariant measure has unit Jacobian at tree level, and local composite insertions are defined by separated-point limits plus local contact subtractions. Wave packets have sufficient falloff for the Noether current to have no spatial boundary flux.
2. The in/out free asymptotic fields exist with these masses and the standard indefinite-metric Fock space for the gauge/ghost quartet. The free BRST charge (Q_{\rm as}) is nilpotent and graded-self-adjoint in that metric.
3. The tree scattering operator is defined by connected, amputated LSZ limits at simple isolated one-particle poles. For the exact finite-energy identity, external and internal momentum channels are generic and nonexceptional: no internal tree channel is on a particle pole or coincides with an external one-particle pole. External physical states are BRST-closed representatives; tadpoles are subtracted so that the chosen vacuum is stationary.
4. For the high-energy estimate only, every external momentum has hard scale (Q\gg M,m_h), fixed nonexceptional angle, and every internal tree momentum (K) stays uniformly off its mass shell,
   \[
   |K^2-m_r^2|\ge c Q^2
   \]
for some (c>0), for each internal species (r). There are (N\ge4) total external legs. The additional states (X) are scalars or transversely polarized vectors with polarizations uniformly (O(1)); every additional longitudinal vector is included among (L_1,\ldots,L_n). This excludes resonances, soft/collinear subchannels and forward limits.

Then for any (n\) physical external longitudinal vectors (L_i), and any additional physical external states (X), the exact finite-energy tree identity is

\[
\mathcal M_{\rm tree}(L_1,\ldots,L_n;X)
=\mathcal M_{\rm tree}(Z_1,\ldots,Z_n;X),\qquad
Z_i=\chi_{{\rm ET},i}+v_i\cdot W_i,
\]

where (\epsilon_{L,i}=p_i/M+v_i), (p_i^2=M^2), (p_i\cdot\epsilon_{L,i}=0), and (v_i=\epsilon_{L,i}-p_i/M). The chapter convention is (\mathcal A_{\chi,\rm ET}=-i\mathcal A_\chi); external-state phases are fixed below. Expanding the right side gives the exact mixed-amplitude formula

\[
\mathcal M_{\rm tree}(L_1,\ldots,L_n;X)
=\sum_{S\subseteq\{1,\ldots,n\}}
\mathcal M_{\rm tree}\bigl((v_i\cdot W_i)_{i\in S},(\chi_{{\rm ET},j})_{j\notin S};X\bigr).
\tag{ET-multi}
\]

This is an identity among BRST representatives in ξ=1; it does **not** say that the all-longitudinal amplitude equals the pure-Goldstone amplitude exactly. Under the hard-kinematics hypothesis, the terms with (S\ne\varnothing) are (O((M/Q)^{|S|}Q^{4-N})); hence

\[
\mathcal M_{\rm tree}(L_1,\ldots,L_n;X)
=\mathcal M_{\rm tree}(\chi_{{\rm ET},1},\ldots,\chi_{{\rm ET},n};X)
+O\!\left(\frac{M}{Q}Q^{4-N}\right).
\tag{ET-hard}
\]

The error is absolute. No relative-error claim is made when the leading Goldstone amplitude vanishes.

## 2. Linear asymptotic BRST algebra and the exact one-particle state

At the vacuum, retain only terms linear in the fields in (61.13). The resulting asymptotic differential is

\[
s_0 W_\mu^a=\partial_\mu c^a,\quad
s_0\chi^a=M c^a,\quad
s_0\bar c^a=b^a,\quad
s_0b^a=0,\quad
s_0c^a=s_0h=0.
\]

At ξ=1 the free auxiliary equation is (b_0^a=-\partial\cdot W^a-M\chi^a). Fix the vector oscillator convention explicitly:
\[
W_\mu=a_\mu e^{-ipx}+a_\mu^\dagger e^{ipx},\qquad
[a_\mu,a_\nu^\dagger]=-\eta_{\mu\nu},\qquad
|W,p,\epsilon\rangle=-\epsilon^\mu a_\mu^\dagger|0\rangle,
\]
so \(\langle0|W_\mu(x)|W,p,\epsilon\rangle=\epsilon_\mu e^{-ipx}\). For a real scalar, \(\langle0|\chi(x)|\chi,p\rangle=e^{-ipx}\). For the p-mode, or after wave-packet smearing around p, taking the creation part of \(b_0=-\partial\cdot W-M\chi\) gives
\[
[b_0(0)|0\rangle]_p=(-ip^\mu a_\mu^\dagger-Ma_\chi^\dagger)|0\rangle
=iM|W,p,p/M\rangle-M|\chi,p\rangle.
\]
Normalize the free ghost and antighost one-particle overlaps by \(\langle0|c(x)|c,p\rangle=e^{-ipx}\) and \(\langle0|\bar c(x)|\bar c,p\rangle=e^{-ipx}\). Fix the BRST-charge phase by \(s_0\varphi=[Q_{\rm as},\varphi\}_{\rm gr}\), so \(Q_{\rm as}|\bar c,p\rangle=[b_0(0)|0\rangle]_p\); its normalized exact state is
\[
|b_p\rangle=\frac{Q_{\rm as}|\bar c,p\rangle}{iM}
=|W,p,p/M\rangle-|\chi_{{\rm ET}},p\rangle,\qquad
|\chi_{{\rm ET}},p\rangle=-i|\chi,p\rangle.
\]
The incoming ket phase is \(-i\), while the conjugate outgoing bra phase is \(+i\); taking the adjoint of the exact-state relation gives the outgoing relation directly. Equation (61.17) Fourier transforms its selected insertion with \(e^{-ikx}\), so \(k\) flows into that insertion and \(\mathcal A_{\chi,\rm ET}=-i\mathcal A_\chi\) is the incoming-leg convention. The relative sign in (1) follows from this oscillator computation, \(b=-F\), and the propagator residues \(D_W=-i\eta/(p^2-M^2)\), \(D_\chi=+i/(p^2-M^2)\).
 For (p^2=M^2), the vector one-particle metric is (-\eta_{\mu\nu}) and the scalar metric is (+1). Thus (\|p\cdot W/M\|^2=-1), (\|\chi_{\rm ET}\|^2=+1), and (\langle p\cdot W/M|\chi_{\rm ET}\rangle=0); (1) is null, as required for an exact BRST state in the quartet. The physical longitudinal state

\[
|L,p\rangle=|p\cdot W/M,p\rangle+|v\cdot W,p\rangle
\]

is (Q_{\rm as})-closed because (p\cdot\epsilon_L=0). Therefore (Z=L-b) is closed and cohomologous to (L):

\[
|Z,p\rangle=|\chi_{\rm ET},p\rangle+|v\cdot W,p\rangle,
\qquad Q_{\rm as}|Z,p\rangle=0,
\qquad |L,p\rangle-|Z,p\rangle=Q_{\rm as}|\bar c,p\rangle/(iM).
\tag{2}

\]
No bare Goldstone state is assumed BRST closed. It is the sum in (2), not either summand, that is a closed representative.

## 3. Tree BRST Ward identity, connected LSZ, and exact-state decoupling

Make the constant odd BRST parameter local during the classical variation. Since \(sS=0\), its derivative coefficient defines a Noether current \(j^\mu_{\rm BRST}\); the Euler–Lagrange equations give \(\partial_\mu j^\mu_{\rm BRST}=0\). Wave-packet falloff removes spatial boundary flux, so \(Q(t)=\int d^3x\,j^0(t,\mathbf x)\) is conserved. Canonical graded brackets give the asymptotic linear transformations in §2 and \(Q_{\rm as}^2=0\).

The reduction from this interacting charge to \(Q_{\rm as}\) on a connected tree amplitude needs an LSZ argument. Apply the classical BRST change of variables to a separated product of fields \(\mathcal O=\prod_i\varphi_i(x_i)\):
\[
0=\langle s\mathcal O\rangle_{\rm tree}
=\sum_i(-1)^{\sum_{j<i}|\varphi_j|}
\left\langle T\,\varphi_1\cdots(s\varphi_i)\cdots\varphi_N\right\rangle_{\rm tree}.
\tag{3a}
\]
Coincident-point extensions are fixed by the regulated local action; their contact terms are included. In the chapter's doublet convention, direct substitution of (61.2) into \(s\Phi=igc^aT^a\Phi\) gives
\[
s\chi^a=Mc^a+\frac g2 h c^a+\frac g2\epsilon^{abc}\chi^b c^c,\qquad
sh=-\frac g2\chi^a c^a,\qquad
sW_\mu^a=\partial_\mu c^a+g\epsilon^{abc}W_\mu^b c^c.
\tag{3b}
\]
Thus split \(s\varphi_i=s_0\varphi_i+s_{\ge2}\varphi_i\), where \(s_0\varphi_i\) is the linear term in §2 and every monomial in \(s_{\ge2}\varphi_i\) has at least two fields.

Here is the tree pole lemma used in taking LSZ. In a connected tree term with one composite insertion of valence \(r\ge2\) at the coordinate \(x_i\), a simple pole in the Fourier momentum \(p_i\) would require an internal edge carrying \(p_i\) alone, separating the insertion from every other external label. Cut that edge. The component containing the composite insertion has \(r-1\ge1\) remaining branches. In a finite tree, each such branch either reaches another external label or terminates in a one-point attachment; it cannot close back to the insertion without a loop. By the stationary-vacuum condition, the one-point attachments vanish. Consequently that component contains at least one other external label, so the cut edge carries \(p_i\) plus other external momentum. At generic nonexceptional routing it is not an isolated pole at \(p_i^2=m_i^2\). The LSZ inverse propagator for leg \(i\) kills this composite-insertion term. The same argument applies to local time-ordering contacts: they merge insertion vertices and cannot restore an isolated one-particle pole without a tadpole or loop. The only surviving external-pole residues in (3a) are therefore the linear \(s_0\varphi_i\) terms. At \(\xi=1\), vector, Goldstone and ghost poles all lie at \(p_i^2=M^2\); canonical external residues are one, and the \(s_0W=\partial c\), \(s_0\chi=Mc\), \(s_0\bar c=b\) residues are exactly the free one-particle action fixed by the oscillator/ghost phases in §2. Thus the LSZ Ward sum is the matrix element of the graded commutator with \(Q_{\rm as}\), not an identity for a bare 1PI vertex. This proves, at tree level and for the stated pole domain, that the connected LSZ scattering operator intertwines the asymptotic charge:
\[
Q_{\rm as}S_{\rm tree}=S_{\rm tree}Q_{\rm as}.
\tag{3}
\]
This is the required reduction argument; equality of the in/out quadratic actions alone would not prove it. The result assumes an invariant classical measure, massive asymptotic fields, isolated poles, generic nonexceptional routing, tadpole subtraction and wave-packet boundary conditions. It is not an all-orders quantum Ward-identity proof.

Use the graded-adjoint convention in which \(Q_{\rm as}\) is self-adjoint in the indefinite Fock-space inner product. If a closed physical bra meets an exact incoming ket, then
\[
\langle f|S_{\rm tree}Q_{\rm as}|r\rangle
=\langle f|Q_{\rm as}S_{\rm tree}|r\rangle=0,
\]
because \(\langle f|Q_{\rm as}=0\). An exact outgoing bra vanishes by the same commutator and \(Q_{\rm as}|i\rangle=0\). The result holds first for wave packets and then for the generic LSZ limits. It uses only closed physical spectators; it does not assert that \(\chi\) alone is closed.

Telescope the external tensor products:
\[
L_1\otimes\cdots\otimes L_n-Z_1\otimes\cdots\otimes Z_n
=\sum_{j=1}^{n}Z_1\otimes\cdots\otimes Z_{j-1}\otimes(L_j-Z_j)
\otimes L_{j+1}\otimes\cdots\otimes L_n.
\tag{4}
\]
Each \(L_j-Z_j\) is exact by (2), and every other factor in that summand is closed. The graded tensor rule adds no sign because the other factors are bosonic. Equation (3) makes every summand vanish between physical states. This proves the exact equality for any finite number of longitudinal legs. It does not iterate a one-leg Ward identity with non-closed Goldstone spectators.
## 4. Auxiliary-field products, contacts, and connected LSZ

At finite \(\xi\), the auxiliary-field part of the action is Gaussian. Complete the square by writing \(b=\eta-F/\xi\). The decoupled Gaussian field has moments
\[
\langle T\eta^a(x)\eta^b(y)\rangle
=\frac{i}{\xi}\delta^{ab}\delta^{(4)}(x-y),\qquad \langle\eta\rangle=0.
\]
For \(m\) separated insertions and an operator \(O\) independent of \(b\), Wick's theorem gives
\[
\left\langle T\prod_{r=1}^m b_r\,O\right\rangle
=\sum_{P}\left(\frac{i}{\xi}\right)^{|P|}
\left(\prod_{(r,s)\in P}\delta^{a_ra_s}\delta^{(4)}(x_r-x_s)\right)
\left(-\frac1\xi\right)^{m-2|P|}
\left\langle T\prod_{r\notin P}F_r\,O\right\rangle.
\tag{5}
\]
Here \(P\) ranges over all partial matchings of the \(m\) labels, including the empty matching. Applying the BRST change of variables to \(s(\bar c_1b_2\cdots b_m O)\) gives zero for the left side when \(sO=0\), with separated-point composite insertions and the invariant-measure hypothesis. Formula (5) displays each Gaussian contact; it does not license dropping a contact before amputation.

For a matching containing a pair, the delta function identifies its two insertion points. Fourier transformation then makes that contracted pair depend on the combined momentum \(p_r+p_s\); there is no independent simple one-particle pole in both \(p_r^2-M^2\) and \(p_s^2-M^2\). In the connected tree expansion, the coincident pair is one local insertion, not two elementary external attachments. Under generic nonexceptional routing it has no simultaneous pair of independent one-particle poles. LSZ multiplies by both inverse external propagators, so that contact term vanishes in the independent on-shell limits. Apply this argument to each paired pair. The empty matching is not discarded: its \(F\) insertions carry the vector/Goldstone poles.

After contact terms are treated, the product insertion yields one sum over the \(2^m\) mixed external residues from \(F=\partial\cdot W+M\chi\). That is a connected-tree partition identity, but only one linear relation among the mixed amplitudes. For \(m=2\) it cannot determine \(WW,W\chi,\chi W,\chi\chi\) separately; moreover \(s\chi\ne0\). Thus (5) and differentiated Slavnov identities alone do not prove the all-longitudinal/all-Goldstone relation. The missing structure is supplied by the closed-state/exact-state proof (1)–(4), before expansion into mixed amplitudes.

This is connected LSZ, not a claim that a 1PI vertex is an S-matrix element. At tree level the connected Green function decomposes as
\[
G_{c,\mathrm{tree}}^{(N)}(p_1,\ldots,p_N)
=\left(\prod_{i=1}^N D_{r_i}(p_i)\right)
\sum_{T\in\mathcal T_N}
\left(\prod_{v\in T}\Gamma_{\mathrm{tree}}^{(d_v)}(p_{v,1},\ldots,p_{v,d_v})\right)
\left(\prod_{e\in T}D_{r_e}(K_e)\right).
\tag{6}
\]
The external propagators are explicit; \(\mathcal T_N\) is the finite set of labeled trees whose vertices are connected tree 1PI vertices and whose internal edges carry species \(r_e\) and momentum \(K_e\). Cutting an internal edge partitions the external labels into its two attached subtrees. A delta-paired \(b\) contact has only the total momentum of the identified pair entering the local insertion. It cannot supply independent external propagators for both members. LSZ retains each external propagator until its isolated pole is identified, then amputates and includes its residue. Contact subgraphs in (5) fail the independent-pole test and vanish. For ordinary unpaired external legs, tree factorization yields the connected amputated amplitude. At generic momenta no internal pole coincides with an external one-particle pole, so the limits commute. Resonance and exceptional channels are excluded.
## 5. Hard-energy estimate

In ξ=1 every free propagator is O(Q^{-2}) in a hard channel. For a connected tree with V vertices and I=V-1 internal edges, let n_v≥3 be the valence and d_v≤1 the number of derivatives at vertex v. The associated coupling has canonical mass dimension δ_v=4−n_v−d_v, which is nonnegative in this renormalizable model; scalar and ghost cubic couplings proportional to v have δ_v=1. The hard momentum degree supplied by derivatives and propagators is

\[
P=\sum_v d_v-2I.
\]

Using 2I+N=\sum_v n_v, the total amplitude has dimension 4−N, while

\[
P=4-N-\sum_v\delta_v\le4-N.
\tag{7}
\]

This follows by substituting δ_v=4−n_v−d_v and I=V−1 into P=\sum d_v−2I. Thus a tree tensor amplitude with any fixed assignment of W,χ,h,c,\bar c external species is O(Q^{4−N}), with constants depending on fixed dimensionless couplings, masses, multiplicity and the compact angular set. Since each longitudinal remainder satisfies |v_i|=O(M/Q), every term in (ET-multi) with r=|S|≥1 is bounded by C_r(M/Q)^r Q^{4−N}. Summing its finitely many subsets proves (ET-hard).

No analogous bound is claimed near a propagator pole, in soft/collinear/forward regions, at (N<4), or when gauge cancellations/exceptional channels change the assumed hard-channel estimate. At finite ξ≠1 the Goldstone and vector shells differ; none of the exact cohomology proof above moves a Goldstone from its own pole to (p^2=M^2). The theorem is a ξ=1 statement.

## 6. Proof limits and review checklist

- The result is tree-level and ξ=1. A general-ξ theorem requires a separate treatment of the unequal Goldstone and vector poles and is not inferred here.
- Equation (3) follows from the classical conserved BRST charge for wave-packet scattering with stationary vacuum and no boundary flux. Its quantum extension is not proved.
- The auxiliary-(b) Wick/contact identity (5) and its independent-pole LSZ discussion are included as a check; they do not replace the cohomology argument.
- The hard estimate is conditional on uniform hard nonexceptional kinematics. It is absolute and not relative to a possibly vanishing leading amplitude.
- The B12 forest/locality/QAP and local BRST cohomology/anomaly-classification obligations remain open and are not used to promote this tree proof to an all-orders theorem.
