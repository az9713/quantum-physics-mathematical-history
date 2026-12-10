# Independent mathematics review: C65-S01

## Exact artifact and disposition

- Reviewed HTML: `book/chapters/ch65-s01.html`
- Current applicable HTML SHA-256: `77ac0705a5a9d3c390aada4d068d0273759c996df38d64976736aa9e7b9a4416`
- Exact mathematical snapshot audited before the status/title delta: `book/research/ch65-s01-author-freeze-1d9f6178.html`, SHA-256 `1d9f6178877ba88ca91e1f66343e09d66c16e4167fc33bf20b1a952a21e48b2b`
- Reviewer: Luna, independent model review
- Disposition: **Bounded PASS** for the stated massless SU(2), one-loop, on-shell (2\to2) reconstruction and three solutions. The previous hold for showing the four-derivative tree coefficients and graph inventory is resolved by the exact successor transfer below. The displayed loop, pole, finite terms, subtraction, scale cancellation, isospin projection, two-body cut, and normalization check independently.

This review is bounded to the exact massless SU(2) one-loop, on-shell (2\to2) supplement and its printed three solutions. It does not accept the main C65 chapter, a massive-pion/general-source/multi-loop theory, QCD derivation, or full original-corpus history.

## Independent mathematical checks

### Leading vertex and channel contractions

The expansion
\[
\mathcal L^{(2)}=\tfrac12(\partial\pi)^2+\frac{(\pi\cdot\partial\pi)^2}{2F^2}+O(\pi^6)
\]
gives the stated off-shell vertex. For each pairing, momentum conservation at the vertex gives
\(- (p_i+p_j)\cdot(p_k+p_l)=(p_i+p_j)^2\). This is why the off-shell form must be retained on internal lines.

For the (s)-channel, contracting the internal indices (i,j=1,2,3) for external (1122) gives
\[
\sum_{ij}V_1V_2=3s^2+s(A_1+A_2+C_1+C_2).
\]
The regulated moment identities set each pair sum to (-s), and the bubble symmetry factor (1/2) leaves (s^2/2). For external (1212), the contraction is (A_1C_1+A_2C_2). The rank-two moment and on-shell products (p_1\cdot p_3=t/2), (p_2\cdot p_4=t/2), (P\cdot p_1=s/2), (P\cdot p_3=-s/2) give
\[
\frac12\int(A_1C_1+A_2C_2)=\frac{s(ds+2t)}{4(d-1)}B(s).
\]
Relabeling the external legs gives the stated crossed coefficients with (B(t)) and (B(u)). I also directly summed the SU(2) internal indices in an independent symbolic check.

### Bubble and tensor moments

After Feynman parametrization, the Euclidean integral is
\[
\mu^{2\epsilon}\int\frac{d^d\ell_E}{(2\pi)^d}\frac1{(\ell_E^2+\Delta)^2}
=\frac{\mu^{2\epsilon}\Gamma(\epsilon)}{(4\pi)^{2-\epsilon}}\Delta^{-\epsilon}.
\]
Dividing by (1/(16\pi^2)), the factor is (\Gamma(\epsilon)(4\pi\mu^2/\Delta)^\epsilon). Its expansion gives (1/\bar\epsilon-\ln(\Delta/\mu^2)); integration over (x) contributes (-\int_0^1\ln[x(1-x)]dx=2). Continuing (Delta=-s x(1-x)) with the displayed (+i0) yields the stated (B(s)). The author’s successor repair adding the explicit (mu^{2\epsilon}) and combined expansion is mathematically correct.

The vector moment follows from (q\leftrightarrow-q-P), giving ∫ q_\mu=-P_\mu B/2. For the rank-two moment, Lorentz covariance gives (B(aP_\mu P_\nu+bs\eta_{\mu\nu})). The trace vanishes by a scaleless integral, and
\(2P\cdot q=(q+P)^2-q^2-s\) gives (P^\mu P^\nu\int q_\mu q_\nu=s^2B/4); hence (a+db=0), (a+b=1/4), producing (65.S01.8). These identities are valid with the stated dimensional-regularization treatment of scaleless terms.

### Pole, finite term, counterterm, and running

