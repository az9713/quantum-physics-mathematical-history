# Planck 1916 §14: asymmetric-top boundary functions (60)–(79)

Updated 2026-12-09. This note reconstructs Planck's source equations on printed pp.409–412 under his regular ordered-inertia and component-sign assumptions. It independently derives the change of variables, singular surfaces, elliptic-integral boundaries and constants. It does not claim an extension across separatrices, repeated inertias, zero components or the other disconnected component without taking separate limits.

## Source and domain

The original pp.409–412 page images were visually inspected. In Planck's notation the principal moments satisfy `J>K>L>0`; body angular velocities are `alpha,beta,gamma`, energy is `u=(J alpha^2+K beta^2+L gamma^2)/2`, and squared angular momentum is `v=J^2 alpha^2+K^2 beta^2+L^2 gamma^2` (60). His third variable is `omega^2=alpha^2+beta^2+gamma^2` (61). Select the regular component bounded by the middle- and smallest-inertia singular surfaces:

    2 K u - v > 0,    2 L u - v < 0,    gamma > 0.

The strict inequalities select the interior; equations on the singular boundaries below are limits. The same regular cell has a counterpart with `gamma<0`. Planck says the other phase-space region, bounded by the largest- and intermediate-inertia surfaces, is treated analogously. The formulas below concern a classical free rigid body and Planck's extra boundary quantization rule, not a modern quantum-top spectrum.

## The three `omega^2` intercepts and the singular surfaces

Write `x=2u`, `A=alpha^2`, `B=beta^2`, `C=gamma^2`. The three linear constraints are

    x=J A+K B+L C,    v=J^2 A+K^2 B+L^2 C,    omega^2=A+B+C.

Set `A=0`, `B=0`, or `C=0` in the first two equations and solve the resulting two-by-two systems. The corresponding values of `omega^2` are

    a = 2u(1/K+1/L) - v/(KL),
    b = 2u(1/L+1/J) - v/(LJ),
    c = 2u(1/J+1/K) - v/(JK).                       (64)

Direct subtraction gives

    b-c=(1/L-1/K)(2u-v/J),
    c-a=(1/J-1/L)(2u-v/K),
    a-b=(1/K-1/J)(2u-v/L).                           (65)

For `J>K>L`,

    2u-v/J = K(1-K/J) beta^2 + L(1-L/J) gamma^2 >= 0,
    2u-v/K = J(1-J/K) alpha^2 + L(1-L/K) gamma^2,
    2u-v/L = J(1-J/L) alpha^2 + K(1-K/L) beta^2 <= 0.

The signs in the last two lines depend on the orbit; the selected region imposes `2u-v/K>0` and `2u-v/L<0`, equivalently the strict form of `2Ku-v>0>2Lu-v`. Thus `b>a>c`. The equality `b=c`, or `2Ju-v=0`, forces `beta=gamma=0` and is steady rotation about the largest-inertia axis. The equality `a=b`, or `2Lu-v=0`, forces `alpha=beta=0` and is steady rotation about the smallest-inertia axis. The equality `c=a`, or `2Ku-v=0`, is the intermediate-axis separatrix: it contains the steady K-axis rotation and its limiting perturbed trajectories, rather than forcing only the pure K-axis rates. Planck describes this intermediate motion as unstable under small perturbation; this dynamical statement is distinct from the algebraic singularity.

Planck's positive variables (67) are the two intercept differences

    u' = a-c = (1/L-1/J)(2u-v/K),
    v' = b-a = (1/K-1/J)(v/L-2u).                    (67)

They are strictly positive in the selected regular region. Since `a <= omega^2 <= b`, define `epsilon` by

    omega^2 = a+(b-a) sin^2(epsilon),  0<=epsilon<=pi/2.  (68)

For fixed `u,v`, solving the linear system for `A,B,C` gives

    A B C = [JKL/((J-K)(K-L)(J-L))]^2
            (omega^2-a)(b-omega^2)(omega^2-c).

