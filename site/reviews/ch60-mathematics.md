# C60 independent mathematical review

Reviewer: Luna (`gpt-6-luna`), independent of Terra, the chapter author. Review target: frozen `book/chapters/ch60.html`, SHA-256 `93E30817027C1656281D6B716E08A7A128A75A4DC50D444B8CBFC8055561E1AC`. The hash was checked directly. The explicitly blocked chapter-reader/print workflow was not attempted or bypassed; this review is static and algebraic.

## Disposition

**Bounded mathematics PASS** for the tree-level electroweak model derivations, one-generation anomaly arithmetic as conditional on the stated standard anomaly rules, Fermi matching, worked solutions, and the simplified Poisson ratio calculation checked below. I found no mathematical defect in those items. This is not a proof of the anomaly coefficient formula, the global SU(2) anomaly theorem, a quantum gauge theory, or a nonperturbative Standard Model, and it is not a rendered-chapter or whole-chapter acceptance.

At the initial 93E... snapshot, one source-crosswalk clarification was pending: the text did not explicitly state the factor relating Weinberg's scalar kinetic term to the canonical modern scalar. The companion history report records that this was repaired and checked against original p.1264 at successor 74A... The Yukawa contraction remains unresolved; no componentwise source map is inferred.

## Independent derivation checks

### Vector mass matrix and local mode count

