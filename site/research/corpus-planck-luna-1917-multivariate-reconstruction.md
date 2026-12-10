# Planck 1917, §§12–15: multivariate diffusion and local zero-current conditions

Status: author reconstruction from inspected original page images, bounded to equations (27)–(35), printed pp.337–341. It is not a claim that Planck's finite-step jump model is exactly an Itô diffusion or that his stationary laws are globally unique.

## Source boundary

Max Planck, “Über einen Satz der statistischen Dynamik und seine Erweiterung in der Quantentheorie,” *Sitzungsberichte der Königlich Preussischen Akademie der Wissenschaften zu Berlin* (1917 I), pp.324–341. The local official scan is `corpus-planck-luna-1917-sitzungsberichte.pdf`, SHA-256 `1897AADC0ED81BF9124058685EEB7C6065AFA07639FD27327E434E2618077F9A`; all eighteen article page images were inspected. The present reconstruction visually rechecks pp.337–341 (page images ending `p377.png`–`p381.png`) and equations (27)–(35).

Printed p.337 (§11) says a radiation field determines classical small-increment moments and a stationary density within each element domain; constants are set by the quantum boundary condition. Planck says he had shown the black-body result for linear oscillators and for rotating electric dipoles with fixed axes, and defers the free-axis rotor. This is his bounded historical claim, not a proof supplied by this reconstruction.

## Variables, density, and increment law: equations (27)–(31)

Let (x=(q,u)) range over the positive parameter domain (Omega=(0,infty)^2), and let (W(q,u,t)) be a normalized density:

\[
\int_\Omega W(q,u,t)\,dq\,du=1.\tag{L17.1}
\]

Planck's count in a cell \(dq\,du\) is \(NW(q,u)\,dq\,du\), his (27)–(28). In an interval of duration \(\tau\), an external disturbance gives a point at \(x\) a random displacement \(\delta=(r,v)\), with conditional density \(\phi_x(r,v)\) normalized over the allowed increments \([-R,R]\times[-V,V]\), equations (29)–(30). He assumes \(R\ll q\), \(V\ll u\) (31), and differentiability of \(\phi_x\) in the base state. The source says \(\phi\) falls rapidly with increment size. These are local expansion assumptions; no boundary behavior at \(q=0\) or \(u=0\) follows from them.

Define the first conditional moments and raw second moments, in the notation of the source:

\[
M_q=\mathbb E[r\mid x],\quad M_u=\mathbb E[v\mid x],\quad
C_{qq}=\mathbb E[r^2\mid x],\quad C_{qu}=\mathbb E[rv\mid x],\quad C_{uu}=\mathbb E[v^2\mid x].\tag{L17.2}
\]

The raw second-moment matrix \(C(x)\) is positive semidefinite because \(z^{\mathsf T}Cz=\mathbb E[(z\cdot\delta)^2]\ge0\) for every vector \(z\). It is not the centered covariance unless the increment mean vanishes. In particular, \(C_{qu}\) is a genuine shared-increment term; it is not generally zero merely because \(q\) and \(u\) are independent state coordinates.

## Master balance and equation (32)

The one-step balance is obtained by counting points that begin at \(x-\delta\) and arrive in the cell around \(x\):

\[
W(x,t+\tau)=\int W(x-\delta,t)\,\phi_{x-\delta}(\delta)\,d\delta.\tag{L17.3}
\]

Expand the product about \(x\) through second order in \(\delta\). Taylor's formula gives

\[
W(x-\delta)\phi_{x-\delta}(\delta)=W\phi_x-\partial_i(W\phi_x)\delta_i+
\tfrac12\partial_i\partial_j(W\phi_x)\delta_i\delta_j+R_3.
\]

Integrating over the joint increment distribution, using its normalization, subtracting \(W(x,t)\), and dividing by \(\tau\) yields

\[
\frac{W(x,t+\tau)-W(x,t)}{\tau}=-\partial_q(Wa_q)-\partial_u(Wa_u)
+\tfrac12\partial_q^2(WB_{qq})+\partial_q\partial_u(WB_{qu})
+\tfrac12\partial_u^2(WB_{uu})+\mathcal R_3.\tag{L17.4}
\]

where \(a_i=M_i/\tau\), \(B_{ij}=C_{ij}/\tau\) and \(\mathcal R_3\) is the third-and-higher-order spatial remainder. Replacing the finite difference on the left by \(\partial_tW\) adds a separate temporal approximation or limit \(\tau\to0\); it is not part of the spatial remainder. Planck's equation (32) writes \(\tau\,\partial_tW\) on the left, thereby approximating the finite difference through first order in time; he supplies no separate temporal-limit proof. Its first-moment coefficients are \(\bar r,\bar v\), its raw second moments are \(\overline{r^2},\overline{rv},\overline{v^2}\), and the mixed derivative has coefficient one. That coefficient is required: in Einstein/Itô notation the two symmetric off-diagonal terms each carry \(1/2\), and sum to \(\partial_q\partial_u(WB_{qu})\), including derivatives of the state-dependent moment.