The determinant of `(A,B,C) -> (2u,v,omega^2)` is the Vandermonde product with absolute value `(J-K)(K-L)(J-L)`. On one positive-rate octant, `d alpha d beta d gamma = dA dB dC/(8 sqrt(ABC))`; using (59), and then the identity above, cancels the inertia factor and gives Planck's (63):

    dG = pi^2 integral d(2u) dv d(omega^2)
          /sqrt[(omega^2-a)(b-omega^2)(omega^2-c)].

This is the positive-octant differential expression. The four choices of signs of `alpha,beta` in the selected `gamma>0` component are restored after this local change of variables.

Using (68), `d omega^2/sqrt((omega^2-a)(b-omega^2)(omega^2-c)) = 2 d epsilon/sqrt(u'+v' sin^2 epsilon)`. The Jacobian of `(2u,v)->(u',v')` has absolute value

    (1/L-1/J)(1/K-1/J)(1/L-1/K) = C_0,

where `C_0` is Planck's product (70). Restoring the four `alpha,beta` sign choices yields his (69):

    dG = (8 pi^2/C_0) du' dv' integral_0^(pi/2)
         d epsilon / sqrt(u'+v' sin^2(epsilon)).       (69)-(70)

The formula is for the chosen connected component `gamma>0`; the `gamma<0` component contributes the same volume if both are counted.

## Integrating the measure into `g` and `g'`

Define

    I(u',v')=integral_0^(pi/2) sqrt(u'+v' sin^2(epsilon)) d epsilon,
    g=p[I(u',v')-sqrt(v')],    (71)
    (g')^2=p' v'.                                      (72)

For `u'>0`, differentiation under this finite-interval integral is justified and gives `partial I/partial u' = (1/2) integral d epsilon/sqrt(u'+v' sin^2 epsilon)`. Hence

    dg d[(g')^2] = (p p'/2) I_kernel du' dv',

where `I_kernel` denotes the integral in (69). Therefore (69) factors as Planck's (73),

    dG = [16 pi^2/(p p' C_0)] dg d[(g')^2].

To set `p`, take the singular limiting boundary `v'=0`, which is rotation about the `L` principal axis. From (67), `v'=0` means `v=2Lu` and

    u'=2u(1/L-1/J)(1-L/K)
       =2Lu(1/L-1/J)(1/L-1/K).                         (75)

The one-angle rotor boundary is `g=2 pi sqrt(2Lu)` (74), whereas (71) at `v'=0` gives `g=p(pi/2)sqrt(u')` (76). Equating yields

    1/p = (1/4) sqrt[(1/L-1/J)(1/L-1/K)].               (77)

Planck's central-potential phase measure identity (54), with the same convention `dG=dg d[(g')^2]`, fixes the normalization in (73): `16 pi^2/(p p' C_0)=1`. Substituting (77) and the definition of `C_0` gives

    1/p' = [(1/K-1/J)/(4 pi^2)]
           sqrt[(1/L-1/J)(1/L-1/K)].                   (78)

Thus

    (g')^2 = 4 pi^2 (v/L-2u)
             /sqrt[(1/L-1/J)(1/L-1/K)].                (79)

Together (71), (77), and (79) reproduce the two boundary functions for this regular region. The identities are continuous to the indicated singular boundary where the appropriate action vanishes. The intermediate-axis separatrix and other endpoint limits are not reconstructed here. Coincident inertias require a separate chart; Planck's §15 handles the specific symmetric-top case `J=K>L`, not the separatrix of the unequal-inertia problem.

## Interpretation and remaining boundary

Planck's quantization rule then sets `g=nh` and `g'=n'h` for this chosen sector. This partitions the modeled regular phase region; it does not make the classical trajectories discrete. The other disconnected sector and repeated-inertia cases have to be handled separately. Section 15 treats the symmetric-top limit `J=K>L`; equations (80)–(89) are not obtained by putting `J=K` into (77)–(79), because the asymmetric coordinate transformation degenerates there.
