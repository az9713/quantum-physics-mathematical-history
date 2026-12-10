# C61 derivative-free scalar invariant sector — Luna independent check

## Exact work note

Reviewed `book/research/ch61-scalar-invariants-terra-work.md`, SHA-256 `6e78e4ec7a0a226f4f8b6322ae47b5195c0def4fe4bd3809045b4faf9bd38815`.

## Check

The restricted (H^0(s)) classification is correct under its stated algebra. With only nonnegative-ghost-number generators, a ghost-number-zero polynomial has no ghosts and there are no ghost-number-minus-one polynomials to generate exact terms. Closure is therefore precisely invariance under the infinitesimal SU(2) action; since SU(2) is connected, it is equivalent to invariance under the group.

For (\Phi=(z_1,z_2)\ne0), the given matrix
\[
U=\frac1r\begin{pmatrix}\bar z_1&\bar z_2\\-z_2&z_1\end{pmatrix},\qquad r^2=|z_1|^2+|z_2|^2,
\]
has (U^\dagger U=I), determinant one, and maps \(\Phi\) to ((r,0)). This proves transitivity on spheres. Restricting an invariant polynomial to ((r,0)) gives a polynomial (p(r)); the central element (-I\in SU(2)) forces (p(-r)=p(r)), so (p(r)=P(r^2)). Transitivity then gives (f(\Phi)=P(\Phi^\dagger\Phi)) away from zero, and polynomial continuity supplies zero. The converse is immediate. The dimension-four truncation is the powers zero through two.

The shifted-field statement is valid as a change of polynomial coordinates provided the full transformed BRST differential is retained, as the note explicitly says. It does not authorize retaining only a linearized transformation.

## Bounded verdict

PASS for ordinary (H^0(s)) in this derivative-free minimal scalar/ghost algebra and the stated dimension bound. The exclusions are material and correctly stated: this does not classify derivative/vector/source sectors or (H^0(s|d)), impose equation-of-motion equivalence, prove gauge-fixing stability, or establish anomaly absence/all-orders renormalization. No original-source claim is assessed here.
