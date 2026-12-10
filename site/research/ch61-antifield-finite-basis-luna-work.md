# C61 minimal-antifield finite source sector

## Scope and status

This note records an exact finite-dimensional enumeration of translation-invariant local polynomial forms (no explicit spacetime coordinates) in the minimal-antifield-containing sector of the selected four-dimensional SU(2) gauge theory with one real four-component Higgs doublet. It supplies a complete invariant basis for the source-bearing densities at cohomological dimension four and ghost numbers −1 through 2, the source-bearing vector currents at dimension three and ghost numbers 0 and 1, their total divergences, and the source-bearing parts of the minimal source-left BV differential.

The result is a bounded source-sector certificate. It is not a calculation of the full source-extended H⁰(s|d) or H¹(s|d): those require stacking these columns with the complete field-only density/current spaces and taking the combined kernels and images. In particular, this note does not close the relative Koszul–Tate/descent argument, prove a QAP, or establish an all-orders renormalization theorem.

## Model and grading

Use unshifted real components \(\phi_A\), \(A=0,1,2,3\), with adjoint \(W^a_\mu,c^a,K_W^{a\mu},L^a\) and scalar source \(K_{\phi A}\). The engineering dimensions and ghost numbers are

| Variable | Dimension | Ghost number | Parity |
|---|---:|---:|---|
| \(W,\phi\) | 1 | 0 | even |
| \(c\) | 0 | 1 | odd |
| \(K_W,K_\phi\) | 3 | −1 | odd |
| \(L\) | 4 | −2 | even |
| \(v\) | 1 | 0 | even parameter |

The potential coupling \(\lambda\) is dimensionless and is retained symbolically in the differential. The gauge coupling is restricted to \(g\ne0\); the displayed component computation uses the representative \(g=1\). No inverse power of \(v\), \(\lambda\), or a field is used. Since each minimal antifield costs at least three units of dimension, there can be at most one \(K\) or \(L\) in any dimension-four density. This reduces completeness to a finite list of single-source monomial blocks.

The component enumeration uses Euclideanized four-index tensors and the six infinitesimal \(\mathfrak{so}(4)\) rotations, together with the three \(\mathfrak{su}(2)\) generators. The connected Lorentz algebra and \(\mathfrak{so}(4)\) have isomorphic complexifications; this supports the corresponding complexified invariant multiplicities. Discrete parity restrictions or a choice to omit pseudoscalars are not silently imposed. The algebraic certificate is over exact rationals, not floating-point rank estimates. Its application to counterterms assumes a separately justified Lorentz-covariant Euclidean regulator/subtraction scheme; the calculation does not show that arbitrary noncovariant cocycles are harmless, nor prove covariance of a chosen regulator.

## Finite basis construction

`ch61-antifield-basis-luna.py` first enumerates component monomials in every possible dimension/ghost allocation for one differentiated or undifferentiated \(K_W\), \(K_\phi\), or \(L\), with the remaining dimension filled by the only possibilities: one \(W\), one \(\phi\), one derivative on a ghost, the parameter \(v\), or no additional dimension. Ghost factors are all distinct odd component jets, so a repeated identical odd jet vanishes and permutations are put in one canonical order with their Koszul sign. Each raw block is acted on by all internal and spacetime Lie-algebra generators; its invariant space is the exact nullspace of the stacked rational generator matrix.

This gives 41 raw density blocks. The complete nonzero invariant density multiplicities, grouped by total ghost number, are:

| Ghost number | Invariant block content | Dimension |
|---:|---|---:|
| −1 | \(K_W W\); four independent \(K_\phi\phi\) invariant pairings; \(Lc\) | 6 |
| 0 | \(K_W Wc\); \(K_W\partial c\); \((\partial\cdot K_W)c\); four \(K_\phi\phi c\) pairings; \(Lc^2\) | 8 |
| 1 | \(K_W Wc^2\); \(K_W c\partial c\); \((\partial\cdot K_W)c^2\); four \(K_\phi\phi c^2\) pairings | 7 |
| 2 | \(K_W Wc^3\); \(K_W c^2\partial c\); four \(K_\phi\phi c^3\) pairings | 6 |

