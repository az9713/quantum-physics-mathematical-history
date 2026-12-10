# Linear-field insertions in the causal construction

Root proof. This closes a specific normalization construction, not the entire nonlinear Master Ward Identity.

## Distribution product

Let x be the coordinate of an additional linear field input and let t(y_1,...,y_n) be an already defined numerical Wick kernel. A contraction joining x to y_j contributes

    C_F(x-y_j) t(y_1,...,y_n)

or derivatives of that expression, where C_F includes the contraction normalization i hbar and its finite species indices. This product exists on the full configuration space. A nonzero wavefront covector of C_F(x-y_j) has x-component k≠0 and y_j-component -k. A wavefront covector of the pullback of t has x-component zero. Their sum cannot vanish: its x-component would first force k=0. This also applies at x=y_j, where the propagator has its larger diagonal wavefront fiber. Derivatives do not enlarge that wavefront set. Thus Hörmander's product criterion holds without a new diagonal extension.

This argument is special to a leaf coordinate appearing in only one contraction. It does not authorize arbitrary products of internal singular kernels.

## Exact Wick rule

Take the linear input q^B(x) first and homogeneous polynomial inputs F_1,...,F_n in the displayed order. Its time-ordered Wick expansion has only two kinds of terms:

1. q^B is uncontracted. Multiply each residual Wick monomial of T_n by q^B using the ordinary graded Wick-symbol product.
2. q^B contracts with one jet ∂^α q^C at some input j. Multiply the lower kernel by ∂_(y_j)^α C_F^{BC}(x-y_j), replace F_j by its left derivative with respect to that jet, and use the sign of moving the first odd input past the earlier homogeneous inputs. The remaining slot permutations are exactly those in the lower Wick expansion.

There is no third case because the input contains only one field occurrence. Every lower coefficient has already been extended. The product lemma above defines every term globally, so this rule defines the linear-input products without new normalization constants. It coincides with causal factorization off the diagonals because it is precisely its finite graded Wick expansion there. It preserves graded symmetry by relabeling the distinguished slot and preserves field independence by the ordinary graded Leibniz rule.

For an input ∂^β q^B(x), DEFINE its insertion by ∂_x^β of this rule. Then the action Ward identity holds whenever the distinguished input is linear, including all the derivatives required for its free Euler operator. This restricted statement does not impose an action Ward identity on every nonlinear composite input.

## Degree bound

For this degree statement assume the lower kernels have the uniform microlocal seminorm bounds required in the candidate causal construction; an individual scaling-degree bound alone is insufficient to control an arbitrary product. At a total collision, contracting the linear field with a jet of dimension 1+|α| removes that jet from F_j, while its propagator derivative contributes scaling degree at most 2+|α|. The net increase relative to F_j is

    -(1+|α|)+(2+|α|)=1,

exactly the dimension of the added linear input. An extra β derivatives raises both sides by |β|. The argument uses the already controlled lower kernel and the globally defined leaf product; it introduces no independent overlapping counterterm.

For collision strata in which the leaf and its neighbor do not both collapse, retain the quotient variables. The map (a,u) -> a+εu is a uniformly nondegenerate submersion for ε in [0,1], since its derivative in a is the identity. A fixed propagator pulls back continuously along this compact family of submersions, with the induced common wavefront cone. This gives the relevant distribution-valued degree-zero statement; it is not an assertion that a propagator evaluated at a fixed null quotient separation is a uniformly bounded ordinary function.

## Free equation-of-motion contacts

Let E_A=K_AB q^B be the linear free Euler operator and normalize the contraction matrix by K_AC C_F^{CB}=i hbar δ_A^B δ. Apply K at the distinguished input to the leaf rule. On its uncontracted term this gives the uncontracted Wick symbol E_A times the lower product. On a contracted term it gives i hbar times the derivative of δ(x-y_j), multiplying the lower product with that jet removed, with exactly the same slot sign. There are no other terms because K acts in x and the lower product is x-independent.

This proves the linear Schwinger–Dyson contact identity in this normalization. Odd species use the ordered graded contraction matrix; they do not use an unsigned scalar contraction copied from the even sector. The species-dependent K and its graded inverse must be specified before applying this formula to the auxiliary sector.

For C61 the propagating massive multiplet has this matrix inverse after the stated Gaussian reduction of b. Retained b contacts are governed by that separate Gaussian identity. The argument does not promote b to an additional propagating field.

## Remaining nonlinear step

This construction supplies linear insertions and their Euler contacts. To infer the source-independent local BRST anomaly used by the Legendre proof, one must still carry these identities through the nonlinear MWI recursion and show that all ordinary-J leaf terms cancel against the corresponding source/current insertions. That cancellation is not a consequence of the product-existence lemma alone.