With (D_\mu=\partial_\mu-igT^aW^a_\mu-ig'YB_\mu), (T^a=\sigma^a/2), (Y_\Phi=1/2), and (\Phi_0=(0,v/\sqrt2)^T), direct action gives (T^1\Phi_0=(v/(2\sqrt2),0)^T), (T^2\Phi_0=(-iv/(2\sqrt2),0)^T), and (T^3\Phi_0=-\Phi_0/2). Therefore

\[
(D_\mu\Phi_0)^\dagger D^\mu\Phi_0
=\frac{v^2}{8}\{g^2[(W^1)^2+(W^2)^2]+(gW^3-g'B)^2\}.
\]

Using (W^\pm=(W^1\mp iW^2)/\sqrt2), the charged term is (g^2v^2W^+\cdot W^-/4), hence (M_W=gv/2). In the ((W^3,B)) basis the neutral mass-squared matrix is (v^2\begin{psmallmatrix}g^2&-gg'\\-gg'&g'^2\end{psmallmatrix}/4); its eigenvectors are ((c_W,-s_W)) and ((s_W,c_W)), with eigenvalues (v^2(g^2+g'^2)/4) and zero. Thus (M_Z=v\sqrt{g^2+g'^2}/2), (M_A=0), and (M_W/M_Z=c_W). Signs and normalizations in (60.2)–(60.4) agree.

Expanding the potential at (Phi=(\phi^+,(v+h+i\chi)/\sqrt2)^T) gives quadratic potential (lambda v^2h^2=\tfrac12(2\lambda v^2)h^2); the other three real directions have no potential curvature at the chosen representative. The three broken generators span those directions locally. The stated (8+4=12=9+2+1) polarization count is a local quadratic count and the manuscript correctly does not promote it to a global gauge fixing or a nonperturbative theorem.

### Gauge currents

Inverting the neutral rotation gives (W^3=c_WZ+s_WA), (B=-s_WZ+c_WA). The photon coefficient is (gs_WT^3+g'c_WY=e(T^3+Y)=eQ). The Z coefficient is (gc_WT^3-g's_WY=g_Z(T^3-s_W^2Q)). Since only doublet left components have (T^3\ne0), the (P_L) insertion gives (60.5). Decomposing (T^aW^a=(T^+W^++T^-W^-)/\sqrt2) yields the displayed charged bilinears. The electron vector/axial rewrite in the following paragraph gives (g_V=-1/2+2s_W^2), (g_A=-1/2) under the manuscript's stated γ⁵ convention. These signs and factors are consistent.

### Yukawa invariants and masses

The identity (i\sigma^2U^*=U i\sigma^2) makes (\widetilde\Phi=i\sigma^2\Phi^*) an SU(2) doublet with (Y=-1/2). The three hypercharge sums are (+1/2+1/2-1=0), (-1/6+1/2-1/3=0), and (-1/6-1/2+2/3=0), for charged lepton, down-quark and up-quark terms. Color indices contract by the identity. With the chosen representative, Φ and (\widetilde\Phi) place the vev in the lower and upper components respectively, giving each Dirac mass (m_f=y_fv/\sqrt2) and Higgs coupling (-m_fh\bar ff/v). The stated absence of a neutrino mass follows from the chosen field content and operator dimension; it is not a claim that neutrinos are massless in nature.

### Fermi matching

For (J^+_\mu=\bar\nu_{eL}\gamma_\mu e_L+\bar\nu_{\mu L}\gamma_\mu\mu_L), the low-momentum algebraic charged-vector terms are (M_W^2W^+W^-+(g/\sqrt2)(W^+J^++W^-J^-)). Solving their stationary equations and substituting gives (-g^2J^+J^-/(2M_W^2)). For the muon-decay cross term, each left current written with ((1-\gamma^5)) contributes a factor (1/2), so (G_F/\sqrt2=g^2/(8M_W^2)=1/(2v^2)). This is only the leading term for (|q^2|\ll M_W^2); the manuscript states the derivative and radiative-correction limitations.

### Anomaly arithmetic and solutions

After replacing right-handed fermions by left-handed conjugates, I independently checked (2(1/6)-2/3+1/3=0), (3(1/6)-1/2=0), the multiplicity-weighted linear hypercharge sum, and the cubic sum ((1-32+4-9+36)/36=0). The four left weak doublets per generation correctly pass the even-doublet parity test, which is named but not proved. The chapter explicitly treats triangle-anomaly coefficient rules as inputs, so these sums do not overstate what is established.

All five worked solutions were checked: the numerical diagonalization and null eigenvector; the three neutral-current coefficients; the nonzero versus zero hypercharge sums for the two up-type Yukawa candidates; the lepton-only anomaly residuals (-1/2) and (3/4); and the charged-vector elimination coefficient. The delta-method formula (\mathrm{se}(N/D)\simeq (N/D)\sqrt{1/N+1/D}) follows from the stated independent-Poisson and large-count assumptions. Direct arithmetic gives 102/428 (=0.2383) with SE (0.0263), and 64/148 (=0.4324) with SE (0.0647), consistent with the recorded calculation. It is appropriately not presented as a reanalysis of corrected experimental data.

## Boundaries

The source-level ambiguity in Weinberg's compact Yukawa notation is recorded in the companion history report; it does not invalidate the chapter's explicitly modern invariant (60.6). The anomaly formulas are assumed rather than derived. Gauge fixing, ghosts, regulator choice, renormalization, quantum corrections, global group quotients beyond the stated local representation choice, and nonperturbative construction remain outside these calculations. C60's reader, MathJax runtime, mobile and print checks remain blocked/unverified under the explicit browser restriction. Figure rendering and full-page layout were not assessed here.

## Successor binding and scope

This report's full algebraic review was performed on the initial frozen chapter hash `93E30817027C1656281D6B716E08A7A128A75A4DC50D444B8CBFC8055561E1AC`. I transfer the bounded modern-model calculations and five-solution checks to the current frozen successor `74A691100EAE37BF85AB06E7A8CA4F1E8F9AB63D341DEC4BB4B0257DC09DD807` based on the author-recorded sole successor change: an explicit source-scalar kinetic normalization and absolute-value choice for Weinberg's real λ. The companion history report independently checked the normalization against original p.1264 and the displayed mass relations; it preserves the compact Yukawa ambiguity. The modern mass matrix, currents, Yukawa invariants, Fermi matching, anomaly arithmetic and Poisson ratio calculations reviewed above are unaffected by that source-crosswalk clarification. This is a static/algebraic transfer only: the expressly refused C60 reader and print workflow remain blocked, and the Salam–Ward full articles, Weinberg contraction, and Gargamelle printed/raw ratio discrepancy remain open.