With (d=4-2\epsilon), the crossed coefficient expands as
\[
\frac{t(dt+2s)}{4(d-1)}=\frac{t(2t+s)}6+\epsilon\left(\frac{t^2}{18}+\frac{ts}{9}\right)+O(\epsilon^2).
\]
Together with the (s)-channel coefficient, the (1/\bar\epsilon) polynomial reduces to ((s^2+t^2+u^2)/3). The bubble constant 2 contributes (2/3(s^2+t^2+u^2)); the (O(\epsilon)) crossed terms contribute (-s^2/9+(t^2+u^2)/18). Their sum is (5s^2/9+13(t^2+u^2)/18), as displayed.

The residues (c_1=1/24,c_2=1/12) give
\[
-8c_1s^2-4c_2(t^2+u^2)=-(s^2+t^2+u^2)/3,
\]
which cancels the pole. Fixed-bare differentiation gives (\beta_i=-2c_i/(16\pi^2)); the explicit logarithm derivative is (+2(s^2+t^2+u^2)/(3\,16\pi^2F^4)), canceled by the running local terms. The powers (F_d^{-4}), (\mu^{-2\epsilon}), and the common (\mu^{2\epsilon}) are consistent after the explicit bubble scale is factored as in §65.S01.5.

The independent script `book/reviews/ch65-s01-luna-check.py` verifies the invariant projector reconstruction, pole and finite polynomial, residues, leading partial waves and the (64\pi) identical-state phase-space coefficient. It is an algebra check, not a replacement for the displayed analytic steps.

### Isospin and two-pion unitarity

The three operators on (3\otimes3) are correctly projected by
\[
P_0=\tfrac13\delta_{ab}\delta_{cd},\quad
P_1=\tfrac12(\delta_{ac}\delta_{bd}-\delta_{ad}\delta_{bc}),\quad
P_2=\tfrac12(\delta_{ac}\delta_{bd}+\delta_{ad}\delta_{bc})-\tfrac13\delta_{ab}\delta_{cd}.
\]
They are orthogonal and sum to the identity. Acting with the three invariant tensors gives the displayed (T_0,T_1,T_2). The angular convolution follows from the spherical-harmonic addition theorem. With (d\Phi_2=d\Omega/(32\pi^2)), the partial-wave expansion (T_I=32\pi\sum_l(2l+1)t_l^IP_l), and the identical-state factor (1/2), both sides of the two-pion unitarity equation have coefficient (64\pi(2l+1)); this yields (\operatorname{Im}t_l^I=\sigma|t_l^I|^2) for that cut. The σ=1 massless leading waves and cut coefficients agree. The author’s c302 successor correctly limits the p⁴ statement to the two-pion cut and explains that massless multipion thresholds start at zero; no positive-energy elastic-only interval is implied. The first four-pion cut is consistently counted at O(p⁸): a six-point LO (2\to4) amplitude is O(p²), and four-body phase space scales as p⁴.

## Blocking proof-completeness findings

1. **§65.S01.2, four-derivative tree amplitude.** The sentence “Counting the derivative assignments for flavours (1122) gives” states (65.S01.6) but never shows the assignments that produce the factors 8 and 4. Since these coefficients are the counterterm normalization used later, display the contractions. For example, the (L_1) contribution to the δabδcd structure is
   \[
   \frac{32L_1}{F^4}(p_1\cdot p_2)(p_3\cdot p_4)=\frac{8L_1s^2}{F^4},
   \]
   while the (L_2) contribution is
   \[
   \frac{16L_2}{F^4}\big[(p_1\cdot p_3)(p_2\cdot p_4)+(p_1\cdot p_4)(p_2\cdot p_3)\big]
   =\frac{4L_2(t^2+u^2)}{F^4}.
   \]
   State that these contractions use all incoming momenta, (p_i^2=0), and (p_1\cdot p_2=p_3\cdot p_4=s/2), with analogous t/u products.

2. **Just before §65.S01.3, completeness of the one-loop graph list.** The text names the three bubbles and scaleless tadpoles but does not show why no other one-loop (2\to2) graphs enter at O(p⁴), or why an L⁽⁴⁾ vertex in a loop is higher order. Add a short counting argument. For a connected graph, (L=I-V+1) and chiral degree (D=4L+\sum_v d_v-2I). With only two-derivative vertices (d_v=2), this is (D=2+2L); an L⁽⁴⁾ insertion raises D by two. At one loop (I=V), and a four-point graph has total valence (2I+4=2V+4). Interaction valence is at least four, so only (V=2) quartic-vertex bubbles or (V=1) six-pion tadpoles satisfy the count. For the two-point external-leg correction, only the quartic-vertex tadpole occurs and it is scaleless in this massless dimensional scheme.