Here \(c^2\) in an adjoint contraction denotes the adjoint component of the antisymmetric ghost product, and the table denotes representation/invariant blocks, not omitted numerical coefficients. The four scalar pairings are the full invariant bilinear multiplicity of the realified doublet representation; the certificate stores each exact component vector. Blocks listed with no invariant are also retained in the JSON record with their raw dimension, generator rank, and zero nullity. That matters for auditing completeness: absence is an exact kernel result, not a guess from a short list of contractions.

The source-bearing current basis has one column at ghost number zero, \(K_W^{a\mu}c^a\), and one at ghost number one, \(K_W^{a\mu}\epsilon^{abc}c^bc^c\); there is no source-bearing dimension-three vector at ghost number two. Scalar antifields cannot provide a free Lorentz index at this dimension. The total-divergence maps are exactly

| Current ghost number | Density ghost number | Coordinate vector of \(\partial_\mu j^\mu\) in the ordered density basis | Rank |
|---:|---:|---|---:|
| 0 | 0 | \((0,1,1,0,0,0,0,0)^T\) | 1 |
| 1 | 1 | \((0,1,1,0,0,0,0)^T\) | 1 |
| 2 | 2 | no source-bearing current | 0 |

The two nonzero terms in each divergence are the derivative-on-ghost and divergence-of-source blocks. Their full component expansions are stored and verified to lie exactly in the enumerated density basis.

## Source-left differential and exact matrix certificate

The action used for the component Euler derivatives is
\[
S=\int d^4x\left[-\frac14F^a_{\mu\nu}F^a_{\mu\nu}
+\frac12(D_\mu\phi)^T(D_\mu\phi)
-\frac{\lambda}{4}(\phi^T\phi-v^2)^2\right],
\quad F=dW+W\wedge W,\quad D\phi=d\phi+W^aJ_a\phi,
\]
where \(J_a\) is the realification of \(-i\sigma_a/2\). With left-acting BRST differential and the source-left signs used by C61, the generator action is
\[
sW^a_\mu=\partial_\mu c^a+\epsilon^{abc}W^b_\mu c^c,\qquad
s\phi=-J_a\phi\,c^a,\qquad
sc^a=-\tfrac12\epsilon^{abc}c^bc^c,
\]
\[
sK_W^{a\mu}=E_W^{a\mu}-\epsilon^{abc}K_W^{b\mu}c^c,\qquad
sK_{\phi A}=E_{\phi A}+(J_a)_{AB}K_{\phi B}c^a,
\]
\[
sL^a=\partial_\mu K_W^{a\mu}-\epsilon^{bca}K_W^{b\mu}W^c_\mu
+K_{\phi A}(J_a)_{AB}\phi_B+\epsilon^{abc}L^bc^c.
\]
The Euler derivatives reconstructed from the displayed action are \(E_W=D_\mu F_{\mu\nu}+(D_\nu\phi)^TJ_a\phi\) in the adjoint component and \(E_\phi=-D^2\phi-\lambda(\phi^T\phi-v^2)\phi\), with the component-index placement fixed by the source action. They are included in the full expansion of each \(s\)-image; the matrices below record the source-containing projection only.

