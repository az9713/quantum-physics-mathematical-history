# First-breaking locality and the proper-insertion map

Root derivation. This removes an unnecessarily strong restoration hypothesis in the causal research route, once the off-shell graded insertion identity has been proved. It does not assume that identity without proof.

## Exact algebraic lemma

Let V be a graded vector space of off-shell functionals, possibly completed in interaction degree. Let

    P = id + sum_(k>=1) hbar^k P_k

be an even linear map on V[[hbar]]. Each coefficient at a fixed loop and interaction degree must be well defined. The P_k need not be local. For A=sum_(n>=0)hbar^n A_n, write G=P A. Coefficient extraction gives

    G_n=A_n+sum_(k=1)^n P_k A_(n-k).

If G_0,...,G_(r-1) vanish, induction gives A_0=G_0=0; assuming A_0,...,A_(n-1)=0, the displayed sum vanishes, so A_n=G_n=0. At order r the same formula gives G_r=A_r. This proves both implications:

    G=O(hbar^r) iff A=O(hbar^r),
    and, under that condition, [G]_r=[A]_r.

An explicit inverse is obtained recursively by P^{-1}=id+sum hbar^n Q_n, Q_n=-sum_(k=1)^n P_k Q_(n-k), Q_0=id. No analytic convergence is required: only finitely many terms contribute at fixed degree.

## Why the proper-insertion map starts with the identity

For one insertion F, P(F)=Gamma_V(F) is the sum of proper (one-particle-irreducible) graphs with one marked F vertex. Its tree term is exactly F. To prove this, a connected tree with two or more vertices has an edge, and every edge in a tree is a bridge: if deleting an edge left its endpoints connected, that alternative path together with the deleted edge would be a cycle. Deleting a bridge disconnects the graph, so no such tree is one-particle-irreducible. A self-contraction is a loop and belongs to positive loop order. The only remaining connected proper tree has a single vertex, the marked F vertex, with no internal edges. External K,L labels do not change this argument because they are not propagated or contracted.

Therefore P=id+O(hbar), also for an odd local insertion F. Koszul signs affect positive-loop coefficients but cannot change the unique one-vertex tree coefficient, which is one.

## Consequence for the combined BRST anomaly

Suppose a causal construction has established both:

1. a local combined insertion A(V) of ghost number one with the required degree bound; and
2. the OFF-SHELL identity S(Gamma)=Gamma_V(A(V)), with all component, source and auxiliary-contact signs fixed.

Then S(Gamma)=O(hbar^r) implies A(V)=O(hbar^r), and the first order-r Slavnov breaking equals the local A_r(V). It is not necessary to impose, separately, vanishing of every component Master-Ward anomaly map at lower orders. It is also not necessary to demand that the anomaly map vanish on every possible interaction if restoration has only been established for the selected localized interaction family.

The evaluated sum A(V) must vanish as an off-shell functional (and for the test functions used to localize the identity). A vacuum expectation, an on-shell matrix element, or its value at a single field configuration does not meet that hypothesis. Such evaluations are not injective. For example, F(phi)=phi is nonzero but F(0)=0; ordinary triangularity cannot reconstruct F from its value at zero.

Thus the older statement in b12-causal-qap-construction-luna-work.md that lower-order restoration of the off-shell Slavnov functional cannot imply lower-order vanishing of the combined insertion is too strong under its own proper-map premise. The actual remaining work is to establish that premise, locality and the normalization hypotheses in the same scheme. This lemma does not identify the causal and B12 prescriptions.
