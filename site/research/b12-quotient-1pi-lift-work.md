# Full-lift 1PI equivalence under contraction (working lemma)

Let s be a connected loop-bearing 1PI edge-subgraph of a finite multigraph G, so deletion of any edge of s leaves its incident vertices connected. Contract s to a single marked vertex v_s, retaining every edge outside s, with any newly formed loops or parallel edges. Let A be an edge subset of G\s whose quotient subgraph H' is connected, contains v_s among its incident vertices, and has at least one edge. Let H be the union of s and A in G. Then

`H' is 1PI  ⇔  H is 1PI`.

First H is connected: every quotient path from an A-edge to v_s lifts to an original walk, with its passages through v_s joined by paths in connected s. Suppose H' has no bridge. An edge e∈s lies on a cycle within s and hence is not a bridge of H. For e∈A, H'−e is connected; lifting its paths through v_s using s shows H−e connected. Thus H has no bridge. Conversely, if H has no bridge then H−e is connected for each e∈A; contraction of a connected graph remains connected, so H'−e is connected. This holds for self-loops and multiedges, and does not require choosing a simple cycle.

Consequently contraction gives a bijection between nonempty connected 1PI quotient edge-subgraphs incident to v_s and connected 1PI full-lift edge-subgraphs H⊃s, with the qualification that the trivial quotient consisting of v_s without selected edges is excluded. Subgraphs not incident to v_s are unaffected by the contraction. Together with `b12-contraction-degree-work.md`, a local insertion of degree d≤ω(s) then gives `ω_d(H/s)=ω(H)−ω(s)+d≤ω(H)` for these full lifts.

This lemma does **not** classify original subgraphs that overlap s without containing it: such a partial intersection is not a full lift and is the difficult forest-compatibility case. Nor does it prove closure of a particular family under prefix union/intersection, preservation of Taylor routing/operator order, or the decorated-sector estimate. It removes only the topological obstruction for genuine full lifts.
