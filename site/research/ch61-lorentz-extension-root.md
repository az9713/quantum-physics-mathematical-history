# Restoring Lorentz covariance of a point extension

Root derivation. The result is finite-order and local. It does not settle the nonlinear BRST normalization conditions.

## Setup

Fix a graph order and a finite collection of tensor-valued numerical Wick kernels in relative Minkowski coordinates. Assume their off-diagonal distributions are covariant under the connected Lorentz group and have extensions with a finite scaling-degree bound. Let E be the finite-dimensional space of allowed local ambiguities at the new total diagonal: derivatives of delta up to the permitted order, tensored with the finite slot/species representation. Work at fixed interaction/loop degree so only finitely many coupling monomials occur. The Lorentz action preserves E.

Choose any extension t. For a Lorentz Lie-algebra generator X, put c(X)=rho(X)t, where rho includes the action on relative coordinates and tensor slots. Since t is covariant off the diagonal, c(X) is supported on the diagonal and belongs to E. Lorentz generators are linear vector fields x∂ and tensor matrices, so they do not increase the scaling degree. Thus the local-ambiguity bound is preserved.

The representation identity gives

    c([X,Y])=rho(X)c(Y)-rho(Y)c(X).

We prove directly that c(X)=rho(X)r for a single r in E. Then t-r is covariant.

## Finite-dimensional cocycle proof

Complexify the real Lorentz Lie algebra:

    so(1,3)_C ≅ sl(2,C) ⊕ sl(2,C).

Use its compact real form k=su(2)⊕su(2). Any finite-dimensional representation restricts to k and integrates to the simply connected compact group SU(2)×SU(2). Averaging a positive Hermitian form over its normalized Haar measure gives an invariant positive form, so rho(X) is skew-Hermitian for X in k.

Choose an orthonormal basis e_i of k for an invariant positive form. Define

    C=-sum_i rho(e_i)^2,    B=sum_i rho(e_i)c(e_i).

For any w in E,

    <w,Cw>=sum_i ||rho(e_i)w||².

Hence ker C is exactly the invariant subspace. Its orthogonal complement is invariant and C is invertible there. The invariant projection c_0 of c satisfies c_0([X,Y])=0. Since su(2) is spanned by commutators, k=[k,k], so c_0=0.

For X in k write [X,e_i]=sum_j a_ji e_j. Invariance of the basis inner product gives a_ji=-a_ij. Now expand:

    rho(X)B
      =sum_i rho(e_i)rho(X)c(e_i)
         +sum_i rho([X,e_i])c(e_i)
      =sum_i rho(e_i)c([X,e_i])
         +sum_i rho(e_i)^2 c(X)
         +sum_i rho([X,e_i])c(e_i).

The first and third sums cancel. In components they are respectively

    sum_(i,j) a_ji rho(e_i)c(e_j),
    sum_(i,j) a_ji rho(e_j)c(e_i);

interchanging i,j in the second and using a_ij=-a_ji gives the negative of the first. Therefore rho(X)B=-C c(X). The Casimir C commutes with rho(X): expand [rho(X),sum rho(e_i)^2] and use the same antisymmetry. Set

    r=-C^{-1}B

on the noninvariant subspace, with invariant part zero. Then rho(X)r=c(X). Complex linearity extends the equality from k to the complex Lorentz algebra and hence to its real so(1,3) form. Thus rho(X)(t-r)=0 for every real Lorentz generator.

An infinitesimally invariant vector in this differentiable distribution representation is invariant under each one-parameter subgroup: d/ds [exp(sX)(t-r)]=exp(sX)rho(X)(t-r)=0. Products of such subgroups generate the connected group, proving connected Lorentz covariance.

## What the correction preserves

r is a local ambiguity in E, so it changes no off-diagonal value and preserves the extension's scaling-degree bound. Translation covariance is preserved because relative-coordinate delta jets and their constant coefficients are translation-invariant under common shifts. A finite permutation symmetry can be restored by averaging the correction over the finite slot-permutation group; that action commutes with common Lorentz transformations. If field independence was implemented through common contracted-slot kernels, apply this correction to those common kernels rather than independently to displayed residual polynomials.

The map c -> r is a fixed linear map between finite-dimensional spaces. Therefore a family with uniformly bounded defect coefficients has a uniformly bounded correction. Uniform bounds on those defect coefficients are a premise to check, not a consequence of the finite-dimensional argument.

This proves that a Lorentz-covariant point extension can be chosen at the stated order. It does not automatically preserve a separately imposed nonlinear Ward identity, unitarity condition or action Ward identity. Simultaneous normalization must be analyzed in the common allowed ambiguity space.
