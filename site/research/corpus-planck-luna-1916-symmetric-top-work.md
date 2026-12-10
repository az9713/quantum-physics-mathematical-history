# Planck 1916 §15: symmetric-top limit (80)–(89)

Updated 2026-12-09. This note independently reconstructs Planck's special case `J=K>L` from original printed pp.413–415. The asymmetric-top formulas cannot be evaluated by simply setting `K=J`; their variables and Jacobian degenerate in that limit. This separate coordinate derivation treats the regular interior and the two singular boundaries by limits.

## Source reading and variables

The original page images pp.413–415 were visually inspected. Planck sets `J=K>L>0`; with body rates `alpha,beta,gamma`, his energy and squared angular momentum (80)–(81) are

    2u = J(alpha^2+beta^2)+L gamma^2,
    v  = J^2(alpha^2+beta^2)+L^2 gamma^2.

Subtracting gives his nonnegative variables (82)–(83):

    u'=2Ju-v=L(J-L)gamma^2,
    v'=v-2Lu=J(J-L)(alpha^2+beta^2).

Thus `u'=0` is the equatorial set `gamma=0` (rotation about one of the continuously many J-axes); `v'=0` is the L-axis motion `alpha=beta=0`. Choose the component `gamma>0`; its `gamma<0` partner has the same measure and boundaries. On the regular interior `u',v'>0`.

## Measure change and factorization

Put `rho^2=alpha^2+beta^2` and introduce the full polar angle `epsilon` by `alpha=rho cos epsilon`, `beta=rho sin epsilon`, `0<=epsilon<2pi`. This is equivalent to Planck's `tan epsilon=beta/alpha` (84), with all quadrants included. In the chosen gamma-positive component,

    d alpha d beta = rho d rho d epsilon
                   = dv' d epsilon/[2J(J-L)],
    d gamma = du'/[2 sqrt(L(J-L)u')].

Using Planck's source measure (59), `dG=8 pi^2 J^2 L d alpha d beta d gamma`, gives

    dG = [2 pi^2 J sqrt(L)/(J-L)^(3/2)]
          du' dv' d epsilon/sqrt(u').

Integrating `epsilon` over `0..2pi` yields

    dG = [4 pi^3 J sqrt(L)/(J-L)^(3/2)]
          du' dv'/sqrt(u')
       = 4 pi^3 sqrt[J^2 L/(J-L)^3] du' dv'/sqrt(u'). (85)

The coefficient is independently fixed by the source Jacobian and is also forced by the one-axis boundary values below. If the printed exponent in the scan is read as `J^3` rather than `J^2`, that is a source-print/OCR discrepancy to verify against a sharper original; equations (85)–(87) must agree algebraically, so the `J^2` form is the consistent one.

The source differential factors as `dg d[(g')^2]` if `g` depends only on `u'` and `g'` only on `v'`. Determine the functions from the singular axes. At `v'=0`, the motion is a constant rotation about the L-axis and `g=2pi sqrt(2Lu)`. Since `u'=2(J-L)u` there, Planck's rule (8) gives

    g=2 pi sqrt[L u'/(J-L)].                           (86)

At `u'=0`, the motion is a constant rotation about a J-axis, so `g'=2pi sqrt(2Ju)`. Since `v'=2(J-L)u` on this boundary,

    g'=2 pi sqrt[J v'/(J-L)],
    (g')^2 = 4 pi^2 J v'/(J-L).                        (87)

Differentiating (86) and (87) yields

    dg d[(g')^2]=4 pi^3 J sqrt(L)/(J-L)^(3/2)
                   du' dv'/sqrt(u'),

which agrees with the direct Liouville calculation and verifies the separated boundary choice. Equations (86)–(87) establish Planck's two boundaries for this symmetric-top model, including their zero-boundary limits.

## Quantized intersections and status

Apply Planck's distinct boundary postulates `g=nh`, `g'=n'h`. Then

    u'=(J-L)n^2 h^2/(4 pi^2 L),
    v'=(J-L)n'^2 h^2/(4 pi^2 J),

and inversion of (82)–(83) gives his distinguished angular velocities (88):

    alpha^2+beta^2 = (n'h/(2 pi J))^2,
    gamma^2         = (nh/(2 pi L))^2.

Consequently

    omega^2=alpha^2+beta^2+gamma^2
           =h^2/(4 pi^2)(n'^2/J^2+n^2/L^2),            (89)

which is the source's velocity relation. The source notes that Rubens and Hettner had already reported it and that an unequal-inertia body has no other constant rotations than the three principal-axis cases. These are Planck's classical phase-boundary model conclusions; no exact quantum energy spectrum is inferred here. The `n=0` or `n'=0` cases lie on singular boundaries and require the limiting interpretation just given.
