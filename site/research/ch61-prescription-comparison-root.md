# Local comparison of two causal prescriptions

Direct proof of the comparison statement actually needed for scheme transfer. This theorem has hypotheses; the B12 Euclidean convergence theorem alone does not satisfy them.

## Precise setup

Let T and T_hat be two translation- and connected-Lorentz-covariant systems of numerical Wick time-ordered kernels for the SAME free multiplet, free star product and local input space. Assume graded symmetry, causal factorization, field independence, identical order-zero and order-one normalizations, and the same numerical power-counting bounds at every input number, including composite insertions. Their coefficientwise products are defined in the causal Wick algebra. All interactions are compactly supported. Absorb the common powers of i/hbar into input conventions, so that the formal series is

    S_T(F)=sum_(n>=0) T_n(F,...,F)/n!.

The total interaction F is even, including external odd sources multiplied by odd field polynomials. Polarization with commuting even labels is therefore sufficient here. Odd composite insertions can be recovered by adjoining an external odd marker so that the marked input is even, and retaining its fixed left order.

We prove the existence and uniqueness of multilinear local maps Z_n, Z_1=id and Z_0=0, for which

    T_hat_n(F_1,...,F_n)
      =sum_(partitions pi of {1,...,n})
           T_|pi|( Z_|B1|(F_B1),...,Z_|Bk|(F_Bk) ).

The singleton partition gives T_n. The one-block partition gives Z_n, since T_1=id. Every other term uses only Z_j with j<n. Thus this formula recursively defines Z_n uniquely.

## Diagonal support: the induction rather than an appeal to convergence

Assume Z_j is local for all j<n and the partition formula is established at those orders. Fix an off-total-diagonal configuration and a separating causal split I,J, both nonempty. Such a split exists for finitely many distinct points by the causal-separation lemma used in the time-ordered construction; coincident labels remain in the same block.

On this neighborhood, a partition block B meeting both I and J gives zero whenever |B|>1: locality of Z_|B| requires all its input coordinates to coincide, whereas the two split groups have disjoint neighborhoods. The one-block Z_n is precisely the as-yet-unknown residual under study, so do not use its locality in this argument.

Every proper partition term that can survive is consequently a pair of partitions pi_I, pi_J, one of each split group. Causal factorization puts the I output blocks and J output blocks in the same time order as their original points. Summing such terms factors into the product of the two lower-order partition sums. By the induction hypothesis these sums are T_hat_|I| and T_hat_|J|. Their product is exactly T_hat_n on the chosen chart. Hence the recursively defined residual Z_n vanishes on that chart. These charts cover the complement of the total diagonal; Z_n has total-diagonal support.

The argument uses locality only for proper blocks, whose sizes are less than n. It therefore is an induction, not a circular assumption that the difference of two prescriptions is local.

## From support to a local map and its degree

Use the common contracted-slot Wick expansion and field independence. At fixed polynomial input degree there are finitely many residual field jets. Polarizing those jets gives unique numerical distributions; their field-point arguments occur at the original input points. The total-diagonal support just proved therefore forces all field points to the same common coordinate.

Translation invariance removes dependence of the numerical coefficients on that common coordinate. The finite point-support theorem in 4(n-1) relative variables gives, for each numerical coefficient, a finite sum of derivatives of delta. Integration against the input test functions makes Z_n a local jet polynomial: derivatives of delta differentiate these test functions and the residual fields at the common point. This is locality as a functional map, rather than merely a statement about vacuum matrix elements.

Let the homogeneous inputs have dimensions d_i, the residual Wick monomial H dimension d(H), and the relative delta derivative order |alpha|. The common scaling bound yields

    4(n-1)+|alpha| <= sum_i d_i-d(H).

Thus |alpha|+d(H)<=sum_i d_i-4(n-1). In particular inputs of dimension at most four generate local counterterms of dimension at most four after all relative coordinates are integrated. No inverse-mass enlargement of the coefficient ring is inferred; the maps must be defined in the coefficient class stipulated in the setup.

Connected Lorentz covariance and translation covariance pass to Z_n by the recursive subtraction. Graded signs in an odd insertion are precisely those fixed by its external marker. If one needs additional gauge, antighost or action-Ward normalizations, one must further show the two prescriptions and this comparison preserve them. They are not consequences of covariance.

## Why the partition coefficients give composition of formal interactions

Set Z(F)=sum_(j>=1) Z_j(F,...,F)/j!. Expand S_T(Z(F)). To obtain a term with n labeled inputs, choose a partition into k blocks; each block of size j is used once as a Z_j input. The factor 1/k! removes the ordering of blocks, and the factors 1/j! remove ordering within each block. Differentiating in all n independent labels cancels exactly those factorials. Every set partition is left once, with coefficient one. This is precisely the proved partition formula, so

    S_T_hat(F)=S_T(Z(F)).

No convergence of either infinite series is used: at a fixed total input degree the set of partitions is finite.

The map Z has a formal local inverse Y. At degree one put Y_1=id. At degree n the coefficient of Z(Y(F)) is Y_n+Z_n plus a finite sum using only lower degrees. Set Y_n equal to minus that known sum minus Z_n. Its inputs and outputs are local because composition and derivatives of finite jet polynomials remain local. The same induction proves Y(Z(F))=F as well: a formal map with identity linear coefficient has a unique inverse, and the recursively constructed left and right inverses coincide by composition. Hence the comparison is an invertible formal change of local interaction.

## The exact limitation in Chapter 61

This proves local equivalence for two causal time-ordered prescriptions meeting the setup. To use it for B12, one still needs a system T_B12 on all relevant local inputs, not only connected 1PI Euclidean amplitudes; its Minkowski boundary distributions, causal factorization, common field/source insertion normalization and coefficient-space bound must be established. A locally uniform Euclidean cutoff limit with all fixed external derivatives is not that construction.

For example, h(p)=1/(p^2+mu^2), mu>0 in Euclidean momentum, is smooth on every real compact set with all derivatives bounded there. Multiplying it by any finite coefficient preserves such bounds. It is nevertheless not a polynomial. A translation-invariant relative-coordinate distribution supported only at zero has polynomial Fourier transform, since it is a finite sum of delta derivatives. Therefore h cannot represent such a local counterterm. This explicit counterexample shows why smooth convergence estimates alone cannot supply the missing comparison hypothesis.

Primary historical setting: Epstein and Glaser, “The role of locality in perturbation theory,” Annales de l'Institut Henri Poincare A 19 (1973), 211–295, https://www.numdam.org/item/AIHPA_1973__19_3_211_0/. The proof above states its own finite-order assumptions and argument; it is not a claim that all pages of that article or its comparison theorem were reconstructed here.
