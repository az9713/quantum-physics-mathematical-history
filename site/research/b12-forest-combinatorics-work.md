# Finite forest recursion: working derivation

Let P be a finite collection of proper subgraphs, with compatibility defined as disjointness or strict containment. A forest F is a compatible subset. For each γ, let P(γ) be those members of P strictly contained in γ. Assume formal operators associated with disjoint subgraphs commute; nested operations have the inner subgraph applied first. These are algebraic assumptions, not convergence statements.

Define `Z(S)` as the sum of operator words over all forests with members in a finite collection S, with a minus sign for every member; the empty word is 1. Every forest has a unique set A of maximal elements, and A is pairwise disjoint. All nonmaximal elements lie under exactly one member γ of A. Thus, with nested operations acting from right to left,

`Z(S) = sum_{A subset S, pairwise disjoint} product_{γ in A} [ -t_γ Z(S(γ)) ]`.

Here `S(γ)` denotes the members of S strictly inside γ, and the empty product is 1. Proof: expand each `Z(S(γ))`; by induction on |S| each term chooses exactly one forest inside γ. Their union with A is a forest, and the maximal-element decomposition is unique. The products associated with distinct γ commute by the stated disjointness assumption. Conversely every forest occurs exactly once. For two overlapping members with no containment, A can contain at most one, giving `1-t_1-t_2`. For two nested members it gives `1-t_outer-t_inner+t_outer t_inner`. Graphs with further divergent subgraphs require all their compatible choices; this recurrence is finite and contains no assertion about momentum routing or a regulator limit.

To upgrade this identity to a BPHZ theorem one must define the Taylor operation on subgraph external momenta, show the abstract nesting and disjoint commutation assumptions match that definition, establish sector estimates uniform in the removal parameter for all forests, handle massless/exceptional-momentum infrared behavior, and then prove locality of integrated counterterms. QAP for symmetry variations is a further statement, not a consequence of the finite identity alone. The author has not established those steps here.
