# C61 example: a source insertion through a nested B12 quotient

## Purpose and limits

This note makes the fixed-cutoff source-locality argument concrete on a nested two-loop graph. It is conditional on B12's exact fixed-original-α, complete-boundary, inside-first forest convention and its positive-mass local-polynomial graph hypotheses. It proves locality only of the specified Taylor coefficients. The uncontracted outer graph kernel remains momentum-dependent and generally nonlocal. This is not a QAP, a statement about the δ→0 limit of each separate coefficient, or equivalence to conventional BPHZ subtraction.

## The graph

Use the ξ=1 C61 model after Euclidean continuation, so W, χ, h, and ghost denominators have positive masses. The source-left extended action contains

\[
V_K(x)=g\,K_{W\mu}^a(x)\epsilon^{abc}W^{b\mu}(x)c^c(x)
\]

from `K_W sW`. The Faddeev–Popov term contains the ordinary cubic vertex

\[
V_{\bar c W c}(x)=-g\,\bar c^a(x)\epsilon^{abc}\partial_\mu\bigl(W^{b\mu}(x)c^c(x)\bigr),
\]

before integration by parts. Form an outer one-loop skeleton with one `V_K` and one `V_bar c W c`: contract the ghost from `V_K` with the antighost at `V_bar c W c`, contract one W leg between the vertices, and leave the second ghost leg of `V_bar c W c` external. The two internal paths between the vertices make the skeleton 1PI. Its boundary consists of source momentum `r` entering K and external ghost momentum `p`, with `r+p=0`.

Replace the internal W line by a W self-energy subgraph H made from two `W h chi` cubic vertices joined by one h and one χ line. These derivative cubic vertices occur in `|D Phi|^2`; at ξ=1 the h and chi lines have masses `m_h>0` and `M>0`. H is a proper one-loop 1PI subgraph with two external W ports of momenta `q,-q`. In the full graph, `q` is an affine linear combination of outer cycle momentum `k` and the source/external boundary momentum, for example `q=-k-r` under one consistent orientation. The complete H boundary is its pair of W momenta, represented by the single independent coordinate q.

The decorated graph is connected and 1PI: the outer ghost path and the W path remain distinct routes between the K and ghost vertices, and the two scalar lines of H form the loop between H's W attachment points. Its loop number is two. For H, `L_H=1`, `I_H=2`, and each cubic vertex has numerator degree one, so its superficial Taylor degree is

\[
\omega(H)=4L_H-2I_H+\sum_{v\in H}d_v=4-4+1+1=2.
\]

For the full decorated graph, `L_G=2`, `I_G=5`, and the three derivative cubic vertices (the two `W h chi` vertices and the ordinary ghost vertex) contribute total numerator degree three; the K vertex has degree zero. Thus its superficial degree is `omega(G)=4(2)-2(5)+3=1`. Besides H, there are two proper cycle subgraphs: each uses the outer ghost edge, both W segments, and exactly one of the two scalar edges h or chi. Each has `L=1`, `I=4`, and three derivative cubic vertices, hence `omega=4-8+3=-1`; neither requires a Taylor subtraction. For this graph with zero auxiliary oversubtraction labels, H is the only proper divergent part, and the whole graph is also divergent. The inner-first B12 forest operation therefore has the nested structure `(1-t_G^1)(1-t_H^2)`. This enumeration retains the two convergent 1PI cycles rather than implicitly claiming they are absent.
## Contract H before differentiating the parent

At fixed proper times with every `alpha_e>=delta>0`, the H kernel `K_H^{ab,mu nu}(q;alpha)` is smooth in its complete boundary momentum q. Its B12 Taylor polynomial through the required order (here degree two) is

\[
t_H^2K_H(q;\alpha)=\sum_{|\gamma|\le 2}\frac{q^\gamma}{\gamma!}\,\partial_q^\gamma K_H(0;\alpha).
\]

Each coefficient is independent of q. With covariant Lorentz/color normalization of the summed coefficient, Lorentz and adjoint invariance restrict the possible rank-two tensor structures to combinations of `delta^ab delta_mu_nu`, `delta^ab q^2 delta_mu_nu`, and `delta^ab q_mu q_nu`; the graphwise locality conclusion itself only needs the finite polynomial statement and does not assume that a symmetry-preserving forest regulator enforces these restrictions. Inverse Fourier transformation makes this Taylor vertex a finite sum of local two-point W insertions at the H contraction point.

Now glue this local polynomial into the outer quotient. Since `q=A k+B r` for fixed routing matrices A and B (in the example, `A=-1` and `B=-1`), an outer derivative with respect to r acts on the composed polynomial by the full chain rule:

\[
\partial_{r_\mu}\!\left[(t_H^2K_H)(A k+B r)\,K_{G/H}(k,r)\right]
=B_{\nu\mu}(\partial_{q_\nu}t_H^2K_H)(A k+B r)K_{G/H}
+(t_H^2K_H)(A k+B r)\partial_{r_\mu}K_{G/H}.
\]

Thus the child Taylor coefficient becomes another polynomial vertex in the quotient; no child boundary variable is frozen before the parent derivative. The source factor K remains attached to exactly one vertex and has no propagator. These facts are the concrete instance of the source-aware quotient chain rule in `ch61-source-insertion-locality.md`.

## What becomes local, and what does not

The inner Taylor coefficient `t_H^2 K_H` is a local W two-point insertion. After gluing, the rest of the outer quotient still contains its W and ghost propagators and its remaining loop integration; its un-subtracted momentum dependence is not a local source functional. If the complete outer graph is itself subject to a B12 Taylor operation, that operation must use the full source/field boundary momenta `r,p` subject to `r+p=0` (choose `r` as the independent coordinate), not just the external ghost momentum while treating r as a hidden spectator. The resulting outer Taylor coefficient is a polynomial in the remaining independent boundary momentum and source momentum. Its inverse Fourier transform is local at the marked source vertex, with the original K/ghost Grassmann order preserved.

The forest contribution is the compatible inner-first combination of these Taylor operations and their remainders, not the isolated divergent raw H or G integrand. Individual unassembled forest summands need not be convergent. B12's aligned quotient/inside-coefficient induction is what controls their assembled combinations. This example therefore exhibits the mechanism but does not replace B12's convergence theorem or extend it beyond the stated fixed graph and regulator.

## Verification status

- Exact target graph: one K_W source vertex, one ordinary ghost-W vertex, a two-edge W/ghost outer loop, and a nested h-χ W self-energy insertion.
- H has two complete-boundary W ports and Taylor degree two; its contraction is a local polynomial insertion.
- The parent momentum derivative acts on both the composed child polynomial and the quotient kernel.
- Only the complete-boundary Taylor coefficient is called local in the source; the remaining quotient kernel is explicitly retained as nonlocal.
- No QAP, separate coefficientwise cutoff limit, regulator symmetry, or BPHZ-scheme equivalence is claimed.