For a controlled diffusion limit, the remainder vanishes if the increments shrink, the first and raw second moments divided by \(\tau\) converge locally uniformly to finite coefficients, the third absolute moment divided by \(\tau\) tends to zero, and sufficient smoothness/tightness holds. Planck states small displacements and truncates; he does not prove convergence of a family of jump processes under this modern package. The chapter's modern weak-generator proof supplies that conditional theorem separately.

## Stationarity is weaker than zero current

Writing (32) in conservation form gives current components

\[
J_q=Wa_q-\tfrac12\partial_q(WB_{qq})-\tfrac12\partial_u(WB_{qu}),\quad
J_u=Wa_u-\tfrac12\partial_q(WB_{qu})-\tfrac12\partial_u(WB_{uu}),
\qquad \partial_tW=-\partial_qJ_q-\partial_uJ_u.\tag{L17.5}
\]

Thus stationarity requires only \(\partial_qJ_q+\partial_uJ_u=0\); nonzero circulating currents are possible. Planck explicitly notes on printed p.339 that stationary local density can support cyclic one-sided flows, while thermodynamic-statistical equilibrium seems not to. “Seems not” motivates his additional no-current construction; it is not an implication of stationarity alone.

## Pairwise exchange and equation (33)

Planck's no-current condition assumes each pair of small cells sends equal numbers of systems to one another. In the transition notation this is local detailed balance

\[
W(x)\phi_x(\delta)=W(x+\delta)\phi_{x+\delta}(-\delta).\tag{L17.6}
\]

Expand the right side in the small displacement and multiply by \(\delta_i\), then integrate over the full inversion-symmetric increment domain. Under \(\delta\mapsto-\delta\), the zeroth-order reversed odd moment becomes \(-M_i\), while the first-order term gives \(C_{ij}\); no evenness assumption on the entire increment law is needed for this derivation. This yields the same second-order relation as Planck's (33). Planck's half-domain calculation additionally replaces the reversed kernel by the forward one in the differentiated second-moment term, using his stated near-reversal approximation. Retaining the odd first moment is essential; symmetrizing the full kernel would erase drift. For \(i\in\{q,u\}\):

\[
W M_i=\tfrac12\sum_{j\in\{q,u\}}\partial_j(WC_{ij})+\mathcal R_i.\tag{L17.7}
\]

Neglecting the same higher-order terms as in (32), this is Planck's equation (33):

\[
W\bar r=\tfrac12\partial_q(W\overline{r^2})+\tfrac12\partial_u(W\overline{rv}),\qquad
W\bar v=\tfrac12\partial_q(W\overline{rv})+\tfrac12\partial_u(W\overline{v^2}).\tag{L17.8}
\]

Summing the derivatives of (33) gives (32) equal to zero, so it is sufficient for stationarity. In the retained second-order model the componentwise equations impose zero current and are the local necessary-and-sufficient no-current conditions. They are not exact sufficient conditions for the original finite-jump process because the omitted terms and boundary conditions can matter. The modern full-domain expansion above needs pairwise reciprocity and a symmetric increment domain; it does not require an even increment law.

## (d) coordinates and equations (34)–(35)

For \(x=(q_1,\ldots,q_d)\), let \(a_i\) be the mean random displacement per time and \(B_{ij}=B_{ji}\) the raw second moment per time. The second-order equation (34) is

\[
\partial_tW=-\sum_i\partial_i(Wa_i)+\tfrac12\sum_{i,j}\partial_i\partial_j(WB_{ij}).\tag{L17.9}
\]

The corresponding no-current component conditions (35) are

\[
Wa_i=\tfrac12\sum_j\partial_j(WB_{ij}),\qquad i=1,\ldots,d.\tag{L17.10}
\]

The sum over ordered pairs \((i,j)\) in (34) contains both cross terms; symmetry \(B_{ij}=B_{ji}\) makes each distinct mixed derivative carry net coefficient one. This matches the explicit \(q,u\) case above. If a regular drift \(c_i\) per unit time is added to the random increments, Planck's (35) adds \(Wc_i\) to the left side of the corresponding zero-current equation and leaves its diffusion right side unchanged (printed p.341; his reference is §7/(17)).

## Limits and source claims

1. Equations (27)–(35) give local density evolution and local zero-current conditions within Planck's small-increment expansion. They do not supply normalization-compatible boundary conditions at singular surfaces, global existence, uniqueness of a stationary density, or convergence toward equilibrium.
2. The no-current relations are stronger than the stationary continuity equation. They derive from pairwise reciprocity and a second-order expansion, not from stationarity by itself. The modern full-domain derivation above avoids an even-kernel assumption; Planck's source derivation uses the stated near-reversal replacement in its half-domain manipulation.
3. Planck ends §15 by saying the formulas' application to quantum theory at boundaries between element domains should be left for later. Do not attribute a completed multivariate quantum-boundary construction to (27)–(35).
4. The chapter's Itô proposition is an independently stated modern theorem. Identifying it with the second-order part of Planck's expansion requires the explicit moment scaling and regularity package stated here; this is a bounded correspondence, not proof of Planck's exact finite-step approximation.
