# C71 result and coverage ledger

## Chosen, derived model

### M71.1 — one-family left-right gauge assignment

**Status:** definition/model. Adopt the Lie algebra (\mathfrak{su}(4)_C\oplus\mathfrak{su}(2)_L\oplus\mathfrak{su}(2)_R), represented locally by the direct-product group (SU(4)_C\times SU(2)_L\times SU(2)_R). The displayed representation content is one family only. The global quotient of the group by center subgroups is not fixed, so global line-operator and monopole questions are outside the claim.

Use (\Psi_L\sim(4,2,1)) and (\Psi_R\sim(4,1,2)), with SU(4) fundamental components ((u_r,u_g,u_b,\nu)) and ((d_r,d_g,d_b,e)) in the two weak components. Define (B-L=\operatorname{diag}(1/3,1/3,1/3,-1)), (X=(B-L)/2), (Y=T^3_R+X), and (Q=T^3_L+Y). This is a modern reconstruction and is not attributed to the uninspected 1973/1974 source equations.

### T71.1 — charge embedding and component charges

**Status:** proved here as finite-dimensional representation algebra. With (T_{15}=\operatorname{diag}(1,1,1,-3)/(2\sqrt6)), (\operatorname{tr}(T_{15}^2)=1/2) and (X=\sqrt{2/3}\,T_{15}). For either chirality, the quark color components have (B-L=1/3) and the lepton component has (B-L=-1). For left weak doublets (T^3_L=\pm1/2,T^3_R=0); for right weak doublets (T^3_R=\pm1/2,T^3_L=0). Substitution gives (Q(u)=2/3, Q(d)=-1/3, Q(\nu)=0,Q(e)=-1). The executed exact-rational check covers all 16 colored/chirality/weak components.

### T71.2 — perturbative and Witten anomaly check

**Status:** proved here for the declared one-family fermion content and direct-product group. In an all-left-handed convention, (\Psi_R^c\sim(\bar4,1,2)). The SU(4) cubic anomaly is (2A(4)+2A(\bar4)=2-2=0); each SU(2) factor has four Weyl doublets, an even count, so the mod-two Witten anomaly vanishes. Mixed simple-factor triangle terms vanish because the trace of a single generator in the other simple factor is zero. This is the gauge-anomaly check for this content; it is not a proof of a UV-complete quantum theory or of phenomenological viability.

### T71.3 — broken generators and electric-charge-preserving vacua

**Status:** conditional exact group-theoretic statement under a selected scalar representation and vacuum. Let (\chi_R\sim(4,1,2)), with weak ordering ((\nu_R,e_R)), and choose (\langle\chi_R\rangle=(v_R/\sqrt2)e_4\otimes(1,0)^T). Its (X=-1/2) and (T^3_R=+1/2), so (Y\langle\chi_R\rangle=0). Its stabilizer is (SU(3)_C\times SU(2)_L\times U(1)_Y), of dimension (8+3+1=12); the original algebra has dimension (15+3+3=21), so nine generators are broken. This is a chosen Higgs-sector model, not a consequence of the gauge group alone.

A later (\Phi\sim(1,2,2)) contains SU(2)\(_L\) doublets with (Y=\pm1/2). A neutral lower-component VEV of the (Y=+1/2) doublet has (T^3_L=-1/2) and leaves (Q=T^3_L+Y) unbroken. In the resulting one-doublet low-energy theory, the kinetic term yields (M_W=g_Lv/2), (M_Z=v\sqrt{g_L^2+g_Y^2}/2), and a massless photon at tree level. These masses depend on the chosen scalar sector and VEV.

### T71.4 — normalized charge generator and gauge-coupling matching

**Status:** exact tree-level matching under canonical kinetic terms and a specified breaking chain. Since (X=\sqrt{2/3}T_{15}), its coupling is (g_X=\sqrt{3/2}g_4). For (Y=T^3_R+X), the canonically normalized massless gauge field is (B_Y=(g_Y/g_R)W_R^3+(g_Y/g_X)A_X), with (g_Y^{-2}=g_R^{-2}+g_X^{-2}=g_R^{-2}+2/(3g_4^2)). If, in addition, (g_L=g_R=g_4=g) at a common matching scale, then (g_Y^2=3g^2/5) and (\sin^2\theta_W=g_Y^2/(g_L^2+g_Y^2)=3/8). The equality of all three couplings is an extra boundary condition (for example from a simple-group embedding); it does not follow from the product gauge group. Running and thresholds are not included.

### T71.5 — Abelian subtraction example

**Status:** proved here as a modern one-loop calculation, not an attribution of the original 1951 proof. For (m>0) and Euclidean (p), the difference of logarithmically divergent scalar bubble integrals is absolutely convergent and equals

\[
I_{\mathrm{sub}}(p)=\int\!\frac{d^4k}{(2\pi)^4}\left[\frac1{(k^2+m^2)((k+p)^2+m^2)}-\frac1{(k^2+m^2)^2}\right]
=-\frac1{16\pi^2}\int_0^1\!dx\,\ln\!\left(1+\frac{x(1-x)p^2}{m^2}\right).
\]

At large \(|k|\), the bracket is (O(|k|^{-5})), whose four-dimensional radial integral is bounded by a constant times \(\int_K^\infty k^{-2}dk\); at finite \(k\), (m>0) removes an infrared singularity. Feynman parametrization and the finite difference of the two radial integrals give the closed expression. It illustrates one subtraction; it does not prove overlapping-graph locality, all-order S-matrix renormalization, or Salam’s exact theorem.

## Historical/source claims allowed

- Salam’s 1979 Nobel lecture is a first-person 1979 retrospective and explicitly distributes the electroweak story among many contributors; do not turn it into a claim of solo authorship or a contemporaneous record (printed pp. 522–523).
- The accessible publisher abstracts for 1951, 1954, 1973 and 1974 support only their own bibliographic metadata and abstract summaries. Full technical reconstruction remains blocked by explicit APS authorization requirements.
- The 1973 Pati–Salam abstract’s SU(4′)×SU(4″) proposal and the 1974 abstract’s SU(4)\(_L\)×SU(4)\(_R\)×SU(4′) structure are not silently identified with the modern left-right model M71.1.
- Salam’s 1979 printed pp. 526–528 present GUT scales and proton-decay mechanisms with explicit plateau, group, threshold, and coupling assumptions. These are historically situated model estimates, not predictions shared by every Pati–Salam realization. PDG 2026 lists a 90% confidence lower limit (\tau(p\to e^+\pi^0)>2.4\times10^{34}\) years for that mode; it is an experimental partial-lifetime bound, not a universal proton lifetime.

## Open requirements

- Original-page reconstructions of the 1951/1954 renormalization papers, the 1962 Goldstone–Salam–Weinberg paper, the 1968 symposium contribution, and Pati–Salam papers/erratum remain open due publisher access denial or missing inspected pages.
- The full Salam quantum-relevant publication corpus and its collaborators have not been audited. This selected chapter is not contribution-complete.
- No scalar potential for a viable full breaking chain, realistic fermion mass matrices, neutrino masses, renormalization-group running, threshold corrections, precision fit, or full experimental inference is derived here.
- Anomaly cancellation is necessary for gauging the selected chiral representations but does not establish consistency of every UV completion, unification, naturalness, or physical realization.
- Salam’s 1979 numerical estimates and his preon/magnetic-charge extension need a source-specific modern reconstruction and comparison with later evidence before stronger claims are made.

