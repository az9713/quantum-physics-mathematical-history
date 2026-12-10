# Planck 1917: element populations and quantum-boundary normalization

Status: author reconstruction from inspected original page images, limited to §§1–11 and equations (1)–(26), printed pp.326–337. The note separates what follows from the small-increment balance from Planck’s added all-index boundary hypothesis.

## Source scope and variables

Primary source: Max Planck, “Über einen Satz der statistischen Dynamik und seine Erweiterung in der Quantentheorie,” *Sitzungsberichte der Königlich Preussischen Akademie der Wissenschaften zu Berlin* (1917 I), pp.324–341. Official local scan: `corpus-planck-luna-1917-sitzungsberichte.pdf`, SHA-256 `1897AADC0ED81BF9124058685EEB7C6065AFA07639FD27327E434E2618077F9A`. All eighteen article page images were inspected earlier; this reconstruction rechecks printed pp.326–337, local images `corpus-planck-luna-1917-p366.png` through `p377.png`, and their extracted text.

Planck’s state coordinate is \(q\). On a smooth element domain the population density is normalized by
\[
\int_0^\infty W(q)\,dq=1,
\]
so \(NW(q)\,dq\) counts systems in an interval. The coordinate \(q\) is not intrinsically an action in this article. Later “action cell” language is conditional on a separate rule specifying the singular values \(q_n\).

For one disturbance interval of duration \(\tau\), Planck denotes a random increment by \(r\), with conditional density \(\phi_q(r)\), normalized over \([-R,R]\). Its first and raw second moments are
\[
 m(q)=\int r\phi_q(r)\,dr,\qquad B(q)=\int r^2\phi_q(r)\,dr.
\]
The density \(\phi_q\) is normalized as a probability density; \(B\) is a raw moment, not a centered variance when \(m\ne0\). The local expansion assumes small, rapidly decaying increments and differentiability in \(q\). It is an approximation to finite-step dynamics.

## Interior stationary balance and its solution

Planck’s equation (7), in modern notation, is the second-order small-increment balance
\[
\tau\,\partial_t W=-\partial_q(Wm)+\frac12\partial_q^2(WB)+\mathcal R_3,
\]
where \(\mathcal R_3\) collects terms omitted by truncating the increment expansion. In a stationary smooth element and after this truncation, one integration gives a constant probability current
\[
J=Wm-\frac12\partial_q(WB).
\]
For a classical smooth density with vanishing flux at the remote boundary, Planck sets this constant to zero, obtaining his (11). A nonzero constant is a one-way flow through the element; Planck discusses it as a nonzero crossing count. At singular element boundaries the integration constant can change, so zero current cannot be inferred from interior stationarity alone.