In the source-basis order above, the exact source-component matrices are
\[
M_{-1\to0}=\begin{pmatrix}
0&0&0&0&0&-1\\-1&0&0&0&0&0\\0&0&0&0&0&1\\0&0&0&0&0&-1/2\\0&0&0&0&0&0\\0&0&0&0&0&0\\0&0&0&0&0&0\\0&0&0&0&0&1
\end{pmatrix},\quad \operatorname{rank}=2,
\]
\[
M_{0\to1}=\begin{pmatrix}
-1&0&0&0&0&0&0&-1\\
-1&0&-1&0&0&0&0&0\\
0&0&-1&0&0&0&0&1\\
0&0&0&-1&0&0&0&-1/2\\
0&0&0&0&0&0&-1&0\\
0&0&0&0&0&1&0&0\\
0&0&0&0&-1&0&0&0
\end{pmatrix},\quad \operatorname{rank}=6,
\]
\[
M_{1\to2}=\begin{pmatrix}
0&0&0&0&0&0&0\\
-1&1&-1&0&0&0&0\\
0&0&0&0&0&0\\0&0&0&0&0&0\\0&0&0&0&0&0\\0&0&0&0&0&0
\end{pmatrix},\quad \operatorname{rank}=1.
\]
The source matrices compose to zero. The certificate also contains exact component polynomials for every full image, exact membership/projection coordinates, and \(s^2=0\) checks on all 38 undifferentiated minimal generators and all 21 source-density basis columns. The generator-level Cartan identity \(\{s,\partial_L/\partial c^a\}=L_a\) is checked on 1,710 minimal generator jets through derivative order two. Since \(s\) commutes with total derivatives, this check extends to the corresponding jet identities. The two source-current columns additionally satisfy \(s\partial=\partial s\) by direct component expansion.

## Why the invariant restriction is legitimate here

At fixed nonzero \(g\), the constant-ghost contraction \(i_a=\partial_L/\partial c^a\) obeys the displayed Cartan relation on the minimal fields, ghosts and antifields, including their total derivatives. On a nontrivial finite-dimensional compact-SU(2) representation, the quadratic Casimir is invertible; the standard Casimir contraction constructed from \(i_a L_a\) is a contracting homotopy for the relative complex. Thus non-singlet coefficient components are contractible, and the invariant subspace computes the same relative classes within this finite polynomial representation. This does not remove the separate Lorentz-invariant completeness requirement; that is handled by the independent spacetime generator kernel, with the Euclidean/complexified Lorentz scope specified above. The certificate's Cartan checks support the source-action signs required for this reduction.

## Boundary and remaining assembly

All matrices use a fixed \(g=1\) representative with \(g\ne0\); extension across \(g=0\), exceptional parameter loci, or rational functions with inverse couplings is not asserted. \(v\) is an explicit dimension-one parameter and \(\lambda\) a formal dimensionless coefficient. The source-only \(\gamma|d\) quotient is not the full BV quotient: \(sK\) has source-free Euler-equation terms, so the full target must include the field-only basis. For H⁰ one must also include all ghost-number −1 primitives and all total divergences; the six such source columns are enumerated here, but their images must be combined with the field/current sectors. For H¹ the ghost-number-two target and its field-only current basis must be assembled with these source columns. The accompanying Terra source-only quotient and connecting-map calculations are preliminary external work, not accepted as full results in this note.

The preceding partial note `ch61-full-local-cohomology-luna-work.md` remains deliberately bounded: its unresolved relative \(\delta|d\) and descent steps are not repaired by this finite source-sector enumeration. No full H⁰/H¹ classification, stability theorem, or QAP/all-orders claim follows until the complete field-plus-source density/current maps and their kernel/image witnesses are joined under one common coefficient convention and independently reviewed.

## Reproduction and byte identities

Run the basis builder and then the source-map builder from the repository root with Python/SymPy installed. The scripts use exact rational matrices and regenerate their adjacent JSON certificates.

| Artifact | SHA-256 |
|---|---|
| `book/research/ch61-antifield-basis-luna.py` | `4E89CA6401713A40995AFB65A3CFE0F197023CC0A57F4ACE009A864AA839A91C` |
| `book/research/ch61-antifield-basis-luna-certificate.json` | `F7657182E160BC092E68CACE8BCD4C339B857F529FD545EF057FED8E4CB8CE9E` |
| `book/research/ch61-antifield-s-map-luna.py` | `5B70A0270D2026CA4D5F43A7918A299F9184A52BEE5C0474B01C5C6A189E753F` |
| `book/research/ch61-antifield-s-map-luna-certificate.json` | `5817C64593F77ED12545600BA874A5B906C43093DDCF2A8AE8E1D82C6D560372` |

These hashes bind the current scripts and certificates, not an external formal proof assistant. Every rank and identity claimed above is an exact finite rational component calculation; no numerical sampling is used.

