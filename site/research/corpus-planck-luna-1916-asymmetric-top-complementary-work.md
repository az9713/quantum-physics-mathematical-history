# Planck 1916 §14: complementary asymmetric-top sector

Updated 2026-12-09. This is a modern counterpart derivation for the other regular region identified by Planck at the end of p.412. Planck says its results follow analogously but does not print the functions. Original pp.409–412 were visually inspected. The derivation uses the same source phase measure and intercept identities as the selected sector; it is not presented as a verbatim source equation.

## Complementary regular region and variables

Let `J>K>L>0`, `x=2u`, and define `a,b,c` as in Planck (64). The complementary regular region surrounding the largest-inertia axis has

    2Ju-v>0,    2Ku-v<0,    alpha>0,

with its `alpha<0` counterpart equal in measure. From Planck's differences (65),

    b-c=(1/L-1/K)(2u-v/J)>0,
    c-a=(1/J-1/L)(2u-v/K)>0,
    a-b=(1/K-1/J)(2u-v/L)<0,

so `b>c>a`. The equality `b=c` is the largest-axis steady rotation; `c=a` is the intermediate-axis separatrix. For regular points define the positive intercept gaps

    U = c-a = (1/L-1/J)(v/K-2u),
    V = b-c = (1/L-1/K)(2u-v/J).                     (C1)

Then `U,V>0`, `a<c<b`, and the physical range of `omega^2` is from `c` to `b`. Use

    omega^2 = c+V sin^2(epsilon),  0<=epsilon<=pi/2.

The positive-octant phase density is Planck's (63):

    dG = pi^2 dx dv d(omega^2)
         /sqrt[(omega^2-a)(b-omega^2)(omega^2-c)].      (C2)

The angular-rate sign choices in one `alpha>0` component are the four choices of `beta,gamma`; the coordinate change accounts for them by a factor four. The epsilon substitution gives

    d(omega^2)/sqrt[(omega^2-a)(b-omega^2)(omega^2-c)]
       = 2 d epsilon/sqrt[U+V sin^2(epsilon)].

More directly, differentiate the definitions (C1): with `A=1/L-1/J`, `B=1/L-1/K`,

    U=A(v/K-x),  V=B(x-v/J),
    det d(U,V)/d(x,v)=AB(1/K-1/J).

Thus its absolute value is the same positive product

    C0=(1/L-1/J)(1/K-1/J)(1/L-1/K)

as in the selected sector. Combining (C2), the epsilon substitution and the four sign choices gives

    dG=(8 pi^2/C0) dU dV integral_0^(pi/2)
        d epsilon/sqrt[U+V sin^2(epsilon)].            (C3)

This uses Planck's same `dG=8 pi^2 JKL d alpha d beta d gamma` and exact algebraic variable map; the intermediate separatrix itself is excluded from the regular chart.

## Boundaries fixed by the principal-axis rotations

The measure (C3) has the same functional kernel as the sector on p.411. Write

    I(U,V)=integral_0^(pi/2) sqrt[U+V sin^2(epsilon)] d epsilon,
    g=p[I(U,V)-sqrt(V)],    (C4)
    (g')^2=p' V.

As before, differentiation gives `dG=[16 pi^2/(pp'C0)] dg d[(g')^2]`. At `V=0`, the body rotates steadily about the J-axis, so the one-angle boundary is `g=2 pi sqrt(2Ju)`. Equations (C1) reduce to

    U=2u (J-K)(J-L)/(J K L).

At `V=0`, (C4) gives `g=p(pi/2)sqrt(U)`, hence

    1/p = (1/4) sqrt[(1/J-1/K)(1/J-1/L)].              (C5)

The product under the square root is positive because both factors are negative. Planck's central-force factorization (54) again fixes `16 pi^2/(pp'C0)=1`, so

    1/p'=(1/L-1/K)/(4 pi^2)
          sqrt[(1/J-1/K)(1/J-1/L)].                    (C6)

The resulting boundary functions are

    g=p[I(U,V)-sqrt(V)],
    (g')^2=4 pi^2(2u-v/J)
             /sqrt[(1/J-1/K)(1/J-1/L)].                (C7)

They satisfy `g=0` on the intermediate-axis separatrix `U=0`, and `g'=0` on largest-axis rotation `V=0`. Applying Planck's additional integer boundary rule produces cells only within this regular sector; it does not resolve separatrix dynamics or the physical occupancy question in §16. Planck p.412 states the complementary-sector result only as “analogous”; (C1)–(C7) are this note's derivation, not formulas he explicitly prints.

## Algebra audit and open point

In the Jacobian, `AB(1/K-1/J)` is positive, and equals `C0` because `AB(1/K-1/J)=(1/L-1/J)(1/L-1/K)(1/K-1/J)`. The intermediate line with `(1/K-1/J)` is intentional; no additional factor is introduced. The separatrix and degenerate endpoints are excluded. An independent derivation of the nonlinear Euler-top flow near the separatrix is outside this boundary-volume calculation.