Under the additional no-current condition \(J=0\), and on any interval where \(B>0\), \(m/B\) is locally integrable, and the coefficients are smooth, the interior density is explicitly solvable:
\[
\partial_q(WB)=2mW,
\qquad
W(q)=C\,\frac1{B(q)}\exp\!\left(\int_{q_*}^{q}\frac{2m(s)}{B(s)}\,ds\right).
\]
Indeed, writing \(Y=WB\) gives \(Y'=(2m/B)Y\), whose scalar linear ODE has this solution. The constant \(C\) is not determined by the interior equation. This derivation is conditional and does not supply boundary behavior at \(q=0\), at infinity, or at a singular surface.

## Element populations and normalization

Let the singular values be ordered as \(q_0<q_1<\dots\), and let the element \(n\) be \((q_n,q_{n+1})\). The density may have one-sided traces \(W_{n-1}(q_n)\) and \(W_n(q_n)\) at a boundary. Planck’s equations (20)–(21) define the element population
\[
w_n=\int_{q_n}^{q_{n+1}}W_n(q)\,dq,
\qquad \sum_n w_n=1.
\]
Thus the normalized objects are integrated cell probabilities, not point values \(W_n(q_n)\). If the zero-current solution in each cell is \(W_n=C_n\rho_n\), where
\[
\rho_n(q)=B(q)^{-1}\exp\!\left(\int_{q_*}^{q}\frac{2m(s)}{B(s)}\,ds\right),
\qquad Z_n=\int_{q_n}^{q_{n+1}}\rho_n(q)\,dq,
\]
then \(w_n=C_nZ_n\). The total normalization condition is \(\sum_n C_nZ_n=1\), provided all cell integrals exist. It is the boundary law, together with the interior coefficients and normalization, that can determine the constants \(C_n\).

If a distinct quantization postulate sets equally spaced action-like cells \(q_n=nh\), each cell has width \(h\), and its population remains \(w_n=\int_{nh}^{(n+1)h}W_n(q)\,dq\). The approximation \(w_n\approx hW_n(nh)\) requires a density varying little across the cell; it is not exact and is not made in Planck’s general statement of (20)–(21). This article itself leaves the singular values \(q_n\) general.

## Boundary jump balance: equations (17)–(23)

Planck first replaces a sudden emission by a thin transition layer around \(q_n\). Let \(r'(q)\) denote the deterministic decrement caused by emission during the same interval \(\tau\), with \(r'<0\). In the stationary second-order equation with this extra drift, his (17) gives
\[
W(m+r')-\frac12\partial_q(WB)=0.
\]
On printed p.335 Planck applies his preceding inequality (19), which makes the mean random increment small relative to the finite emission jump, and writes the reduced layer equation \(Wr'-\tfrac12\partial_q(WB)=0\). The following integration uses that reduction. If the \(Wm\) term were retained, its integral across the layer would have to be added to the boundary balance; equation (A1) therefore inherits Planck’s small-mean approximation (or an explicit bound making that integral negligible).

Integrate across the layer from the left element \(n-1\) to the right element \(n\). The reduced equation yields
\[
\frac12\bigl[(WB)_{n-1}-(WB)_n\bigr]_{q_n}
=-\int_{\mathrm{layer}}W(q)r'(q)\,dq.
\]
For the thin-layer approximation used by Planck, take \(B\) effectively continuous with value \(B(q_n)\) across the layer. The boundary relation becomes
\[
\frac12 B(q_n)\,[W_{n-1}(q_n)-W_n(q_n)]
=-\int_{\mathrm{layer}}W(q)r'(q)\,dq.\tag{A1}
\]
The sign is consistent with a downward emission decrement and the stationary ordering \(W_{n-1}>W_n\) stated by Planck. Equation (A1) is the integrated flux balance; it does not assume a normalized discrete quantum-state law.

Planck then lets the transition layer collapse to a sudden jump at \(q_n\). His p.335 text says that multiplying the integrated displacement by the total number \(N\) gives the “number” of jumps, written with a sum of \(s_n\), although \(s\) had just denoted the jump magnitude. This source wording has a dimensional ambiguity: \(W\,dq\) is dimensionless, \(r'\) is a displacement during the interval, and the integral in (A1) has units of \(q\), matching the left side because \(B\) is a squared displacement per interval and \(W\) has units \(1/q\). A count of events would instead be dimensionless and would need a jump size to convert to total displacement. I therefore retain the historical equation as a boundary identification but do not interpret \(\sum s_n\) as a probability or a dimensionless event count without an additional definition absent from these pages.

## Correspondence estimate and Planck’s extrapolation: equations (24)–(26)

At large \(n\), Planck invokes classical correspondence: every system in element \(n\) undergoes a continuous emission decrement of magnitude \(\tau f(q)\). The aggregate displacement for the population in that element is
\[
N\tau\int_{q_n}^{q_{n+1}}W_n(q)f(q)\,dq.\tag{A2}
\]
For high \(n\), where \(W_n\) and \(f\) vary little across a narrow cell, this is approximately
\[
N\tau W_n(q_n)f(q_n)(q_{n+1}-q_n)
\approx N\tau W_n(q_n)f(q_n)\frac{dq_n}{dn}.\tag{A3}
\]
The last step treats the large ordinal \(n\) as continuous. Equating the per-system version of this high-index aggregate displacement with the collapsed boundary-jump term gives Planck’s equation (26):
\[
\frac12 B(q_n)[W_{n-1}(q_n)-W_n(q_n)]
=\tau f(q_n)W_n(q_n)\frac{dq_n}{dn}.\tag{A4}
\]
This high-index matching is an approximation motivated by classical correspondence; it does not prove (A4) at low \(n\). Planck states on p.337 that he now takes (26) as a hypothesis valid for every ordinal \(n\), and treats \(n\) as continuous when differentiating \(q_n\). That extrapolation is a separate model assumption. A derivation of low-index boundary laws from the small-jump expansion is not present in these pages.

## Conditional recurrence and normalization once coefficients are supplied

The all-index boundary postulate has a useful exact algebraic consequence inside the already-truncated piecewise diffusion model. Assume the functions \(m(q),B(q),f(q)\), the element boundaries \(q_n\), \(\tau>0\), and the all-index version of (A4) are specified. On each element, assume \(B>0\), \(m/B\) is integrable there, and choose a reference point \(q_{*,n}\) within that element; do not continue an integral across a boundary where the coefficients may jump. The zero-current interior ODE gives
\[
W_n(q)=C_n\rho_n(q),\qquad
\rho_n(q)=\frac1{B(q)}\exp\!\left(\int_{q_{*,n}}^q\frac{2m(s)}{B(s)}\,ds\right),\qquad
Z_n=\int_{q_n}^{q_{n+1}}\rho_n(q)\,dq.
\]
Require each \(Z_n\) finite and strictly positive, both one-sided traces finite and positive, and the displayed denominator finite and nonzero. Substituting \(W_{n-1}=C_{n-1}\rho_{n-1}\) and \(W_n=C_n\rho_n\) into (A4), then solving for \(C_n\), yields
\[
C_n=C_{n-1}\,R_n,\qquad
R_n=\frac{\rho_{n-1}(q_n)}{\rho_n(q_n)\left[1+2\tau f(q_n)\,q_n'/B(q_n)\right]},\qquad q_n'=\frac{dq_n}{dn}.
\tag{A5}
\]
The factor \(2\tau f q_n'/B\) is dimensionless: \(B\) is an increment-square per interval, while \(\tau f q_n'\) is an increment-square under the correspondence approximation. If \(B(q_n)>0\), the traces are positive, and \(f(q_n)q_n'\ge0\), then \(R_n>0\) and the recurrence fixes every \(C_n\) from \(C_0\):
\[
C_n=C_0\prod_{j=1}^{n}R_j.
\]
The cell probabilities are \(w_n=C_nZ_n\). For the prescribed interior ODEs and boundary matching law (A4), a positive piecewise density can be normalized if and only if
\[
\mathcal Z:=\sum_{n\ge0}Z_n\prod_{j=1}^{n}R_j<\infty,
\]
where the empty product at \(n=0\) is one; in that case \(C_0=1/\mathcal Z\) is the unique normalizing scale. This criterion concerns only the piecewise stationary boundary-value problem with the stipulated cell interiors and matching law. Outer-end no-flux and any additional source/sink or jump conditions must still be imposed and checked before it defines a global stationary process. This is a direct recurrence and summability test, not a proof that Planck’s unspecified coefficients satisfy it. The all-index boundary relation is still his extrapolated hypothesis, and neither it nor normalizability proves dynamical convergence from arbitrary initial data.

There is a useful coordinate-covariance check on the classical term within the retained second-order expansion. For a smooth increasing nonlinear reparametrization \(Q=Q(q)\), the increment moments transform, to this order, as \(m_Q=Q\prime m+\tfrac12Q\prime\prime B\) and \(B_Q=(Q\prime)^2B\); omitted third and higher increment moments can contribute beyond this approximation. A small deterministic decrement transforms as \(f_Q=Q\prime f\) at first order. The density is \(W_Q=W_q/Q\prime\), so cell probability is invariant, \(W_Q\,dQ=W_q\,dq\), and the aggregate decrement \(\tau\int W_Q f_Q\,dQ\) transforms as a decrement in \(Q\). At the retained order, the local high-index expression \(Wf(dq_n/dn)\) and boundary flux \(B\Delta W\) acquire the same factor \(Q\prime\). This is the precise local, small-increment reading of Planck’s statement that (25a) is invariant in form under a change of state parameter; it is not exact covariance for finite jumps.

## What is and is not established

1. The source defines a normalized continuous density and normalized element populations. Point density values are not cell probabilities.
2. The interior ODE solution follows from the second-order, zero-current approximation under \(B>0\) and regularity assumptions. It is not an exact finite-jump result.
3. Equation (26) follows as a high-index correspondence match under the narrow-cell approximation, then is explicitly extrapolated to all \(n\) by Planck as a hypothesis.
4. The p.335 prose/equation does not define \(s_n\) consistently enough to identify its sum as either a probability or an ordinary count. The dimensional ambiguity is preserved above.
5. The paper does not provide the specific (m\(q\)), (B\(q\)), (f\(q\)), or a complete boundary prescription here. Therefore this note does not claim a unique normalized stationary distribution, a general entropy theorem, or convergence of dynamics.

## Remaining checks

- Independently compare the typeset source equations (10), (11), (17), and (22)–(26) with the page images, particularly the normalization and the source’s use of \(N\), \(\tau\), and \(s_n\).
- Obtain Terra’s bounded review of this reconstruction. Keep its verdict scoped to the equations and assumptions above.
- If the chapter later calls these cells “action cells,” cite and inspect the separate source that fixes \(q_n=nh\); do not attribute that quantization rule to this 1917 note.
