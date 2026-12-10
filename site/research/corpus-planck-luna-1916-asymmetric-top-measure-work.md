# Planck 1916 asymmetric-top phase measure: equations (55)-(59)

Updated 2026-12-09. This note reconstructs only the opening phase-space Jacobian and energy subvolume for Planck's section 14, pp.408-409. I visually inspected those original page images. It does not claim to derive the later singular surfaces or g,g' boundaries (60)-(79).

## Source notation

Planck uses Euler coordinates (theta,phi,chi), principal inertias J,K,L, and body angular-velocity components (alpha,beta,gamma):

    alpha = sin(theta) cos(chi) phi_dot - sin(chi) theta_dot,
    beta  = -sin(theta) sin(chi) phi_dot - cos(chi) theta_dot,
    gamma = cos(theta) phi_dot + chi_dot.

The kinetic energy is E=(J alpha^2+K beta^2+L gamma^2)/2. The canonical momenta are the derivatives with respect to the Euler-angle velocities. Equation (58) is the linear map

    eta = -J alpha sin(chi) - K beta cos(chi),
    psi = J alpha sin(theta) cos(chi) - K beta sin(theta) sin(chi)
          + L gamma cos(theta),
    zeta = L gamma.

## Determinant and Liouville measure

In matrix notation alpha,beta,gamma=M theta_dot,phi_dot,chi_dot. Directly from the displayed coefficients, det(M)=sin(theta). Since the velocity Hessian of the kinetic energy is M^T diag(J,K,L) M,

    det[partial(eta,psi,zeta)/partial(theta_dot,phi_dot,chi_dot)]
       = J K L sin(theta)^2.

Combining the two Jacobians gives

    det[partial(eta,psi,zeta)/partial(alpha,beta,gamma)]
       = J K L sin(theta).

Therefore the canonical phase measure is

    dGamma = J K L sin(theta) dtheta dphi dchi d alpha d beta d gamma.

The Euler ranges theta in [0,pi], phi,chi in [0,2pi) integrate to 8 pi^2. This reproduces Planck's p.408 equation (59):

    dGamma = 8 pi^2 J K L d alpha d beta d gamma.

The zero of sin(theta) at the Euler-coordinate poles is a coordinate singularity of measure zero; the phase-volume formula is interpreted in the regular charts or by continuity.

## Total energy subvolume as a check

For the energy sublevel E<=E0, rescale X=sqrt(J) alpha, Y=sqrt(K) beta, Z=sqrt(L) gamma. The ellipsoid becomes X^2+Y^2+Z^2<=2E0, and d alpha d beta d gamma=(JKL)^(-1/2)dX dY dZ. Hence

    Gamma(E0) = 8 pi^2 sqrt(J K L) (4 pi/3)(2 E0)^(3/2).

For J=K=L this reduces to the spherical-top phase volume derived separately. For unequal inertias the total sublevel volume still depends only on JKL, but Planck's subsequent fixed-energy/fixed-rotational-moment boundary functions require more information; equation (59) alone does not determine g,g'. The later integrals and singular-surface formulas (60)-(79) remain open.
