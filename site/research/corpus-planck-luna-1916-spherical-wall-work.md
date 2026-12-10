# Planck 1916 §16: three-dimensional spherical hard wall

Updated 2026-12-09. This note reconstructs the canonical phase-shell measure and the boundary factorization that Planck states on p.418 by reference to his central-potential result (54) and boundary functions (94)–(95). The original pp.407 and 418 images were visually inspected. It derives the regular interior case; collision, grazing, and wall-contact endpoints are measure-zero limits. It does not supply an occupancy rule or ideal-gas state count.

## Canonical angular measure

For a point particle inside a sphere of radius `R`, use spherical canonical coordinates `(r,theta,phi; p_r,p_theta,p_phi)`. Set

    L^2 = p_theta^2 + p_phi^2/sin^2(theta),
    z = p_phi/sin(theta).

At fixed orientation, `dp_theta dp_phi = sin(theta) dp_theta dz`. Polar coordinates in `(p_theta,z)` have radial coordinate `L`, so `dp_theta dz = L dL dgamma`, where `gamma` is the momentum-plane angle. Integrating both orientation variables and the momentum angle gives

    integral sin(theta) dtheta dphi dgamma = (4 pi)(2 pi)=8 pi^2,

and the angular shell measure is `8 pi^2 L dL`. This is the three-dimensional counterpart of the central-force angular measure derived in C01-S01; it is not the planar disk's single angular degree.

## Free radial motion and the shell identity

In the interior, `E=(p_r^2+L^2/r^2)/(2m)`. At fixed regular energy and angular momentum, assume

    E>0,    0<L<R sqrt(2mE),    r_min=L/sqrt(2mE).

The radial momentum has two signs on `r_min<r<R`; the sphere wall reverses its radial sign at `R`. The phase-shell element is

    dGamma = 8 pi^2 L dL [2m integral_(r_min)^R dr/p_r] dE,
    p_r = sqrt(2mE-L^2/r^2).

Define the radial boundary `g(E,L)=2 integral_(r_min)^R p_r dr` and the angular boundary `g'=2 pi L`. Differentiating at fixed `L` gives `partial_E g=2m integral dr/p_r`: the lower-end contribution vanishes because `p_r(r_min)=0`, and the fixed outer wall has no endpoint-variation term. Therefore

    dGamma = 8 pi^2 L (partial_E g) dE dL
           = dg d[(g')^2],

since `d[(g')^2]=8 pi^2 L dL`; the `partial_L g dL` term wedges to zero. This reconstructs Planck's p.418 factorization and the general identity he cites as p.407 equation (54).

To evaluate the radial integral, put `A=sqrt(2mER^2-L^2)` and `alpha=arccos[L/(R sqrt(2mE))]`. A direct antiderivative, or the substitution `r=L/(sqrt(2mE) cos t)`, gives

    integral_(r_min)^R p_r dr = A-L alpha,
    g=2[A-L alpha]
     =2R sqrt(2mE)(sin alpha-alpha cos alpha),
    g'=2 pi L.

These are the same radial/angular boundary functions Planck lists in equations (94)–(95). They also agree with the planar disk radial formula because both models have the same radial Hamiltonian and turning point; the extra angular canonical measure is what changes from `dg dg'` in 2D to `dg d[(g')^2]` in 3D.

## Check and source boundary

As a separate normalization check, the full six-dimensional sublevel volume is the position-ball volume times the momentum-ball volume:

    Gamma(E)=(4 pi R^3/3)(4 pi/3)(2mE)^(3/2)
             =16 pi^2 R^3(2mE)^(3/2)/9.

This does not choose how phase points populate the action cells. Planck says on p.418 that the thermodynamic application needs an added hypothesis: points might fill cell interiors or occur only on the cell boundaries, and his treatment does not decide between them. No ideal-gas entropy, zero-point energy, or exact state count follows from the derived shell measure alone. Singular `L=0` and tangent `L=R sqrt(2mE)` paths are boundary limits, not part of the regular derivation above.
