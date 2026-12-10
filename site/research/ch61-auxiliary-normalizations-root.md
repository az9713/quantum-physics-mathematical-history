# Auxiliary equations and compatible minimal counterterms

Root derivation for the linear gauge F=∂·W+ξMχ, with b retained. It isolates the normalization identities needed to choose cohomology primitives without changing the gauge.

## 1. The linear auxiliary equation

The action depends on b only through ∫(bF+ξb²/2). Add the ordinary source J_b b. Completing the square pointwise gives

    b = -(F+J_b)/ξ

for the conditional Gaussian mean, with covariance i hbar δ/ξ. F is linear in W,χ, so <F>=F(<W>,<χ>). Therefore

    J_b=-F(φ)-ξb.

Since b is even, the Legendre convention gives Gamma_b=-J_b=F(φ)+ξb. This is exact in a prescription which retains the defining auxiliary Gaussian identity. It is not a saddle-point approximation.

No independent propagating b modes are introduced. Products with several b insertions follow by Gaussian differentiation and include their local contact terms.

## 2. Antighost dependence

After integration by parts, the antighost/source part of the classical action is

    (K_W+∂bar-c)sW + (K_χ-ξM bar-c)sχ + other minimal sources.

Define hat-K_W=K_W+∂bar-c and hat-K_χ=K_χ-ξM bar-c. Constant Berezin translation of bar-c, accompanied by opposite external-source shifts, has unit Jacobian. With the shared normalization of these source/current insertions, its linear Ward equation is

    G Gamma := Gamma_bar-c +∂_mu Gamma_KW_mu +ξM Gamma_Kχ=0.

The plus sign before ξM follows from the minus sign in hat-K_χ. The ordinary antighost source is odd: moving the odd translation parameter past it supplies the minus sign already accounted for in the graded Legendre transform.

This identity must use the same source/current prescription as the ordinary-source leaf identities. Its perturbative implementation can be checked on proper graphs rather than assumed for arbitrary composite-source prescriptions:

* Beyond the free quadratic action, there is no b interaction vertex, because F is linear. No positive-loop proper graph has an external b leg. Thus all loop corrections are b-independent.
* An external antighost in a loop correction comes from an interaction vertex -bar-c ∂sW-ξM bar-c sχ. Integrating its external derivative by parts replaces that vertex by exactly the K_W or K_χ source-current vertex, with coefficients +∂bar-c or -ξM bar-c. Its remaining propagating field slots and all internal contractions are unchanged.
* The pieces of sW or sχ linear in a propagating field generate source vertices of internal valence one. A connected graph with more than one vertex and such a source vertex has a bridge, so it is not proper. Those pieces contribute only their tree-level source terms, matching the free antighost quadratic terms already included.
* For nonlinear pieces, replacement of one external antighost slot by the corresponding source slot is a bijection of proper marked graphs. Repeat for every external antighost. Internal contracted antighost slots are unchanged. The graph's numerical kernel is unchanged; only its uncontracted polynomial label and the explicit external derivative change.

Use the common contracted-slot extension for these graph pairs. Since spectator/source labels are not independent extension labels, their local normalization constants are the same. Thus the bijection survives extension. At every loop order the dependence is through hat-K, plus the tree auxiliary terms. This realizes the antighost identity in this common prescription. Choosing unrelated source-current extensions would lose this argument.

## 3. Solving the two linear conditions

The auxiliary equation implies

    Gamma=∫(bF+ξb²/2)+Gamma_hat,

where Gamma_hat is independent of b. Change coordinates from (K,bar-c) to (hat-K,bar-c). The operator G is the derivative with respect to bar-c at fixed hat-K, so its kernel consists of Gamma_hat(φ,c,hat-K,L), modulo total derivatives.

For local densities the last statement is a variational one. If the Euler derivative in bar-c vanishes, scale bar-c and all its jets by t. Differentiating the density in t and integrating every derivative off δbar-c writes that derivative as bar-c times its Euler derivative plus a total divergence. Integrate t from zero to one. The Euler term vanishes, so the difference from its bar-c=0 representative is a total divergence. This proves the local-functional statement without discarding a nonzero Euler term.

## 4. Slavnov breaking transports into the minimal algebra

Restore the nonminimal term -bar-c* b and let T be the gauge-fermion canonical map already proved. For any Gamma satisfying the two identities,

    T^{-1}[Gamma-bar-c*_new b]
       =Gamma_hat(φ,c,K_old,L)-bar-c*_old b.

Indeed T^{-1} changes hat-K into K_old, while the transformed nonminimal term cancels bF+ξb²/2. Since Gamma_hat contains no nonminimal variables, its master bracket has no cross term with -bar-c* b. Hence

    S(Gamma)=T[ (Gamma_hat,Gamma_hat)_min /2 ].

The breaking therefore lies in the transported MINIMAL algebra; it is not an arbitrary nonminimal cocycle. If its first local coefficient Delta obeys B_Sigma Delta=0, then delta=T^{-1}Delta is a minimal relative cocycle. The reviewed finite minimal H¹ result supplies a minimal primitive C with delta=s_min C modulo d. Its transport TC cancels Delta while remaining b-independent and a function of hat-K. Thus it preserves the two homogeneous linear normalization identities.

For homogeneous counterterms these conditions are X_b=0 and GX=0, even though the full action obeys the inhomogeneous auxiliary equation. The invariant H⁰ representatives and the BRST-exact primitive can be selected in this minimal algebra and transported likewise.

## Boundary of the result

This proves compatibility of minimal counterterms with the stated auxiliary and antighost normalizations in the common graph/source prescription just described. The nonlinear MWI must use that same prescription, including its ordinary-source leaf contacts. This result does not independently establish the nonlinear anomaly's locality, remove global anomalies, or identify causal and B12 counterterms.
