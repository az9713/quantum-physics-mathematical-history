# C67 proof ledger

The base chapter received bounded math and history PASS at SHA-256 795264657f06c3c8d2c8b2ed0bf480e088a9b844395304da909139b97abd0159. C67-S01 received bounded mathematics PASS at SHA-256 099ef23a818e119e4ef15a758b8ac511700bcc553b9259f03a04990e50456f25. The narrow main-chapter integration successor at SHA-256 dbd0171bee5a59bffc490edac762d906a16d97a286cce39583459b7121504724 was verified by Terra; the linked supplement hash matches its bounded PASS.

| ID | Claim and category | Argument location | Hypotheses and boundary |
|---|---|---|---|
| C67-P1 | \(Q=\int g_s^2F\widetilde F/(32\pi^2)\) is integral for smooth SU(3) bundles with the stated trace and connection convention. Exact conditional topological result. | Section 67.2, Eqs. (67.2)-(67.3); Chern-Simons transgression and winding normalization via SU(2) subset SU(3). | Smooth bundle on compactified R4 or S4; finite-action/pure-gauge boundary; no singular gauge patch mistaken for a global potential. Orientation fixes the sign. The SU(3) reduction and integer-period proof are completed in ch67-s01.html and independently reviewed at SHA-256 099ef23a818e119e4ef15a758b8ac511700bcc553b9259f03a04990e50456f25. The degree/fundamental-cycle theorem, Sard, and relative smoothing with smooth collar data remain named mathematical inputs; no pi3(S3) classification theorem is claimed. |
| C67-P2 | \(Z(\theta+2\pi)=Z(\theta)\). Exact consequence of sector weights. | §67.2 after Eq. (67.3). | Integer Q sectors and Euclidean weight \(e^{i\theta Q}\); does not compute \(E(\theta)\) or assume a dilute-instanton gas. |
| C67-P3 | The regulated fundamental-Dirac axial Jacobian shifts \(\theta\) by \(2\alpha\) for the old-to-new substitution \(q_{old}=e^{-i\alpha\gamma_5}q_{new}\). | Section 67.3, Eqs. (67.4)-(67.6); heat-kernel coefficient, color trace, paired nonzero modes, zero-mode index. | Flat Euclidean gauge background, stated gamma/sign/trace conventions, gauge-covariant regulator and finite-index boundary conditions. The full local coefficient, including D-squared-E/6 and Omega-squared/12, is derived in ch67-s01.html and independently reviewed at SHA-256 099ef23a818e119e4ef15a758b8ac511700bcc553b9259f03a04990e50456f25. Existence of the local elliptic parametrix and global semigroup domain assumptions remain named analytic inputs. Curved gravitational density and nonzero boundary eta contributions are outside this case. |
| C67-P4 | \(\bar\theta=\theta+\arg\det M\) is invariant under anomalous axial rephasings; an exactly massless quark removes the QCD-only angle. | §67.4, Eqs. (67.7)–(67.8). | Nonzero masses for the determinant-phase convention; massless conclusion excludes additional interactions that break the chiral rotation. |
| C67-P5 | A compact PQ field with color anomaly N enters the effective angle as \(\bar\theta_0+Na/f_{PQ}\). | §67.5, Eq. (67.9), derived by local mass-phase removal using P3. | Specified model/charge normalization; integer N, nonzero anomaly, canonical a; no claim of UV solution to PQ quality or universal vacuum-energy shape. |
| C67-P6 | For stipulated \(V=\chi[1-\cos(\bar\theta_0+Na/f_{PQ})]\), minima and \(m_a^2=\chi/F_a^2\) follow by differentiation. Exact within a chosen effective potential. | §67.6, Eqs. (67.10)–(67.11). | χ>0, N≠0, canonical field and F_a=f_PQ/|N|; this is a single-harmonic model assumption, not a derivation of the QCD potential. |
| C67-P7 | The LO two-flavor chiral energy is \(E_{LO}(\theta)=-\Sigma\sqrt{m_u^2+m_d^2+2m_um_d\cos\theta}\). Exact within the stated truncated chiral model. | §67.6, Eqs. (67.12)–(67.14); general SU(2) parameterization, explicit trace, Cauchy–Schwarz global bound and saturation. | Positive \(m_u,m_d,Σ\); leading-order SU(2) chiral EFT; no electromagnetism. Equal-mass cusp at θ=π is stated. |
| C67-P8 | \(\chi_{top}=E''_{LO}(0)=\Sigma m_um_d/(m_u+m_d)\). | §67.6, Eq. (67.15), explicit Taylor expansion. | LO chiral EFT around θ=0; E is energy density. |
| C67-P9 | \(m_\pi^2=\Sigma(m_u+m_d)/f^2\) and \(m_a^2=\chi_{top}/F_a^2\). | §67.6, Eq. (67.16), expansion of U to quadratic order and chain rule. | f is LO chiral parameter; f=f_pi only at this order; axion mass is curvature at the aligned minimum, not an exact all-orders QCD mass calculation. |
| C67-P10 | Local field redefinitions move the axion coefficient among the color term, mass phases, and derivative currents; the anomaly contribution shifts θ while the total invariant angle has Δθ̄=0; direct anomaly coefficients are E=2 sum dQ²c and N=2 sum T(R)c in the displayed normalization. | §67.7, Eq. (67.17), local derivative of the rotation and regulated trace coefficients. | Basis-dependent derivative couplings; direct photon anomaly only. Wess–Zumino–Witten matching, meson mixing, and hadronic couplings remain outside the calculation. |
| C67-P11 | The central PDG neutron-EDM and lattice-response values imply a near-zero branch constraint of order \(10^{-10}\). Measured input plus arithmetic inference. | §§67.1, 67.9; PDG-2026-AXION. | Ratio of central values is 1.8/1.48×10⁻¹⁰≈1.22×10⁻¹⁰; theoretical response has statistical/systematic errors; linear EDM response is local near θ=0 and does not address the CP-symmetric θ=π branch. |
| C67-P12 | Historical claims about PQ, Weinberg, and Wilczek are source-limited. | §67.8 and source ledger. | PQ publisher abstracts only; full Wilczek 1978 pages inspected; Weinberg front-page reproduction only. No claim of rivalry or private priority is made. |

## Problem-solution map

- Problem 1 recomputes the wedge/component normalization in P1.
- Problem 2 checks the flavor sum in P4.
- Problem 3 repeats the regulator coefficient and determinant factor in P3.
- Problem 4 repeats the trigonometric norm in P7; the full SU(2) globality proof is in the main text.
- Problem 5 differentiates the LO energy and axion chain rule in P8–P9.
- Problem 6 evaluates the exact illustrative z=1/2 curves, supplemented by the executed figure source.
- Problem 7 differentiates a local axial rotation and identifies basis dependence under P10.

## Required follow-up

- The Chern-Simons/SU(3) winding and flat local heat-coefficient derivations are discharged in ch67-s01.html at the exact reviewed hash above. The standard degree theorem, Sard, relative smooth approximation with smooth collar data, and local heat-parametrix existence remain explicit inputs, not hidden proof claims.
- Full authorized PQ-PRL, PQ-PRD and Weinberg paper collation; only the inspected material is credited.
- Original invisible-axion model publication trail and independent reconstruction.
- Chiral Wess-Zumino-Witten matching and model-dependent meson-mixed photon coupling.
- UV PQ-quality problem, axion cosmological abundance, and all-orders anomaly nonrenormalization remain explicit open topics, not results of this chapter.
