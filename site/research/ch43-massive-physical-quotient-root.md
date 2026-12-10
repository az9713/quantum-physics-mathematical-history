# The physical quotient for a free massive integer-spin tensor

Modern reconstruction, not a proof of equality to every off-shell formula in Fierz's original notation.

Let m>0 and p on the positive mass shell. The orthogonal complement p-perp has positive inner product -eta and dimension three. First work in an orthonormal rest-frame basis and represent a symmetric rank-l tensor by a homogeneous degree-l polynomial P(z) in three auxiliary variables.

## Harmonic projector

Put r²=z·z and Delta=sum partial_i². For homogeneous Q of degree l-2k,

    Delta(r^(2k) Q)
      =r^(2k)Delta Q+4k(l-k+1/2)r^(2k-2)Q.

This follows by applying the ordinary product rule: Delta r^(2k)=2k(2k+1)r^(2k-2), while the two gradient cross terms give 4k(l-2k)r^(2k-2)Q by Euler's identity z·partial Q=(l-2k)Q.

Define

    H_l P=sum_(k=0)^floor(l/2) a_k r^(2k)Delta^k P,
    a_0=1,
    a_(k+1)=-a_k/[4(k+1)(l-k-1/2)].

Every denominator is nonzero in this range. In Delta H_l the coefficient of r^(2k)Delta^(k+1)P is exactly a_k+4(k+1)(l-k-1/2)a_(k+1)=0. The final higher Laplacian vanishes by degree. Thus H_l P is harmonic. If P is harmonic then H_l P=P. Also P-H_lP is divisible by r².

## Positivity and exact trace kernel

Use the Hermitian Fischer product <z^alpha,z^beta>=alpha! delta_(alpha beta). Directly on monomials, multiplication by z_i is adjoint to partial_i, so multiplication by r² is adjoint to Delta. Hence ker Delta is orthogonal to r² P_(l-2), with zero intersection. Since P-H_lP lies in that latter space, H_l is the orthogonal projector and

    ker H_l=r² P_(l-2),   im H_l=ker Delta.

Multiplication by r² is injective. Therefore the harmonic dimension is binomial(l+2,2)-binomial(l,2)=2l+1, with the lower space interpreted as zero for l<2.

For l=4 the coefficients are 1,-1/14,1/280. Since Delta r⁴=20r² and Delta²r⁴=120,

    H_4(r⁴)=r⁴-(20/14)r⁴+(120/280)r⁴=0.

Thus a pure trace polynomial is removed by the physical quotient, not a negative-norm physical state.

The Fischer product differs from the ordinary symmetric-tensor contraction only by the positive factor l!, as follows by grouping ordered tensor components by their monomial multi-index. The projector is therefore orthogonal for the tensor inner product too.

## Spin and covariance

On harmonic polynomials L_i=-i epsilon_(ijk)z_j partial_k satisfy L²=E(E+1)-r²Delta, E=z·partial. Thus L²=l(l+1). The harmonic polynomial (z_1+i z_2)^l has L_3 eigenvalue l and is killed by L_+. Repeated L_- has squared step norm l(l+1)-m(m-1), positive from m=l down to m=-l+1 and zero at -l. These 2l+1 distinct weights exhaust the harmonic space, proving the spin-l irreducible representation.

First project each tensor index with P^mu_nu=delta^mu_nu-p^mu p_nu/m², then use the positive metric theta_(mu nu)=-eta_(mu nu)+p_mu p_nu/m² on p-perp for the harmonic trace projection. The mixed-index operator obtained from theta is not P; this sign distinction matters in signature (+---). Changing an orthonormal basis of p-perp rotates the three auxiliary variables, and H_l commutes with rotations because r² and Delta do. Hence the resulting transverse, trace-free projector Pi_l(p) is basis-independent and Lorentz-covariant.

## The test-function quotient

For a symmetric tensor-valued Schwartz test function f define

    ||f||²_phys=∫_(H_m^+) d³p/[(2pi)³ 2omega_p]
                    ||Pi_l(p) f-hat(p)||²_(p-perp).

It is finite: the projector has at most polynomial growth in p for fixed m, while the restricted Fourier test function decays rapidly. It is nonnegative, with null space precisely N={f:Pi_l(p)f-hat(p)=0 almost everywhere}. Longitudinal tensors, trace tensors, and test functions whose relevant positive-shell restriction vanishes lie in N.

Conversely, at each shell momentum decompose a symmetric tensor into longitudinal terms, its transverse part, and then the trace/harmonic decomposition above. If its physical projection vanishes, only longitudinal and transverse-trace terms remain. This establishes the physical meaning of the null quotient without claiming a unique off-shell decomposition of an arbitrary test function.

The map f->Pi_l f-hat has dense image in the L² space of physical sections. To see this, choose a smooth compactly supported shell section and a smooth rest-frame basis on its compact support. Extend it off shell by a compact cutoff in p⁰-omega_p, equal to one at zero, and apply the polynomial tensor projector. The extension is a Schwartz Fourier test function and reproduces the prescribed shell section. Compact smooth sections are dense in L².

Completing S/N therefore gives the positive one-particle Hilbert space. The positive mass-shell measure is Lorentz invariant, as seen from d⁴p theta(p⁰)delta(p²-m²); Lorentz transport is an isometry of p-perp and intertwines Pi_l. This proves unitary one-particle covariance.

The construction is a free massive integer-spin result. It neither identifies Fierz's full original off-shell kernel nor constructs an interacting higher-spin theory or the massless gauge quotient. Spin-statistics under the book's stated field-theory axioms is the separate B11 theorem.