These were missing derivation bridges, not incorrect numerical results. Both are supplied in the exact successor transfer below.

## Exact successor transfer: 1d9f6178

The author preserved the predecessor at `book/research/ch65-s01-pre-graph-count-c302d185.html` and supplied `book/research/ch65-s01-graph-count-successor.diff`. I verified that the delta adds only (i) the explicit (1122) derivative assignments for the (L_1,L_2) tree structures, and (ii) the one-loop valence/topology/chiral-degree count and its massless tadpole scope. The displayed contractions reduce to (8L_1s^2/F^4) and (4L_2(t^2+u^2)/F^4), as claimed. With (V) interaction vertices, (I=V) at one loop and (2I+4=2V+4) half-legs; valence at least four forces (V\le2), leaving precisely the quartic bubbles and the six-point tadpole. One (p^4) insertion raises the degree by two, and the two-point one-loop graph is the quartic tadpole. The delta hash is `1d9f6178877ba88ca91e1f66343e09d66c16e4167fc33bf20b1a952a21e48b2b`, matching the live HTML and preserved author snapshot.

## Original-source crosswalk and limits

I personally inspected the actual Igi–Hikasa v1 PDF images `book/research/ch65-s01-igi-hikasa-page-08.png` through `-10.png`, whose source PDF SHA-256 is `142fead1cbcf93429a1d02a0040fcb04736d0297df9cd1d555e49551d903f59b`. Printed p.8 Eqs. (4.1)–(4.3) specify the SU(2) nonlinear Lagrangian and exponential coordinates; p.9 Eq. (4.4) gives the same (8L_1s^2+4L_2(t^2+u^2)) tree coefficients, and Eq. (4.6) shows the loop pole/log terms and finite polynomial (5s^2/9+13(t^2+u^2)/18); pp.9–10 Eqs. (4.7)–(4.8) use a finite coupling subtraction and the corresponding shifted local terms. The manuscript accurately limits this to a comparison, not its proof. This crosswalk verifies only the specified pages; it does not prove original priority or complete historical coverage. The Gasser–Leutwyler paper is explicitly an indexed transcription rather than a personally inspected original page image; Weinberg context remains bounded by the separate C65 source ledger.

## Independent reader/print result at 1d9f6178

I independently ran a local Chromium/MathJax check at 1440px and 390px against the exact 1d9f6178 bytes: 183 MathJax containers, no page or MathJax errors, no broken images or same-page anchors, and no document-width overflow. My own A4 PDF is `book/reviews/ch65-s01-luna-print.pdf`, SHA-256 `e0ce971f6cf26d4738a66393ce6cc8eba99b23a62b711ec9a6e5a6b8be658d63`; it has seven pages, each with substantive text. All three `<details>` solution bodies open for print and the original closed-state vector is restored after print. I visually inspected print pages 2, 3, 6 and 7; the tree/graph-count addition, scale-normalized bubble, phase-space equations and solutions are legible, with no clipping or equation-number collisions. Reader files/results: `book/reviews/ch65-s01-luna-reader.py`, `book/reviews/ch65-s01-luna-reader-results.json`; desktop/mobile captures: `book/reviews/ch65-s01-luna-desktop.png`, `...-mobile.png`.

## Status/title successor transfer: 77ac0705

The current `book/chapters/ch65-s01.html` hashes to `77ac0705a5a9d3c390aada4d068d0273759c996df38d64976736aa9e7b9a4416`. Its exact delta from the reviewed 1d9f6178 snapshot is `book/research/ch65-s01-reviewed-successor.diff`: neutralized the title/eyebrow and replaced the pending-review sentence with a link to this independent review. No equation, proof, source claim, or solution text changed. The bounded mathematics PASS transfers to the exact 77ac0705 artifact. This is an exact static transfer; the author independently reran reader and seven-page print checks, but I did not repeat the full Chromium/print pass for this status/title delta.

