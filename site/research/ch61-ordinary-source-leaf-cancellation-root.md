# Ordinary-source leaves in the Ward recursion: cancellation ledger

Root proof audit. This makes the missing ordinary-source calculation explicit. It uses the exact linear-insertion normalization of ch61-linear-insertion-root.md and the recursive MWI definition in the causal construction. The locality and joint-scaling statements of that construction remain separately auditable analytic inputs.

## Ordered inputs and the three exhaustive cases

Construct the MWI recursion for transformations of BOTH parities σ=0,1, with |Q^A|=ε_A+σ, not only for odd BRST transformations. This is necessary because differentiating an odd transformation with respect to an odd field produces an even one. The recursion is linear in each homogeneous Q; the parameter carrying that variation has parity σ. BRST is the σ=1 case.

Introduce an ordinary source as the even input J_B(x)q^B(x), with J_B on the left and |J_B|=|q^B|=ε_B. Keep J external: it is never a contraction slot. Mark this occurrence in every term of the recursive MWI. It contains exactly one field slot. Each Wick contraction pattern therefore falls into exactly one of:

(U) the marked field is unpaired;
(N) it pairs with a slot other than the distinguished free Euler factor;
(E) it pairs with that Euler factor.

There cannot be two edges on the marked slot. A self-contraction is impossible for a one-slot input. The same division applies if other ordinary-source inputs occur.

## Case U

Removing the unpaired occurrence leaves precisely the lower-input recursive MWI expression, multiplied by the residual symbol J_B q^B. The recursive subtraction inserts the already constructed lower anomaly with that same spectator. It uses the same kernel because the extension label depends on contracted slots, not spectators. These terms cancel before any new extension is chosen.

## Case N

Removing the marked occurrence and its edge leaves a lower kernel with one field slot differentiated. Its coefficient is a derivative of C_F(x-y_j). Removing a field slot from an ordered Wick monomial gives its LEFT field derivative; the sign of moving the marked slot to that location is retained in both terms being compared.

Apply the left field derivative to the complete lower MWI recursion. Differentiation of its first two terms acts on every ordinary input and on Q. Differentiation of the classical variation term Q δL/δq acts on Q and on δL/δq. Differentiation of each inserted lower anomaly acts on that same inserted polynomial. Derivatives of the linear Euler factor in the first two terms cancel each other: its derivative is the same c-number free operator, with the same undifferentiated Q insertion. Thus the differentiated identity is exactly the sum of all lower recursions with a removed slot, including the differentiated anomaly.

The marked-edge contributions are this differentiated lower identity multiplied by the common propagator edge. The lower-anomaly insertion subtraction contains its differentiated-anomaly term with the opposite sign. Consequently the whole case N cancels. This operation takes place on globally defined leaf products, so it introduces no diagonal-extension ambiguity at x.

## Case E and its ghost sign

Normalize the ordered propagator by the free Euler contact

    C_F(E_A(y),q^B(x)) = i hbar δ_A^B δ(y-x).

Reversing the two field slots gives

    C_F(q^B(x),E_A(y))
      =(-1)^ε_A i hbar δ_A^B δ(y-x).

The factor Q^A has parity ε_A+σ. Moving E_A past Q^A gives (-1)^{ε_A(ε_A+σ)}. Combined with the reversed-contraction sign (-1)^ε_A, the result is (-1)^{σε_A}. Thus contracting the marked field in the order J_B q^B Q^A E_A leaves, for BRST (σ=1),

    i hbar (-1)^ε_A J_A Q^A δ(y-x).

The i hbar is cancelled by the common interaction-expansion factor in the Ward recursion. The remaining sign and polynomial are precisely the localized classical variation

    δ_Q(J_A q^A)=(-1)^ε_A J_A Q^A.

That term is already subtracted explicitly in the MWI recursion. For general σ the same computation gives (-1)^{σε_A}J_AQ^A, exactly the sign obtained by moving the parity-σ variation parameter through J_A. The cancellation therefore holds for both parities of transformations, even fields and odd ghosts. This closes the parity change needed in case N. Derivative versions follow by differentiating the same contact delta; derivatives of the ordinary source or localization function remain the corresponding contact derivatives, not discarded boundary terms.

## Why no unexamined fourth contact may be added

The leaf-normalization rule defines these kernels by the product of a propagator distribution and an extended lower kernel, not by an independently adjustable extension of the full marked graph. Therefore a new local normalization at the ordinary-source leaf is not part of the prescription. If one permits such an extra normalization, the conclusion below does not follow automatically.

Removing several ordinary-source leaves in either order gives the same product: their leaf coordinates are independent, and their global products satisfy the same wavefront criterion. Graded permutation signs are the signs of the same slot permutation in both removal orders. Euler contacts on two leaves are products of independent relative-coordinate deltas; they do not multiply two distributions in the same independent normal variable.

## Consequence and scope

Cases U,N,E exhaust every marked pattern. After the lower-anomaly subtractions and the explicit classical ordinary-source variation, the new anomaly coefficient with an ordinary-source leaf is zero in this prescription. Hence the combined remaining local anomaly insertion depends on physical fields, K,L and the specified auxiliary contacts, but not on J.

The graded Legendre proof in ch61-graded-ward-legendre-root.md then maps the Ward identity into S(Gamma)=Gamma_V(A). Formal triangularity supplies first-breaking locality once the causal construction's local anomaly and scaling statements have been verified in this common prescription.

This is a cancellation proof in a specified leaf-normalized Ward recursion. It is not a proof that an arbitrary prescription has the same normalization, nor that the causal and B12 schemes agree. The global auxiliary Gaussian contacts still have to be included consistently; replacing b by a new propagating scalar would change the theorem.
